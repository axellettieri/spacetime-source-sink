"""Particle-mesh N-body simulation for LCDM and for the source-sink model (ivac): version 2 of nbody_ivac.py, written
to fit in the 16 GB of one GPU WITHOUT unified (managed) memory. Same physics, same initial conditions, same outputs.

Why. nbody_ivac.py needs, at 512^3 particles and 640^3 cells, about 15 to 16 GB at its peak (budget below), so it was
run with CuPy's managed-memory allocator (MANAGED=1), which lets the driver move pages to system memory. In that
mode it never gives memory back: free() empties CuPy's default pool, while the arrays come from the managed pool
set as allocator, so every block ever used stays cached (about 27 GB of system memory per simulation on nexus,
besides the 16 GB of the GPU); and in the source-sink runs the arrays that follow the number of particles grow at
every step once matter is being created in earnest (from about step 65 of 300), so a block of the step before is
too small for the same array at the next step and new blocks of 1.6 GB keep being added until the system memory
is full. On nexus (22 December 2026) the simulations were killed for lack of memory when two or four ran together,
and the one running alone ended in a kernel panic of the machine after about 8 minutes, which is step 70 to 80
(that the panic came from the exhausted memory is likely, not proven). This version never asks for managed
memory: if it does not fit, CuPy raises an ordinary out-of-memory error and the process ends, nothing else.

What changed (the arithmetic on each particle and cell is the same, in the same order):
  - the accelerations are not kept: the two half-kicks that use the same force (end of one step, start of the next)
    are applied to the momenta while the force is interpolated, one block of particles at a time (-2 x 2.2 GB);
  - the particle masses are not an array: every particle has mass +m0 or -m0, kept as one byte (-0.6 GB), and the
    total mass is counted exactly (v1 summed 1.3e8 single-precision numbers at every step: its rounding made the LCDM
    runs create about thirty spurious particles; here LCDM creates none);
  - drift, mass assignment and interpolation work on blocks of 8 million particles (v1: 16 million, and whole-array
    temporaries of 2.2 GB in the drift), with 32-bit cell indices (v1: 64-bit);
  - the inverse transform may overwrite its input (v1: CuPy made a copy, 1 GB) and returns single precision at once;
  - the power spectrum is binned slab by slab (v1 built several full-size arrays, among them 1 GB of 64-bit indices);
  - the four mass assignments of the momentum field share one computation of the cell indices.
Peak memory on the GPU, 512^3 particles, 640^3 cells, source-sink model with the stellar clock (capacity 187 million
particles), in GB = 1e9 bytes; W is the work area of the cuFFT plan (about 2.1; cuFFT states between 1x and 8x the
complex grid depending on the size, 640 = 2^7 x 5 being a favourable one):
                                   v1                                 v2
  positions, momenta               2.25 + 2.25                        2.25 + 2.25
  masses                           0.75                               0.19
  Green function                   0.53                               0.53
  accelerations (old and new)      2.22 + 1.48                        -
  potential, gradient, its copy    1.05 + 1.05 + 1.05                 1.05 + 1.05
  real-space gradient              1.05                               1.05
  total at the peak                13.7 + W = about 15.8              8.4 + W = about 10.5
(v1 also kept in its pool the 2 x 2.2 GB temporaries of the drift.) A V100 has 16.9 GB, about 16.5 usable.
The run prints the largest amount it held on the GPU; --memory N stops after N steps and one power spectrum, to
measure it before a long run (the arrays have their final size from the start, so the first steps are representative).

Physics, initial conditions and output: see nbody_ivac.py (unchanged).
Usage: python nbody_ivac_v2.py <tables.npz> <name> [--np 512 --ng 640 --L 500 --steps 300 --seed 1]
                               [--chunk 8388608] [--memory N] [--host-noise]
  --host-noise  white noise of the initial conditions from NumPy instead of the GPU generator: for tests that compare
                a GPU run with a CPU run (CPU=1); a production run must not use it (v1 used the GPU generator)."""
import numpy as np, math, os, sys, time, argparse
try:
    if os.environ.get('CPU'):
        raise ImportError
    import cupy as xp
    from cupyx import scatter_add
    GPU = True
    xp.fft.config.get_plan_cache().set_size(0)        # do not keep cuFFT plans (their work areas are large)
    rfftn = xp.fft.rfftn                              # one 3-d plan, the input is not copied
    try:                                              # the inverse may use its input as scratch: no copy of it
        import cupyx.scipy.fft as _cfft
        irfftn = lambda a, n: _cfft.irfftn(a, s=(n,) * 3, overwrite_x=True)
    except Exception:                                 # same transform through cupy.fft, which copies the input (+1 GB)
        irfftn = lambda a, n: xp.fft.irfftn(a, s=(n,) * 3)
    if os.environ.get('MANAGED'):
        print('MANAGED is ignored: this version does not use unified memory', flush=True)
except ImportError:
    xp = np
    GPU = False
    def scatter_add(a, idx, v):
        np.add.at(a, idx, v)
    rfftn = np.fft.rfftn
    irfftn = lambda a, n: np.fft.irfftn(a, s=(n,) * 3)

def tonp(a):
    return xp.asnumpy(a) if GPU else a

PEAK = [0]
def held():
    """bytes held now by CuPy's pool (used and cached): what the process occupies on the GPU, apart from the context"""
    if GPU:
        PEAK[0] = max(PEAK[0], xp.get_default_memory_pool().total_bytes())
    return PEAK[0]

def free():
    if GPU:
        held()
        xp.get_default_memory_pool().free_all_blocks()

MI = np.complex64(-1j)                                # keep all spectra in single precision

ap = argparse.ArgumentParser()
ap.add_argument('tab'); ap.add_argument('name')
ap.add_argument('--np', type=int, default=512); ap.add_argument('--ng', type=int, default=640)
ap.add_argument('--L', type=float, default=500.); ap.add_argument('--steps', type=int, default=300)
ap.add_argument('--seed', type=int, default=1); ap.add_argument('--chunk', type=int, default=1 << 23)
ap.add_argument('--memory', type=int, default=0); ap.add_argument('--host-noise', action='store_true')
A = ap.parse_args()
T = np.load(A.tab)
NP, NG, L, CH = A.np, A.ng, A.L, A.chunk
N0 = NP ** 3
f32 = xp.float32
IDX = xp.int32 if NG ** 3 < 2 ** 31 else xp.int64     # cell indices
H0 = float(T['H0'])                                   # 1/Mpc
la_t, lH_t, Om_t = np.log(T['a']), np.log(T['H']), T['Omcom']
Hof = lambda a: np.exp(np.interp(np.log(a), la_t, lH_t))
Omof = lambda a: np.interp(np.log(a), la_t, Om_t)
a_ini = float(T['a_ini'])
zout = sorted(T['zout'].tolist(), reverse=True)
cap = int(N0 * (1 + float(T['abs_dM_frac']) + 0.02)) + 1000     # room for created/removed matter

if GPU:                                               # enough free memory on this GPU? (someone else may be using it)
    cells, modes = NG ** 3, NG * NG * (NG // 2 + 1)
    need = cap * 25 + modes * 4 + 3 * modes * 8 + cells * 4 + cells * 8          # arrays above (with the copy), W
    mfree, mtot = xp.cuda.Device().mem_info
    print('GPU memory: %.1f GB free of %.1f; this run needs about %.1f' % (mfree / 1e9, mtot / 1e9, need / 1e9), flush=True)
    if need > 0.97 * mfree:
        sys.exit('not enough free memory on this GPU: nothing was started')

def integ(f, a1, a2, n=64):
    aa = np.geomspace(a1, a2, n)
    return np.trapezoid(f(aa), aa)

kick_fac = lambda a1, a2: integ(lambda a: 1 / (a * Hof(a)), a1, a2)
drift_fac = lambda a1, a2: integ(lambda a: 1 / (a ** 3 * Hof(a)), a1, a2)

# ---------------- grids ----------------
def kvec(n):
    k1 = (2 * math.pi * xp.fft.fftfreq(n, d=L / n)).astype(f32)
    kz = (2 * math.pi * xp.fft.rfftfreq(n, d=L / n)).astype(f32)
    return k1[:, None, None], k1[None, :, None], kz[None, None, :]

KX, KY, KZ = kvec(NG)
h = L / NG
def sinc(x):
    return xp.where(x == 0, 1., xp.sin(x) / xp.where(x == 0, 1., x))
def wcic(kx=None):
    """CIC window (deposit and interpolation): deconvolved once in the force, twice in the power spectrum"""
    return (sinc((KX if kx is None else kx) * h / 2) * sinc(KY * h / 2) * sinc(KZ * h / 2)) ** 2
def kmag2():
    k2 = KX ** 2 + KY ** 2 + KZ ** 2
    k2[0, 0, 0] = 1.
    return k2
GREEN = (-1. / kmag2() / wcic()).astype(f32)      # the only full-size array kept in memory besides the particles
GREEN[0, 0, 0] = 0.

# ---------------- particles ----------------
pos = xp.zeros((cap, 3), dtype=f32)
mom = xp.zeros((cap, 3), dtype=f32)
sgn = xp.zeros(cap, dtype=xp.int8)                    # +1 or -1: the mass of a particle is sgn * m0
m0 = Omof(a_ini) * L ** 3 / N0
M0 = float(np.float32(m0))                            # the mass as the particles carry it (single precision)
n, n_plus, n_minus = N0, N0, 0

def mass(s, e):
    return sgn[s:e].astype(f32) * f32(m0)

def corners(p, ng):
    """cells and weights of the 8 neighbours of the positions p (N,3) on a grid of ng^3 cells: for each axis the two
    cell indices and the two weights; the values are those of v1"""
    p = p * (ng / L)
    fl = xp.floor(p)
    d = p - fl                                        # exact: equal to v1's (p - integer cell) rounded to single
    i0 = fl.astype(IDX)
    del fl, p
    i0 %= ng
    i1 = i0 + 1
    i1 %= ng
    return (i0, i1), (1 - d, d)

def cic_deposit(npart, ng, weights):
    """mass assignment of the first npart particles on an ng^3 grid, one grid for each function in weights
    (each gives the weights of the particles s..e), in blocks; the cells are computed once for all the grids"""
    grids = [xp.zeros(ng ** 3, dtype=f32) for _ in weights]
    for s in range(0, npart, CH):
        e = min(s + CH, npart)
        ii, dd = corners(pos[s:e], ng)
        ww = [wf(s, e) for wf in weights]
        for cx in (0, 1):
            ix = ii[cx][:, 0]; wx = dd[cx][:, 0]
            for cy in (0, 1):
                iy = ii[cy][:, 1]; wy = dd[cy][:, 1]
                for cz in (0, 1):
                    iz = ii[cz][:, 2]; wz = dd[cz][:, 2]
                    cell = (ix * ng + iy) * ng + iz
                    for grid, w_ in zip(grids, ww):
                        scatter_add(grid, cell, w_ * wx * wy * wz)
        del ii, dd, ww
    return [g.reshape(ng, ng, ng) for g in grids]

def interp(f, p, ng):
    """CIC interpolation of the field f (flattened, ng^3) at the positions p (N,3)"""
    ii, dd = corners(p, ng)
    acc = xp.zeros(len(p), dtype=f32)
    for cx in (0, 1):
        ix = ii[cx][:, 0]; wx = dd[cx][:, 0]
        for cy in (0, 1):
            iy = ii[cy][:, 1]; wy = dd[cy][:, 1]
            for cz in (0, 1):
                iz = ii[cz][:, 2]; wz = dd[cz][:, 2]
                acc += f[(ix * ng + iy) * ng + iz] * wx * wy * wz
    return acc

def cic_gather(field, p, ng):
    out = xp.empty(len(p), dtype=f32)
    f = field.ravel()
    for s in range(0, len(p), CH):
        out[s:s + CH] = interp(f, p[s:s + CH], ng)
    return out

# ---------------- initial conditions (Zel'dovich), as in v1 ----------------
rng = xp.random.RandomState(A.seed)
k1 = (2 * math.pi * xp.fft.fftfreq(NP, d=L / NP)).astype(f32)
kz1 = (2 * math.pi * xp.fft.rfftfreq(NP, d=L / NP)).astype(f32)
kx, ky, kz = k1[:, None, None], k1[None, :, None], kz1[None, None, :]
kk = xp.sqrt(kx ** 2 + ky ** 2 + kz ** 2)
Pk = xp.asarray(np.interp(np.log(np.maximum(tonp(kk), 1e-6)), np.log(T['k']), T['P_ini'], left=0., right=0.).astype(np.float32))
if A.host_noise:                                      # tests only: the same noise on GPU and CPU
    noise = xp.asarray(np.random.RandomState(A.seed).standard_normal((NP, NP, NP)).astype(np.float32))
elif GPU:
    noise = rng.standard_normal((NP, NP, NP), dtype=xp.float32)
else:
    noise = rng.standard_normal((NP, NP, NP)).astype(np.float32)
dk = rfftn(noise) * xp.sqrt(Pk / (L / NP) ** 3)              # unit-variance white noise -> P(k)
del noise
dk[0, 0, 0] = 0
dk[kk > math.pi * NP / L] = 0                                   # no power beyond the particle Nyquist frequency
q = (xp.arange(NP, dtype=f32) + 0.5) * (L / NP)
k2p = xp.where(kk == 0, 1., kk ** 2)
fH = float(T['f_ini']) * Hof(a_ini)
for ax, kax in enumerate((kx, ky, kz)):
    psi = irfftn(dk * (kax / k2p * np.complex64(1j)), NP).astype(f32, copy=False)
    qq = xp.broadcast_to(q[:, None, None] if ax == 0 else (q[None, :, None] if ax == 1 else q[None, None, :]), (NP,) * 3)
    pos[:N0, ax] = ((qq + psi) % L).ravel()
    mom[:N0, ax] = (a_ini ** 2 * fH * psi).ravel()
    del psi
del dk, Pk, kk, k2p
sgn[:N0] = 1
free()
print('%s v2 | particles %d^3, grid %d^3, box %.0f Mpc, seed %d, steps %d, a_ini %.4f | capacity %d'
      % ('GPU' if GPU else 'CPU', NP, NG, L, A.seed, A.steps, a_ini, cap), flush=True)

# ---------------- dynamics ----------------
def force_and_kick(a, kicks):
    """computes -grad(phi) at scale factor a and adds it to the momenta, times each factor in kicks, in turn
    (the second half-kick of a step and the first of the next use the same force)"""
    rho = cic_deposit(n, NG, [mass])[0]
    rho /= h ** 3                                           # comoving density, units rho_crit0
    rho -= rho.mean()
    phik = rfftn(rho)
    del rho
    phik *= GREEN
    phik *= np.float32(1.5 * H0 ** 2 / a)
    for ax, kax in enumerate((KX, KY, KZ)):
        tmp = phik * (kax * MI)
        gr = irfftn(tmp, NG).astype(f32, copy=False)        # gr = irfft(-i k phi_k) = -grad(phi)
        del tmp
        held()
        f = gr.ravel()
        for s in range(0, n, CH):
            e = min(s + CH, n)
            g = interp(f, pos[s:e], NG)
            for kf in kicks:
                mom[s:e, ax] += g * f32(kf)
        del gr, f, g
    del phik
    free()

def drift(df):
    for s in range(0, n, CH):
        e = min(s + CH, n)
        p = pos[s:e] + mom[s:e] * f32(df)
        p %= L
        pos[s:e] = p

def mean_momentum_field():
    """mass-weighted mean momentum on a coarser grid (smoothed over 2 cells): velocity of the local matter"""
    nc = NG // 2
    mom_w = lambda ax: (lambda s, e: mass(s, e) * mom[s:e, ax])
    m, *out = cic_deposit(n, nc, [mass, mom_w(0), mom_w(1), mom_w(2)])
    kc = kvec_c
    sm = xp.exp(-0.5 * (kc[0] ** 2 + kc[1] ** 2 + kc[2] ** 2) * (2 * L / nc) ** 2)
    smooth = lambda f: irfftn(rfftn(f) * sm, nc).astype(f32, copy=False)
    m = smooth(m)
    m = xp.where(m > 1e-3 * float(m.mean()), m, 1e30)
    return [smooth(o) / m for o in out], nc

kvec_c = kvec(NG // 2)
# positions of created matter: low-discrepancy R3 sequence (Roberts 2018), much quieter than random points on
# large scales; one sequence per run, continued from one injection to the next
_phi3 = 1.2207440846057596
R3 = xp.asarray([1 / _phi3, 1 / _phi3 ** 2, 1 / _phi3 ** 3], dtype=xp.float64)
R3_offset = xp.asarray(np.random.RandomState(A.seed + 1000).random_sample(3))
r3_count = 0

def quasi_uniform(m):
    global r3_count
    j = xp.arange(r3_count + 1, r3_count + m + 1, dtype=xp.float64)[:, None]
    r3_count += m
    return ((R3_offset[None, :] + j * R3[None, :]) % 1.0 * L).astype(f32)

def exchange(a):
    """add matter (positive or negative particles) to follow the comoving matter density of the model"""
    global n, n_plus, n_minus
    target = Omof(a) * L ** 3
    dM = target - M0 * (n_plus - n_minus)                   # the mass of the particles, counted exactly
    nadd = int(round(abs(dM) / m0))
    if nadd == 0:
        return 0
    if n + nadd > cap:
        raise RuntimeError('particle capacity exceeded')
    fields, nc = mean_momentum_field()
    newp = quasi_uniform(nadd)
    pos[n:n + nadd] = newp
    for ax in range(3):
        mom[n:n + nadd, ax] = cic_gather(fields[ax], newp, nc)
    sgn[n:n + nadd] = 1 if dM > 0 else -1
    n += nadd
    if dM > 0:
        n_plus += nadd
    else:
        n_minus += nadd
    return nadd if dM > 0 else -nadd

def power():
    rho = cic_deposit(n, NG, [mass])[0]
    W = M0 * (n_plus - n_minus); W2 = M0 * M0 * n           # sum of the masses and of their squares, exact
    rho *= (NG ** 3 / W)
    rho -= 1.
    dk = rfftn(rho)
    del rho
    dk *= (L / NG) ** 3
    held()
    # modes with kz = 0 or Nyquist appear once in the half-complex grid, the others twice
    wt = xp.full(KZ.shape[2], 2., dtype=f32); wt[0] = 1.; wt[-1] = 1.
    edges = np.geomspace(2 * math.pi / L, math.pi * NG / L, 61)
    Pk = np.zeros(60); Nk = np.zeros(60); Kk = np.zeros(60)
    nz = NG // 2 + 1
    step = max(1, (1 << 22) // (NG * nz))                   # slabs along the first axis, in the order of v1
    for s in range(0, NG, step):
        e = min(s + step, NG)
        p = (xp.abs(dk[s:e]) ** 2 / L ** 3 / wcic(KX[s:e]) ** 2).ravel()
        kmag = xp.sqrt(KX[s:e] ** 2 + KY ** 2 + KZ ** 2).ravel()
        w_ = xp.broadcast_to(wt[None, None, :], (e - s, NG, nz)).ravel()
        pw, kw = tonp(p * w_), tonp(kmag * w_)
        kmag, w_ = tonp(kmag), tonp(w_)
        idx = np.digitize(kmag, edges) - 1
        ok = (idx >= 0) & (idx < 60)
        Pk += np.bincount(idx[ok], weights=pw[ok], minlength=60)
        Nk += np.bincount(idx[ok], weights=w_[ok], minlength=60)
        Kk += np.bincount(idx[ok], weights=kw[ok], minlength=60)
    del dk, p, kmag, w_
    free()
    good = Nk > 0
    shot = L ** 3 * W2 / W ** 2
    return Kk[good] / Nk[good], Pk[good] / Nk[good], Nk[good], shot

alist = np.geomspace(a_ini, 1.0, A.steps + 1)
for z in zout:                                              # make sure the output redshifts are step boundaries
    alist = np.unique(np.concatenate([alist, [1 / (1 + z)]]))
res = {}
t0 = time.time()
nstep = len(alist) - 1
force_and_kick(a_ini, [kick_fac(alist[0], math.sqrt(alist[0] * alist[1]))])
for i in range(nstep):
    a1, a2 = alist[i], alist[i + 1]
    am = math.sqrt(a1 * a2)
    drift(drift_fac(a1, a2))
    added = exchange(a2)
    kicks = [kick_fac(am, a2)]                              # new particles carry the local momentum, then get the
    if i + 1 < nstep:                                       # same second half-kick as the others; then the first
        kicks.append(kick_fac(a2, math.sqrt(a2 * alist[i + 2])))      # half-kick of the next step, same force
    force_and_kick(a2, kicks)
    zc = 1 / a2 - 1
    for z in zout:
        if abs(zc - z) < 1e-6:
            kk_, pk_, nk_, shot = power()
            res['k'] = kk_; res['P_z%.2f' % z] = pk_; res['N'] = nk_; res['shot_z%.2f' % z] = shot
            plin = np.exp(np.interp(np.log(kk_), np.log(T['k']), np.log(T['Plin_z%.2f' % z])))
            r = pk_[:4] / plin[:4]
            print('  z=%.2f  P/P_lin on the 4 largest scales: %s   (particles %d, of which created %d)'
                  % (z, ' '.join('%.3f' % x for x in r), n, n - N0), flush=True)
    if i % 20 == 0:
        print('step %d/%d  a=%.4f  particles %d  %.0f s%s' % (i, nstep, a2, n, time.time() - t0,
              '  GPU memory held at most %.1f GB' % (held() / 1e9) if GPU else ''), flush=True)
    if A.memory and i + 1 >= A.memory:                      # memory test: a few steps and one power spectrum
        power()
        print('memory test: %d steps and one power spectrum in %.0f s; GPU memory held at most %.2f GB (plus the '
              'CUDA context, about 0.4)' % (i + 1, time.time() - t0, held() / 1e9), flush=True)
        sys.exit(0)
np.savez(A.name + '.npz', zout=np.array(zout), n_final=n, L=L, NP=NP, NG=NG, seed=A.seed, **res)
print('done in %.0f s -> %s.npz%s' % (time.time() - t0, A.name,
      '  (GPU memory held at most %.1f GB)' % (held() / 1e9) if GPU else ''), flush=True)

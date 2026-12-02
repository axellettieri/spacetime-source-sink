"""Particle-mesh N-body simulation for LCDM and for the source-sink model (ivac), on GPU with CuPy
(without a GPU it falls back to NumPy: small tests only).

Purpose: calibrate the non-linear matter power spectrum of the source-sink model. Pairs of simulations with the
same initial phases (LCDM and ivac, each at its best fit) are compared through the ratio of their non-linear
boosts, which cancels most numerical errors of a PM code.

Physics (comoving coordinates x, canonical momentum p = a^2 dx/dt, c = 1, lengths in Mpc):
  dx/da = p / (a^3 H),   dp/da = -grad(phi) / (a H),   lap(phi) = (3/2) H0^2 (rho_com(x) - mean) / a
  with rho_com in units of the critical density today. The expansion H(a) and the mean comoving matter density
  Omega_m,com(a) = rho_m a^3 / rho_crit0 are read from CLASS (prepara_nbody.py), so the simulation follows the
  model's background exactly.
  In the source-sink model the vacuum exchanges energy with matter without exchanging momentum (geodesic
  model): the matter created (or removed) is spatially uniform and moves with the local matter. Implemented
  by adding particles at uniform random positions with the local mean velocity, with positive mass when the
  comoving matter density grows and negative mass when it decreases. With this, the linear growth of the
  simulation reproduces the one of the modified CLASS (checked by the large-scale power, see the log).
Initial conditions: Zel'dovich at a_ini from the linear CDM+baryon spectrum of CLASS at the same redshift; the
random phases depend only on the seed, so runs with the same seed are paired.
Output: <name>.npz with k [1/Mpc], P(k) [Mpc^3] (CIC-deconvolved, raw: the Poisson shot-noise level is saved apart, since a
lattice start is sub-Poissonian) at the requested z,
number of modes, particle counts.

Usage: python nbody_ivac.py <tables.npz> <name> [--np 512 --ng 640 --L 500 --steps 300 --seed 1]"""
import numpy as np, math, os, sys, time, argparse
try:
    if os.environ.get('CPU'):
        raise ImportError
    import cupy as xp
    from cupyx import scatter_add
    GPU = True
    xp.fft.config.get_plan_cache().set_size(0)        # do not keep cuFFT plans (their work areas are large)
    if os.environ.get('MANAGED'):                     # safety net: unified memory, spills to system RAM if needed
        xp.cuda.set_allocator(xp.cuda.MemoryPool(xp.cuda.malloc_managed).malloc)
except ImportError:
    xp = np
    GPU = False
    def scatter_add(a, idx, v):
        np.add.at(a, idx, v)

def tonp(a):
    return xp.asnumpy(a) if GPU else a

def free():
    if GPU:
        xp.get_default_memory_pool().free_all_blocks()

MI = np.complex64(-1j)                                # keep all spectra in single precision

def normal(rng, shape):
    return rng.standard_normal(shape, dtype=xp.float32) if GPU else rng.standard_normal(shape).astype(np.float32)

def uniform(rng, shape):
    return rng.random_sample(shape, dtype=xp.float32) if GPU else rng.random_sample(shape).astype(np.float32)

ap = argparse.ArgumentParser()
ap.add_argument('tab'); ap.add_argument('name')
ap.add_argument('--np', type=int, default=512); ap.add_argument('--ng', type=int, default=640)
ap.add_argument('--L', type=float, default=500.); ap.add_argument('--steps', type=int, default=300)
ap.add_argument('--seed', type=int, default=1); ap.add_argument('--chunk', type=int, default=1 << 24)
A = ap.parse_args()
T = np.load(A.tab)
NP, NG, L, CH = A.np, A.ng, A.L, A.chunk
N0 = NP ** 3
f32 = xp.float32
H0 = float(T['H0'])                                   # 1/Mpc
la_t, lH_t, Om_t = np.log(T['a']), np.log(T['H']), T['Omcom']
Hof = lambda a: np.exp(np.interp(np.log(a), la_t, lH_t))
Omof = lambda a: np.interp(np.log(a), la_t, Om_t)
a_ini = float(T['a_ini'])
zout = sorted(T['zout'].tolist(), reverse=True)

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
def wcic():
    """CIC window (deposit and interpolation): deconvolved once in the force, twice in the power spectrum"""
    return (sinc(KX * h / 2) * sinc(KY * h / 2) * sinc(KZ * h / 2)) ** 2
def kmag2():
    k2 = KX ** 2 + KY ** 2 + KZ ** 2
    k2[0, 0, 0] = 1.
    return k2
GREEN = (-1. / kmag2() / wcic()).astype(f32)      # the only full-size array kept in memory
GREEN[0, 0, 0] = 0.

def cic_deposit(pos, w, n=NG):
    """mass assignment of weights w at positions pos (N,3) on an n^3 grid, in chunks"""
    grid = xp.zeros(n ** 3, dtype=f32)
    for s in range(0, len(pos), CH):
        p = pos[s:s + CH] * (n / L)
        i0 = xp.floor(p).astype(xp.int64)
        d = (p - i0).astype(f32)
        i0 %= n
        i1 = (i0 + 1) % n
        ww = w[s:s + CH]
        for cx in (0, 1):
            ix = i1[:, 0] if cx else i0[:, 0]; wx = d[:, 0] if cx else 1 - d[:, 0]
            for cy in (0, 1):
                iy = i1[:, 1] if cy else i0[:, 1]; wy = d[:, 1] if cy else 1 - d[:, 1]
                for cz in (0, 1):
                    iz = i1[:, 2] if cz else i0[:, 2]; wz = d[:, 2] if cz else 1 - d[:, 2]
                    scatter_add(grid, (ix * n + iy) * n + iz, ww * wx * wy * wz)
    return grid.reshape(n, n, n)

def cic_gather(field, pos, n=NG):
    out = xp.empty(len(pos), dtype=f32)
    f = field.ravel()
    for s in range(0, len(pos), CH):
        p = pos[s:s + CH] * (n / L)
        i0 = xp.floor(p).astype(xp.int64)
        d = (p - i0).astype(f32)
        i0 %= n
        i1 = (i0 + 1) % n
        acc = xp.zeros(len(p), dtype=f32)
        for cx in (0, 1):
            ix = i1[:, 0] if cx else i0[:, 0]; wx = d[:, 0] if cx else 1 - d[:, 0]
            for cy in (0, 1):
                iy = i1[:, 1] if cy else i0[:, 1]; wy = d[:, 1] if cy else 1 - d[:, 1]
                for cz in (0, 1):
                    iz = i1[:, 2] if cz else i0[:, 2]; wz = d[:, 2] if cz else 1 - d[:, 2]
                    acc += f[(ix * n + iy) * n + iz] * wx * wy * wz
        out[s:s + CH] = acc
    return out

# ---------------- initial conditions (Zel'dovich) ----------------
cap = int(N0 * (1 + float(T['abs_dM_frac']) + 0.02)) + 1000     # room for created/removed matter
pos = xp.zeros((cap, 3), dtype=f32)
mom = xp.zeros((cap, 3), dtype=f32)
w = xp.zeros(cap, dtype=f32)
m0 = Omof(a_ini) * L ** 3 / N0
n = N0
rng = xp.random.RandomState(A.seed)
k1 = (2 * math.pi * xp.fft.fftfreq(NP, d=L / NP)).astype(f32)
kz1 = (2 * math.pi * xp.fft.rfftfreq(NP, d=L / NP)).astype(f32)
kx, ky, kz = k1[:, None, None], k1[None, :, None], kz1[None, None, :]
kk = xp.sqrt(kx ** 2 + ky ** 2 + kz ** 2)
Pk = xp.asarray(np.interp(np.log(np.maximum(tonp(kk), 1e-6)), np.log(T['k']), T['P_ini'], left=0., right=0.).astype(np.float32))
noise = normal(rng, (NP, NP, NP))
dk = xp.fft.rfftn(noise) * xp.sqrt(Pk / (L / NP) ** 3)       # unit-variance white noise -> P(k)
del noise
dk[0, 0, 0] = 0
dk[kk > math.pi * NP / L] = 0                                   # no power beyond the particle Nyquist frequency
q = (xp.arange(NP, dtype=f32) + 0.5) * (L / NP)
k2p = xp.where(kk == 0, 1., kk ** 2)
fH = float(T['f_ini']) * Hof(a_ini)
for ax, kax in enumerate((kx, ky, kz)):
    psi = xp.fft.irfftn(dk * (kax / k2p * np.complex64(1j)), s=(NP,) * 3).astype(f32)
    qq = xp.broadcast_to(q[:, None, None] if ax == 0 else (q[None, :, None] if ax == 1 else q[None, None, :]), (NP,) * 3)
    pos[:N0, ax] = ((qq + psi) % L).ravel()
    mom[:N0, ax] = (a_ini ** 2 * fH * psi).ravel()
    del psi
del dk, Pk, kk, k2p
w[:N0] = m0
free()
print('%s | particles %d^3, grid %d^3, box %.0f Mpc, seed %d, steps %d, a_ini %.4f | capacity %d'
      % ('GPU' if GPU else 'CPU', NP, NG, L, A.seed, A.steps, a_ini, cap), flush=True)

# ---------------- dynamics ----------------
def accel(pos_n, w_n, a):
    rho = cic_deposit(pos_n, w_n) / h ** 3                  # comoving density, units rho_crit0
    rho -= rho.mean()
    phik = xp.fft.rfftn(rho)
    del rho
    phik *= GREEN
    phik *= np.float32(1.5 * H0 ** 2 / a)
    g = []
    for kax in (KX, KY, KZ):
        tmp = phik * (kax * MI)
        gr = xp.fft.irfftn(tmp, s=(NG,) * 3).astype(f32)
        del tmp
        g.append(cic_gather(gr, pos_n))                       # gr = irfft(-i k phi_k) = -grad(phi)
        del gr
    del phik
    free()
    return g

def mean_momentum_field(pos_n, w_n, mom_n):
    """mass-weighted mean momentum on a coarser grid (smoothed over 2 cells): velocity of the local matter"""
    nc = NG // 2
    m = cic_deposit(pos_n, w_n, nc)
    out = []
    kc = kvec_c
    for ax in range(3):
        pm = cic_deposit(pos_n, w_n * mom_n[:, ax], nc)
        out.append(pm)
    sm = xp.exp(-0.5 * (kc[0] ** 2 + kc[1] ** 2 + kc[2] ** 2) * (2 * L / nc) ** 2)
    smooth = lambda f: xp.fft.irfftn(xp.fft.rfftn(f) * sm, s=f.shape).astype(f32)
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
    global n
    target = Omof(a) * L ** 3
    dM = target - float(w[:n].sum())
    nadd = int(round(abs(dM) / m0))
    if nadd == 0:
        return 0
    if n + nadd > cap:
        raise RuntimeError('particle capacity exceeded')
    fields, nc = mean_momentum_field(pos[:n], w[:n], mom[:n])
    newp = quasi_uniform(nadd)
    pos[n:n + nadd] = newp
    for ax in range(3):
        mom[n:n + nadd, ax] = cic_gather(fields[ax], newp, nc)
    w[n:n + nadd] = m0 if dM > 0 else -m0
    n += nadd
    return nadd if dM > 0 else -nadd

def power(pos_n, w_n):
    rho = cic_deposit(pos_n, w_n)
    W = float(w_n.sum()); W2 = float((w_n * w_n).sum())
    d = rho * (NG ** 3 / W) - 1.
    dk = xp.fft.rfftn(d) * (L / NG) ** 3
    del d, rho
    p = (xp.abs(dk) ** 2 / L ** 3 / wcic() ** 2).ravel()
    del dk
    kmag = xp.sqrt(kmag2()).ravel()
    kmag[0] = 0
    # modes with kz = 0 or Nyquist appear once in the half-complex grid, the others twice
    wt = xp.full(KZ.shape[2], 2., dtype=f32); wt[0] = 1.; wt[-1] = 1.
    wt = xp.broadcast_to(wt[None, None, :], (NG, NG, NG // 2 + 1)).ravel()
    edges = np.geomspace(2 * math.pi / L, math.pi * NG / L, 61)
    idx = xp.asarray(np.digitize(tonp(kmag), edges) - 1)
    ok = (idx >= 0) & (idx < 60)
    Pk = xp.zeros(60); Nk = xp.zeros(60); Kk = xp.zeros(60)
    scatter_add(Pk, idx[ok], (p * wt)[ok]); scatter_add(Nk, idx[ok], wt[ok]); scatter_add(Kk, idx[ok], (kmag * wt)[ok])
    del p, kmag, wt, idx, ok
    free()
    Nk_ = tonp(Nk)
    good = Nk_ > 0
    shot = L ** 3 * W2 / W ** 2
    return tonp(Kk)[good] / Nk_[good], tonp(Pk)[good] / Nk_[good], Nk_[good], shot

alist = np.geomspace(a_ini, 1.0, A.steps + 1)
for z in zout:                                              # make sure the output redshifts are step boundaries
    alist = np.unique(np.concatenate([alist, [1 / (1 + z)]]))
res = {}
t0 = time.time()
g = accel(pos[:n], w[:n], a_ini)
for i in range(len(alist) - 1):
    a1, a2 = alist[i], alist[i + 1]
    am = math.sqrt(a1 * a2)
    kf = kick_fac(a1, am)
    for ax in range(3):
        mom[:n, ax] += g[ax] * f32(kf)
    df = drift_fac(a1, a2)
    pos[:n] = (pos[:n] + mom[:n] * f32(df)) % L
    added = exchange(a2)
    g = accel(pos[:n], w[:n], a2)
    kf = kick_fac(am, a2)
    for ax in range(3):                                     # new particles carry the local momentum, then get the
        mom[:n, ax] += g[ax] * f32(kf)                      # same second half-kick as the others
    zc = 1 / a2 - 1
    for z in zout:
        if abs(zc - z) < 1e-6:
            kk_, pk_, nk_, shot = power(pos[:n], w[:n])
            res['k'] = kk_; res['P_z%.2f' % z] = pk_; res['N'] = nk_; res['shot_z%.2f' % z] = shot
            plin = np.exp(np.interp(np.log(kk_), np.log(T['k']), np.log(T['Plin_z%.2f' % z])))
            r = pk_[:4] / plin[:4]
            print('  z=%.2f  P/P_lin on the 4 largest scales: %s   (particles %d, of which created %d)'
                  % (z, ' '.join('%.3f' % x for x in r), n, n - N0), flush=True)
    if i % 20 == 0:
        print('step %d/%d  a=%.4f  particles %d  %.0f s' % (i, len(alist) - 1, a2, n, time.time() - t0), flush=True)
np.savez(A.name + '.npz', zout=np.array(zout), n_final=n, L=L, NP=NP, NG=NG, seed=A.seed, **res)
print('done in %.0f s -> %s.npz' % (time.time() - t0, A.name), flush=True)

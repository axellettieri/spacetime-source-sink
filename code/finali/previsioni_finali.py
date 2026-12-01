"""Final predictions (v1.2) from the full-likelihood chains: distances measured by DESI, growth f*sigma8, S8,
for the source-sink model and for LCDM, as posterior mean and 68% spread (CLASS on random samples of the chains)."""
import sys, json, math, glob, numpy as np
sys.path.insert(0, '/home/claude/lensing')
from classy import Class
CH = '/mnt/user-data/uploads/ModelloSorgentePozzo/calcoli_finali/catene'
CLOCK = '/home/claude/spacetime-source-sink/code/cobaya/clock_fine.dat'
ZB = [0.295, 0.510, 0.706, 0.934, 1.321, 1.484, 2.330]          # DESI DR2 effective redshifts
ZF = [0.3, 0.5, 0.7, 0.9, 1.2, 1.5, 1.8]
COMMON = dict(N_ur=2.0328, N_ncdm=1, m_ncdm=0.06, output='mPk', z_max_pk=2.5, **{'P_k_max_1/Mpc': 2.})
rng = np.random.default_rng(12)

def samples(m, n):
    fs = sorted(glob.glob('%s/%s.[0-9].txt' % (CH, m))); names = open(fs[0]).readline().lstrip('#').split()
    D = np.concatenate([np.loadtxt(f)[int(0.3 * len(np.loadtxt(f, usecols=0))):] for f in fs])
    idx = rng.choice(len(D), size=n, p=D[:, 0] / D[:, 0].sum())
    return [dict(zip(names, D[i])) for i in idx]

def closure(a):
    c = Class(); corr = 0.69
    def F(h):
        nonlocal corr
        for _ in range(40):
            c.struct_cleanup(); c.set(dict(a, h=h, Omega_ivac_corr=corr)); c.compute(level=['background'])
            lam = c.Omega_Lambda(); bg = c.get_background()
            need = (bg['(.)rho_cdm'][-1] + bg['(.)rho_ivac'][-1]) / bg['(.)rho_crit'][-1] - a['omega_cdm'] / h / h
            if abs(lam) < 1e-10: break
            corr += lam
        return need - corr
    h0, h1 = 0.68, 0.675; f0 = F(h0)
    for _ in range(50):
        f1 = F(h1)
        if abs(f1) < 1e-7: break
        h0, h1, f0 = h1, h1 - f1 * (h1 - h0) / (f1 - f0), f1
    c.struct_cleanup(); return h1, corr - 1e-8

def observables(c):
    rd = c.rs_drag(); out = {}
    for z in ZB:
        DM = c.angular_distance(z) * (1 + z); DH = 1 / c.Hubble(z); DV = (z * DM * DM * DH) ** (1 / 3)
        out['DM/rd@%.3f' % z] = DM / rd; out['DH/rd@%.3f' % z] = DH / rd; out['DV/rd@%.3f' % z] = DV / rd
    h = c.h(); bg = c.get_background(); zb = bg['z'][::-1]
    qH = bg['(.)Q_ivac/H'][::-1] if '(.)Q_ivac/H' in bg else 0 * zb
    rm = (bg['(.)rho_b'] + bg['(.)rho_cdm'])[::-1]
    for z in ZF:
        dz = 0.01; s = lambda zz: c.sigma(8 / h, zz)
        dsdlna = -(1 + z) * (s(z + dz) - s(z - dz)) / (2 * dz)
        # what redshift-space distortions measure is the velocity field, i.e. the growth driven by gravity:
        # d sigma8/d ln a minus the dilution of the contrast by the energy exchanged smoothly with matter (Q/H per e-fold)
        corr = np.interp(z, zb, qH) / np.interp(z, zb, rm) * s(z)
        out['fs8@%.1f' % z] = dsdlna - corr
        out['dsdlna@%.1f' % z] = dsdlna
    Om = (bg['(.)rho_b'][-1] + bg['(.)rho_cdm'][-1] + bg['(.)rho_ncdm[0]'][-1]) / bg['(.)rho_crit'][-1]
    out['sigma8'] = c.sigma8(); out['S8'] = c.sigma8() * math.sqrt(Om / 0.3); out['Om'] = Om; out['H0'] = 100 * h; out['rd'] = rd
    return out

def run_ivac(p):
    a = dict(omega_b=p['omega_b'], omega_cdm=p['omega_cdm'], n_s=p['n_s'], A_s=p['A_s'], tau_reio=p['tau_reio'],
             ivac_alpha=p['ivac_alpha'], ivac_gamma=p['ivac_gamma'], ivac_omega_ref=p['omega_b'] + p['omega_cdm'] + 0.06 / 93.14,
             ivac_clock=CLOCK, N_ur=2.0328, N_ncdm=1, m_ncdm=0.06)
    h, corr = closure(a)
    c = Class(); c.set(dict(COMMON, **{k: v for k, v in a.items() if k not in ('N_ur', 'N_ncdm', 'm_ncdm')}, h=h, Omega_ivac_corr=corr)); c.compute()
    o = observables(c); c.struct_cleanup(); return o

def run_lcdm(p):
    c = Class(); c.set(dict(COMMON, omega_b=p['omega_b'], omega_cdm=p['omega_cdm'], n_s=p['n_s'], A_s=p['A_s'], tau_reio=p['tau_reio'], H0=p['H0'])); c.compute()
    o = observables(c); c.struct_cleanup(); return o

N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
res = {}
for m, fn in (('ivac', run_ivac), ('lcdm', run_lcdm)):
    rows = []
    for p in samples(m, N):
        try: rows.append(fn(p))
        except Exception as e: print(m, 'failed', str(e)[:80])
    keys = rows[0].keys()
    res[m] = {k: (float(np.mean([r[k] for r in rows])), float(np.std([r[k] for r in rows]))) for k in keys}
    print(m, len(rows), 'samples')
json.dump(res, open('previsioni_finali.json', 'w'), indent=1)
print('%-14s %18s %18s %8s' % ('quantity', 'source-sink', 'LCDM', 'diff%'))
for k in res['ivac']:
    a, b = res['ivac'][k], res['lcdm'][k]
    print('%-14s %10.4f ± %.4f %10.4f ± %.4f %+7.2f' % (k, a[0], a[1], b[0], b[1], 100 * (a[0] / b[0] - 1)))

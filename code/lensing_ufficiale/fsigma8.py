"""Growth of structure: f sigma8(z) predicted by LCDM, w0wa and the source-sink model, against the DESI DR1
full-shape (ShapeFit) measurements (DESI 2024 V, arXiv:2411.12021, Eqs. 31-42: f sigma_s8 with the diagonal of
their covariance; the correlations with D_H/D_M, about -0.6, are neglected).

Redshift-space distortions measure velocities. In the source-sink model matter is exchanged uniformly
(delta Q = 0, the same assumption as the paired N-body runs, where created particles take the local mean
momentum), so the continuity equation reads  d(delta)/dt = -theta - Gamma delta,  Gamma = d ln(rho_m a^3)/dt.
The velocity growth rate is then  f_v = f_delta + Gamma/H = f_delta + d ln(rho_m a^3)/d ln a,  and the RSD
observable is f_v sigma8. For LCDM and w0wa the extra term is ~0 (only massive neutrinos).

Usage (in ~/calcoli_finali, with the N-body variables set for the model as in the other runs):
  python fsigma8.py [--n N]      best fits, plus N posterior samples from the chains with weak lensing (default 60)
"""
import sys, glob, yaml
import numpy as np
from cobaya.model import get_model

DESI = [  # z_eff, f sigma_s8, error  (BGS, LRG1, LRG2, LRG3, ELG2, QSO)
    (0.295, 0.396326, 0.090), (0.510, 0.547632, 0.059), (0.706, 0.479541, 0.048),
    (0.919, 0.438454, 0.041), (1.317, 0.372661, 0.034), (1.491, 0.436849, 0.046)]
RUNS = {'lcdm': ('mincat', 'lente'), 'w0wa': ('giro3', None), 'ivac': ('nbk2', 'lente')}
NS = int(sys.argv[sys.argv.index('--n') + 1]) if '--n' in sys.argv else 60
ZG = np.linspace(0., 2.0, 81)


def minimum(f):
    out = {}
    for line in open(f):
        p = line.split()
        if len(p) >= 3 and p[0].isdigit():
            out[p[2]] = float(p[1])
    return out


def build(model, src):
    info = yaml.safe_load(open(sorted(glob.glob(f'catene/{model}_{src}*updated.yaml'))[0]))
    for k in ('sampler', 'output', 'resume', 'force'):
        info.pop(k, None)
    # keep only the cosmology: drop the likelihoods' nuisance parameters and their chi2/prior bookkeeping
    nuis = {'A_planck', 'amp_143', 'amp_217', 'amp_143x217', 'n_143', 'n_217', 'n_143x217', 'calTE', 'calEE'}
    info['params'] = {k: v for k, v in info['params'].items()
                      if not (k in nuis or k.startswith(('chi2', 'minuslogprior', 'kids_', 'des_')))}
    for th in info['theory'].values():
        if isinstance(th, dict):
            for k in ('input_params', 'output_params'):
                th.pop(k, None)
    info.pop('prior', None)
    for th in info['theory'].values():
        if isinstance(th, dict):
            th['stop_at_error'] = True          # show CLASS errors instead of a silent -inf
            ea = th.get('extra_args') or {}
            for k in ('lensing', 'l_max_scalars'):  # no CMB spectra are needed here
                ea.pop(k, None)
    info['likelihood'] = {'fs8': {'external': lambda _self=None: 0.,
                                  'requires': {'sigma8_z': {'z': ZG}, 'rho_m_class': {'z': ZG}}}}
    m = get_model(info)
    return m, list(m.parameterization.sampled_params())


def fs8(m, names, point):
    missing = [k for k in names if k not in point]
    if missing:
        raise ValueError(f'point lacks {missing}')
    lp = m.logposterior({k: point[k] for k in names})
    if not np.isfinite(lp.logpost):
        raise ValueError(f'log-posterior {lp.logpost}, log-priors {lp.logpriors}')
    p = m.provider
    s8 = np.asarray(p.get_sigma8_z(ZG))
    rho = p.get_rho_m_class(ZG)
    lna = -np.log1p(ZG)
    f_delta = np.gradient(np.log(s8), lna)
    gam = np.gradient(np.log(rho * (1 + ZG) ** -3), lna)
    return s8, f_delta, gam


def chi2(z, fv_s8):
    zd, y, e = np.array(DESI).T
    return float(np.sum(((np.interp(zd, z, fv_s8) - y) / e) ** 2))


rng = np.random.default_rng(1)
print('DESI DR1 ShapeFit f sigma_s8:', ', '.join('z=%.2f: %.3f+-%.3f' % d for d in DESI))
for model, (src, chains) in RUNS.items():
    m, names = build(model, src)
    best = minimum(f'catene/{model}_{src}.minimum')
    s8, fd, gam = fs8(m, names, best)
    fv = (fd + gam) * s8
    print(f'\n== {model} (best fit {src})  chi2 vs DESI fsigma8: velocity {chi2(ZG, fv):.2f}, '
          f'density-growth only {chi2(ZG, fd * s8):.2f}')
    for zd, y, e in DESI:
        i = np.argmin(abs(ZG - zd))
        print('  z=%.2f  sigma8=%.3f  f_delta=%.3f  Gamma/H=%+.3f  f_v sigma8=%.3f   DESI %.3f+-%.3f'
              % (zd, s8[i], fd[i], gam[i], fv[i], y, e))
    if chains and NS > 0:
        files = sorted(glob.glob(f'catene/{model}_{chains}.[0-9].txt'))
        head = open(files[0]).readline().lstrip('#').split()
        D = np.concatenate([d[int(0.3 * len(d)):] for d in (np.loadtxt(f) for f in files)])
        idx = rng.choice(len(D), NS, p=D[:, 0] / D[:, 0].sum())
        S, C = [], []
        for i in idx:
            pt = dict(zip(head, D[i]))
            try:
                s8, fd, gam = fs8(m, names, pt)
            except Exception:
                continue
            S.append((fd + gam) * s8); C.append(chi2(ZG, S[-1]))
        S = np.array(S)
        lo, me, hi = np.percentile(S, [16, 50, 84], axis=0)
        print(f'  posterior ({len(S)} samples): chi2 vs DESI median {np.median(C):.2f}')
        for zd, y, e in DESI:
            i = np.argmin(abs(ZG - zd))
            print('  z=%.2f  f_v sigma8 = %.3f [%.3f, %.3f]' % (zd, me[i], lo[i], hi[i]))

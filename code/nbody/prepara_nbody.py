"""Tables for nbody_ivac.py from the best fit of a model (cobaya minimum with lensing, round 3):
expansion H(a), comoving matter density Omega_m,com(a) = rho_m a^3 / rho_crit0, linear CDM+baryon power spectrum
at the initial redshift and at the output redshifts, growth rate at the start, from the modified CLASS.
Usage (in ~/calcoli_finali): python prepara_nbody.py lcdm ivac   -> nbody/tables_<model>.npz"""
import sys, os, glob, yaml, numpy as np
from classy import Class

Z_INI = 49.
ZOUT = [2.0, 1.5, 1.0, 0.75, 0.5, 0.25, 0.0]
os.makedirs('nbody', exist_ok=True)

for model in sys.argv[1:]:
    best = {}
    for line in open(f'catene/{model}_giro3.minimum'):
        p = line.split()
        if len(p) >= 3 and p[0].isdigit():
            best[p[2]] = float(p[1])
    info = yaml.safe_load(open(sorted(glob.glob(f'catene/{model}_giro3*updated.yaml'))[0]))
    th = next(iter(info['theory'].values()))
    ex = dict(th.get('extra_args', {}))
    for k in ('non_linear', 'hmcode_version', 'lensing', 'nonlinear_min_k_max', 'output', 'l_max_scalars'):
        ex.pop(k, None)
    args = dict(ex, omega_b=best['omega_b'], omega_cdm=best['omega_cdm'], n_s=best['n_s'],
                A_s=1e-10 * np.exp(best['logA']), tau_reio=best['tau_reio'], h=best['H0'] / 100)
    if model == 'ivac':
        args.update(ivac_alpha=np.exp(best['logalpha']), ivac_gamma=np.exp(best['loggamma']),
                    ivac_clock=th.get('clock_file', 'clock_fine.dat'),
                    ivac_omega_ref=best['omega_b'] + best['omega_cdm'] + float(ex.get('m_ncdm', 0.06)) / 93.14,
                    Omega_ivac_corr=best['Omega_ivac_corr'] - 1e-8)
    args.update({'output': 'mPk', 'z_max_pk': Z_INI + 1, 'P_k_max_1/Mpc': 60.})
    c = Class(); c.set(args); c.compute()
    bg = c.get_background()
    z = bg['z']; a = 1 / (1 + z)                                  # CLASS background: from early times to today
    H = bg['H [1/Mpc]']
    H0 = H[-1]
    Om = (bg['(.)rho_b'] + bg['(.)rho_cdm']) * a ** 3 / H0 ** 2
    sel = (a > 0.9 / (1 + Z_INI)) & (a <= 1.)
    a, H, Om = a[sel], H[sel], Om[sel]
    k = np.geomspace(1e-4, 50., 600)
    pcb = getattr(c, 'pk_cb_lin', None) or c.pk_lin
    P = lambda zz: np.array([pcb(kk, zz) for kk in k])
    Pini = P(Z_INI)
    dz = 0.5
    f_ini = -(1 + Z_INI) / 2 * (np.log(pcb(0.05, Z_INI + dz)) - np.log(pcb(0.05, Z_INI - dz))) / (2 * dz)
    out = dict(H0=H0, a=a, H=H, Omcom=Om, a_ini=1 / (1 + Z_INI), k=k, P_ini=Pini, f_ini=f_ini, zout=np.array(ZOUT),
               abs_dM_frac=np.abs(np.diff(Om)).sum() / Om[0], sigma8=c.sigma8())
    for zz in ZOUT:
        out['Plin_z%.2f' % zz] = P(zz)
    # HMcode 2020 without baryonic feedback (the simulations are matter only), for the comparison; for the
    # source-sink model both with the true growth history and with the constant-vacuum approximation
    variants = [('true', None), ('const', 'const')] if model == 'ivac' else [('true', None)]
    for tag, env in variants:
        if env:
            os.environ['IVAC_HMCODE_GROWTH'] = env
        else:
            os.environ.pop('IVAC_HMCODE_GROWTH', None)
        c2 = Class()
        c2.set(dict(args, non_linear='hmcode', hmcode_version='2020', z_max_pk=5., nonlinear_min_k_max=60.))
        c2.compute()
        pnl = getattr(c2, 'pk_cb', None) or c2.pk
        for zz in ZOUT:
            out['Phm_%s_z%.2f' % (tag, zz)] = np.array([pnl(kk, zz) for kk in k])
        c2.struct_cleanup()
    os.environ.pop('IVAC_HMCODE_GROWTH', None)
    np.savez(f'nbody/tables_{model}.npz', **out)
    print(f'{model}: H0 {H0 * 299792.458:.2f}  sigma8 {c.sigma8():.4f}  f_ini {f_ini:.4f}  '
          f'Om_com(a_ini) {Om[0]:.4f} -> today {Om[-1]:.4f}  |dM|/M {out["abs_dM_frac"]:.3f}')

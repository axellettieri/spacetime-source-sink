"""Predictions of the source-sink model with the stellar clock for future data (frozen before the 2027 releases).

From the equal-weight sample of the Monte Carlo chains (catene/ivacst_catena.campioni.txt, from catena_stellare.py:
weak lensing + Pantheon+, the reference row of protocollo_stellare.md), each point is run through the modified CLASS
and the quantities that the next surveys measure are computed: H(z), the BAO distances D_M/r_d, D_H/r_d, D_V/r_d at
the redshifts of DESI, E_G(z) (lensing against velocities), and f sigma8(z) from linear theory (velocity growth, the one that redshift-space distortions measure, and density
growth: they differ in this model, see code/finali/README.md). Bands: median, 68% and 95% of the sample. For comparison,
the same quantities at the best fits of LCDM and w0wa with the same data (catene/lcdm_pp.best.txt, w0wa_pp.best.txt;
single points, not bands: no chains were run for them).

Usage: python predizioni_stellare.py <folder of the chain results> <folder of the best-fit results> [processes]
Writes predizioni_stellare.csv (one row per quantity and redshift) and predizioni_stellare.md (summary table)
into the current folder. Needs the CLASS of class_ivac.patch and clock_stellare.dat in the current folder."""
import multiprocessing as mp
import os
import sys

import numpy as np
import yaml

CHAIN_DIR, BEST_DIR = sys.argv[1], sys.argv[2]
NPROC = int(sys.argv[3]) if len(sys.argv) > 3 else 2
C_KMS = 299792.458
Z_BAO = (0.295, 0.510, 0.706, 0.934, 1.321, 1.484, 2.330)      # effective redshifts of the DESI DR2 BAO bins
Z_H = (0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0)
Z_EG = (0.32, 0.57, 0.70, 1.00)                                  # redshifts of the E_G measurements (LOWZ, CMASS, ...)
Z_FS8 = (0.1, 0.3, 0.5, 0.7, 0.9, 1.1, 1.4, 1.8)                # z_max_pk 3.5 leaves room for the derivative


def read_table(path):
    head = open(path).readline().lstrip('#').split()
    return head, np.loadtxt(path, ndmin=2)


def extra_args(run):
    info = yaml.safe_load(open(os.path.join(BEST_DIR, run + '.yaml')))
    ex = dict(next(iter(info['theory'].values())).get('extra_args', {}))
    for k in ('non_linear', 'hmcode_version', 'nonlinear_min_k_max', 'lensing'):   # linear theory is enough here
        ex.pop(k, None)
    return ex


def class_args(model, p, ex):
    args = dict(ex, omega_b=p['omega_b'], omega_cdm=p['omega_cdm'], n_s=p['n_s'], A_s=1e-10 * np.exp(p['logA']),
                tau_reio=p['tau_reio'], h=p['H0'] / 100, output='mPk', z_max_pk=3.5, **{'P_k_max_1/Mpc': 2.0})
    if model == 'ivacst':          # as prepara_nbody_stellare.py: H0 and Omega_ivac_corr from the closure of the point
        args.update(ivac_alpha=np.exp(p['logalpha']), ivac_gamma=np.exp(p['loggamma']), ivac_clock='clock_stellare.dat',
                    ivac_omega_ref=p['omega_b'] + p['omega_cdm'] + float(ex.get('m_ncdm', 0.06)) / 93.14,
                    Omega_ivac_corr=p['Omega_ivac_corr'] - 1e-8)
    elif model == 'w0wa':
        args.update(w0_fld=p['w0_fld'], wa_fld=p['wa_fld'])
    return args


def observables(task):
    model, p, ex = task
    from classy import Class
    c = Class()
    try:
        c.set(class_args(model, p, ex))
        c.compute()
        rd = c.rs_drag()
        out = {'H0': c.Hubble(0) * C_KMS, 'rdrag': rd}
        for z in Z_H:
            out['H(z=%.2f)' % z] = c.Hubble(z) * C_KMS
        for z in Z_BAO:
            dm, dh = c.angular_distance(z) * (1 + z), 1 / c.Hubble(z)
            out['D_M/r_d(z=%.3f)' % z] = dm / rd
            out['D_H/r_d(z=%.3f)' % z] = dh / rd
            out['D_V/r_d(z=%.3f)' % z] = (z * dm * dm * dh) ** (1 / 3) / rd
        # growth as in code/finali/previsioni_finali.py: redshift-space distortions measure velocities, i.e.
        # d sigma8/d ln a minus the dilution of the contrast by the energy exchanged smoothly with matter (Q/H per
        # e-fold, zero for LCDM and w0wa); the density growth alone is kept too
        h, bg = c.h(), c.get_background()
        zb = bg['z'][::-1]
        qH = bg['(.)Q_ivac/H'][::-1] if '(.)Q_ivac/H' in bg else 0 * zb
        rm = (bg['(.)rho_b'] + bg['(.)rho_cdm'])[::-1]
        s8 = lambda zz: c.sigma(8 / h, zz)
        for z in Z_FS8:
            dz = 0.01
            dsdlna = -(1 + z) * (s8(z + dz) - s8(z - dz)) / (2 * dz)
            out['fsigma8 velocity(z=%.2f)' % z] = dsdlna - np.interp(z, zb, qH) / np.interp(z, zb, rm) * s8(z)
            out['fsigma8 density(z=%.2f)' % z] = dsdlna
        bgm = bg['(.)rho_b'][-1] + bg['(.)rho_cdm'][-1] + bg['(.)rho_ncdm[0]'][-1]
        om = bgm / bg['(.)rho_crit'][-1]
        out['sigma8'], out['Omega_m'], out['S8'] = c.sigma8(), om, c.sigma8() * np.sqrt(om / 0.3)
        out['sigma8*Omega_m'] = c.sigma8() * om          # amplitude of the weak-lensing signal (section 4.10 of v1.8)
        # E_G = lensing / velocities. With general relativity the lensing potential is sourced by the matter density,
        # rho_m(a) delta = (rho_m a^3) a^-3 delta: in this model rho_m a^3 is not constant (matter is created), so
        # E_G = Omega_m0 [rho_m a^3](z) / [rho_m a^3](0) / f_v(z), with f_v the velocity growth rate. LCDM and w0wa:
        # the ratio is 1 (massive neutrinos aside) and E_G = Omega_m0 / f(z), the usual prediction.
        m3 = rm * (1 + zb) ** -3
        for z in Z_EG:
            dz = 0.01
            dsdlna = -(1 + z) * (s8(z + dz) - s8(z - dz)) / (2 * dz)
            fv = (dsdlna - np.interp(z, zb, qH) / np.interp(z, zb, rm) * s8(z)) / s8(z)
            out['E_G(z=%.2f)' % z] = om * np.interp(z, zb, m3) / m3[0] / fv
        return out
    except Exception as e:                                     # a point CLASS cannot compute: counted, not hidden
        return {'error': str(e)[:200]}
    finally:
        c.struct_cleanup()


def main():
    head, rows = read_table(os.path.join(CHAIN_DIR, 'catene', 'ivacst_catena.campioni.txt'))
    ex = extra_args('ivacst_pp')
    tasks = [('ivacst', dict(zip(head, r)), ex) for r in rows][:int(os.environ.get('PRED_MAX', len(rows)))]
    ref = {}
    for model, run in (('lcdm', 'lcdm_pp'), ('w0wa', 'w0wa_pp')):
        h, t = read_table(os.path.join(BEST_DIR, 'catene', run + '.best.txt'))
        ref[model] = observables((model, dict(zip(h, t[0])), extra_args(run)))
    with mp.get_context('fork').Pool(NPROC) as pool:
        res = pool.map(observables, tasks, chunksize=4)
    bad = [r['error'] for r in res if 'error' in r]
    good = [r for r in res if 'error' not in r]
    # the closure of each point must be reproduced: H0 from CLASS against H0 of the chain
    dh0 = np.array([r['H0'] - t[1]['H0'] for r, t in zip(res, tasks) if 'error' not in r])
    keys = list(good[0])
    lines = ['quantity,median,lo68,hi68,lo95,hi95,lcdm_bestfit,w0wa_bestfit']
    for k in keys:
        v = np.array([g[k] for g in good])
        q = np.percentile(v, [50, 16, 84, 2.5, 97.5])
        lines.append('%s,%s,%.6g,%.6g' % (k, ','.join('%.6g' % x for x in q), ref['lcdm'][k], ref['w0wa'][k]))
    open('predizioni_stellare.csv', 'w').write('\n'.join(lines) + '\n')
    md = ['# Predictions of the stellar clock (source-sink model) for future data', '',
          'From %d points of the chains (equal-weight sample; %d could not be computed). Closure check: H0 from CLASS '
          'minus H0 of the chain, largest |difference| %.2g km/s/Mpc. LCDM and w0wa: their best fits with the same data '
          '(single points).' % (len(good), len(bad), np.abs(dh0).max()), '',
          '| Quantity | Median | 68% | 95% | LCDM best fit | w0wa best fit |', '|---|---|---|---|---|---|']
    for ln in lines[1:]:
        k, m, l1, h1, l2, h2, lc, ww = ln.split(',')
        md.append('| %s | %s | %s – %s | %s – %s | %s | %s |' % (k, m, l1, h1, l2, h2, lc, ww))
    open('predizioni_stellare.md', 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))
    if bad:
        print('\nerrors (first 3):', bad[:3])


if __name__ == '__main__':
    main()

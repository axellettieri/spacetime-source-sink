"""Quick check of the stellar clock with the code of the final analysis (background only).
The expansion history comes from the modified CLASS, through the closure of the analysis (ivac_theory), with the clock
table given; the data are those of the quick comparison (DESI DR2 BAO, supernovae, compressed Planck priors:
revisione_v18/quick.py). No weak lensing and no CMB spectra: an indication, and the starting point for the final runs.

For each clock table: best fit in (omega_m, omega_b, ln alpha, ln gamma) with Pantheon+, then the same model
re-minimized with the other supernova samples. LCDM, w0wa and the stellar-clock model of the quick comparison
(fit3.py, 'cum') are fitted with the same data for reference.

Acoustic scale of the compressed Planck prior. The quick comparison (fit3.py, quick.py) uses the published value
l_A = 301.471 with its own approximate formula for the sound horizon. For LCDM at the Planck 2018 values that formula
gives 302.39: the prior was applied 0.3% (10 sigma) away from what Planck measures (found on 19 December 2026; see
revisione_v18/quick_calibrato.py). Here the target is by default the value the formula gives at the Planck reference
point, so that LCDM at the Planck values has chi2 = 0; --pubblicato keeps 301.471 (the quick comparison as
published, for reference).

Usage (in the run folder, where ivac_theory.py and the clock files are):
  python controllo_rapido_stellare.py <data folder of scarica_dati.py> <folder of quick.py> <out.json> [clock ...]
                                      [--pubblicato] [--riprendi]
  --riprendi  continues an interrupted run: the fits already written to <out.json>.log are not repeated"""
import os, re, sys, math, json, time, types
import numpy as np
from scipy.optimize import minimize, brentq
from multiprocessing import Pool

PUBLISHED = '--pubblicato' in sys.argv
RESUME = '--riprendi' in sys.argv                  # fits already written to <out.json>.log are not repeated
_args = [a for a in sys.argv[1:] if not a.startswith('--')]
DATA, QDIR, OUT = _args[0], _args[1], _args[2]
CLOCKS = _args[3:] or ['clock_stellare.dat', 'clock_fine.dat']
sys.argv = ['quick', DATA, OUT]                   # quick.py reads its data folder from the command line
sys.path.insert(0, QDIR)
sys.path.insert(0, os.getcwd())
import quick as q                                 # noqa: E402
import quick_calibrato as qc                      # noqa: E402
import classy                                     # noqa: E402
from ivac_theory import ivac_classy               # noqa: E402

WNU = 0.06 / 93.14
SAMPLES = ['pantheon', 'union3', 'dovekie', 'desy5']
_me = None
CAL = qc.calibrate(q, apply=not PUBLISHED)         # sets the l_A target of quick's prior (quick_calibrato.py)


def background(wm, wb, la, lg, clock):
    """closure of the analysis for one point: returns E(u) on quick's grid (H in units of 100 km/s/Mpc) and h"""
    global _me
    if _me is None:
        _me = types.SimpleNamespace(_bgc=classy.Class(), n_closure_runs=0, closure_tol=1e-7, classy_module=classy,
                                    _h=0.677, _corr=0.689, _mine={})
        _me._bg_run = types.MethodType(ivac_classy._bg_run, _me)
    a = dict(omega_b=wb, omega_cdm=wm - wb - WNU, A_s=2.1e-9, n_s=0.965, tau_reio=0.057, N_ur=2.0328, N_ncdm=1,
             m_ncdm=0.06, ivac_alpha=math.exp(la), ivac_gamma=math.exp(lg), ivac_omega_ref=wm, ivac_clock=clock)
    h, corr = ivac_classy._closure(_me, a)
    bg = _me._bgc.get_background()                # the last background run is the converged one
    lz, e = np.log1p(bg['z'][::-1]), bg['H [1/Mpc]'][::-1] * q.CK
    return np.interp(q.U, lz, e), h, dict(_me._mine)


def chi2(p, clock, sn, parts=False):
    wm, wb, la, lg = p
    if not (0.10 < wm < 0.20 and 0.018 < wb < 0.027 and -6 < la < 1 and -4 < lg < 2):
        return 1e9
    try:
        e, h, mine = background(wm, wb, la, lg, clock)
        cb, csn, ccm, hh = q.observables(e, wm, wb, sn)
    except Exception:
        return 1e9
    return (cb, csn, ccm, h, mine) if parts else cb + csn + ccm


def h_of(la, lg, clock, wm=0.1424, wb=0.02236):
    try:
        return background(wm, wb, la, lg, clock)[1]
    except Exception:
        return float('nan')


def fit_clock(clock):
    t0 = time.time(); log = []

    def say(*a):
        log.append(a)
        with open(OUT + '.log', 'a') as f:
            f.write('%s %6.0f s  %s\n' % (clock, time.time() - t0, ' '.join(str(x) for x in a)))

    res = {}
    if RESUME and os.path.exists(OUT + '.log'):
        for line in open(OUT + '.log'):
            m = re.match(r'^(\S+)\s+\d+ s  done (\w+) (\{.*\})$', line.strip())
            if m and m.group(1) == clock:
                res[m.group(2)] = json.loads(m.group(3))
    # 1. coarse search: for each ln gamma, the ln alpha that gives h = 0.675 (the valley), then the chi2 there
    cands = []
    grid = np.arange(-3.0, -1.55, 0.1)
    for lg in (-1.0, -0.5, 0.0, 0.5, 1.0) if 'pantheon' not in res else ():
        d = np.array([h_of(x, lg, clock) for x in grid]) - 0.675
        i = [k for k in range(len(grid) - 1) if np.isfinite(d[k]) and np.isfinite(d[k + 1]) and d[k] * d[k + 1] <= 0]
        if not i:
            say('coarse', lg, 'no root'); continue
        la = brentq(lambda x: h_of(x, lg, clock) - 0.675, grid[i[0]], grid[i[0] + 1], xtol=1e-4)
        c = chi2([0.1424, 0.02236, la, lg], clock, 'pantheon')
        cands.append((c, la, lg)); say('coarse', lg, round(la, 4), round(c, 2))
    cands.sort()
    # 2. Nelder-Mead: Pantheon+ from the best coarse point, then the other samples from that optimum. Every round
    #    starts from a simplex with fixed steps: scipy's default simplex is relative to the starting values and
    #    freezes a parameter that starts at zero (ln gamma = 0 is on the coarse grid).
    step = np.array([0.002, 0.0002, 0.08, 0.15])   # omega_m, omega_b, ln alpha, ln gamma
    for sn in SAMPLES:
        if sn in res:
            continue
        x = np.array([0.1424, 0.02236, cands[0][1], cands[0][2]] if sn == 'pantheon' else res['pantheon']['p'])
        fun = chi2(x, clock, sn)
        for k, maxiter in enumerate((300, 200, 150) if sn == 'pantheon' else (200, 80)):
            simplex = np.vstack([x] + [x + (step if k % 2 == 0 else -step / 2) * (np.arange(4) == i) for i in range(4)])
            r = minimize(chi2, x, args=(clock, sn), method='Nelder-Mead',
                         options=dict(maxiter=maxiter, xatol=2e-5, fatol=2e-4, initial_simplex=simplex))
            if r.fun < fun:
                x, fun = r.x, r.fun
            say('fit', sn, 'chi2', round(float(fun), 3), 'evals', r.nfev)
        cb, csn, ccm, h, mine = chi2(x, clock, sn, parts=True)
        res[sn] = dict(p=[float(v) for v in x], chi2=float(fun), bao=cb, sn=csn, cmb=ccm, H0=100 * h,
                       Omega_m=mine['Omega_m_today'], Omega_vac=mine['Omega_ivac'], alpha=math.exp(x[2]),
                       gamma=math.exp(x[3]))
        say('done', sn, json.dumps(res[sn]))
    for sn in SAMPLES:                             # acoustic angle from CLASS itself at each optimum (cross-check)
        try:
            res[sn]['theta_s_100'] = theta_s(res[sn]['p'], clock)
        except Exception as ex:
            res[sn]['theta_s_100'] = None; say('theta_s failed', sn, str(ex)[:80])
    return clock, dict(fits=res, coarse=[list(map(float, c)) for c in cands], seconds=time.time() - t0, log=log)


def theta_s(p, clock):
    """100 theta_s computed by the modified CLASS (thermodynamics) at a point of the quick fit"""
    wm, wb, la, lg = p
    e, h, mine = background(wm, wb, la, lg, clock)
    c = classy.Class()
    c.set(omega_b=wb, omega_cdm=wm - wb - WNU, A_s=2.1e-9, n_s=0.965, tau_reio=0.057, N_ur=2.0328, N_ncdm=1,
          m_ncdm=0.06, ivac_alpha=math.exp(la), ivac_gamma=math.exp(lg), ivac_omega_ref=wm, ivac_clock=clock, h=h,
          Omega_ivac_corr=mine['Omega_ivac_corr'] - 1e-8, output='')
    c.compute(level=['thermodynamics'])
    t = float(c.get_current_derived_parameters(['100*theta_s'])['100*theta_s'])
    c.struct_cleanup(); c.empty()
    return t


def fit_fluid(args):
    name, sn = args
    mk, starts = q.MODELS[name]
    out = None
    for s in starts:
        x = np.array(s, float)
        for it in range(3):                       # Nelder-Mead restarted from its own result
            r = minimize(lambda p: q.total(mk, list(p), sn), x, method='Nelder-Mead',
                         options=dict(maxiter=4000, xatol=1e-6, fatol=1e-6))
            x = r.x
        if out is None or r.fun < out[0]:
            out = (float(r.fun), [float(v) for v in r.x])
    return name, sn, out


if __name__ == '__main__':
    import multiprocessing                         # the workers must inherit the calibrated target and the arguments:
    multiprocessing.set_start_method('fork', force=True)       # not so with 'forkserver', the default from Python 3.14
    with Pool(2) as pool:
        fluid = pool.map(fit_fluid, [(m, s) for m in ('LCDM', 'w0wa', 'cum') for s in SAMPLES])
        clocks = pool.map(fit_clock, CLOCKS, chunksize=1)
    R = dict(fluid={'%s_%s' % (m, s): o for m, s, o in fluid}, clocks=dict(clocks), cmb_prior=CAL)
    json.dump(R, open(OUT, 'w'), indent=1)
    print('compressed Planck prior: l_A target %.3f (%s); the formula gives %.3f (R %.4f) for LCDM at the Planck values,'
          ' whose chi2 with this prior is %.2f' % (CAL['l_A_target'], 'calibrated' if CAL['calibrated'] else 'published',
                                                   CAL['l_A_formula_at_planck_lcdm'], CAL['R_formula_at_planck_lcdm'],
                                                   CAL['chi2_cmb_of_planck_lcdm']))
    print('Delta chi2 vs LCDM, quick data, background from the modified CLASS')
    print('%-22s %10s %10s %10s %10s' % ('', *SAMPLES))
    L = {s: R['fluid']['LCDM_' + s][0] for s in SAMPLES}
    print('%-22s %10.2f %10.2f %10.2f %10.2f' % ('LCDM chi2', *[L[s] for s in SAMPLES]))
    print('%-22s %+10.2f %+10.2f %+10.2f %+10.2f' % ('w0wa', *[R['fluid']['w0wa_' + s][0] - L[s] for s in SAMPLES]))
    print('%-22s %+10.2f %+10.2f %+10.2f %+10.2f' % ('stellar clock, fit3.py', *[R['fluid']['cum_' + s][0] - L[s] for s in SAMPLES]))
    for c, d in R['clocks'].items():
        f = d['fits']
        print('%-22s %+10.2f %+10.2f %+10.2f %+10.2f   (%.0f s)' % (c, *[f[s]['chi2'] - L[s] for s in SAMPLES], d['seconds']))
        for s in SAMPLES:
            print('    %-9s omega_m %.5f omega_b %.5f ln alpha %+.4f ln gamma %+.4f | H0 %.2f Omega_m %.4f | BAO %.2f SN %.2f CMB %.2f | 100 theta_s (CLASS) %s'
                  % (s, *f[s]['p'], f[s]['H0'], f[s]['Omega_m'], f[s]['bao'], f[s]['sn'], f[s]['cmb'],
                     '%.5f' % f[s]['theta_s_100'] if f[s].get('theta_s_100') else 'n/a'))
    for m in ('LCDM', 'w0wa', 'cum'):
        for s in SAMPLES:
            print('    %-5s %-9s chi2 %.3f  p %s' % (m, s, R['fluid']['%s_%s' % (m, s)][0],
                                                    ' '.join('%.5f' % v for v in R['fluid']['%s_%s' % (m, s)][1])))

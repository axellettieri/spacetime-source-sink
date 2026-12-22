"""Quick comparison with the acoustic scale of the compressed Planck prior calibrated on LCDM (19 December 2026).

What was wrong. The quick comparison (code/fit3.py, quick.py, quick_clock.py) applies the published compressed
Planck prior (R, l_A, omega_b) = (1.7502, 301.471, 0.02236) with its own approximate formula for the sound horizon
at decoupling (Hu-Sugiyama redshift, radiation density 4.184e-5, the neutrino mass counted as matter). For LCDM at
the Planck 2018 values (omega_b 0.02236, omega_cdm 0.1202, h 0.6727: the chains behind the published prior) that
formula gives R = 1.7502, as published, but l_A = 302.39. The published l_A has an uncertainty of 0.090: the prior
was applied 10 sigma (0.3%) away from what Planck measures, and LCDM at the Planck values got chi2 = 132 from the
prior alone. Every model of the quick comparison was fitted with the same shifted prior.

The fix. The target of l_A is the value that the formula itself gives for LCDM at the Planck reference point; the
uncertainties and correlations are the published ones. With this target LCDM at the Planck values has chi2 = 0 from
the prior, as it must. The early Universe is the same in all the models compared (the exchange starts at z = 30),
so the same calibration applies to all of them.

Usage (same data folder, models and output as the script it runs):
  python quick_calibrato.py quick.py <data folder> <out.json>
  python quick_calibrato.py quick_clock.py <data folder> <out.json>
The script named is imported, its l_A target is replaced, and its own main block is then executed unchanged.
The calibration record is written to <out.json>.calibrazione.json."""
import os, sys, math, json, textwrap, importlib
from scipy.integrate import quad

WNU = 0.06 / 93.14
# Planck 2018 base LCDM, TT,TE,EE+lowE (the chains behind the compressed priors of Chen, Huang & Wang 2019).
# With these values the CosmoMC approximation gives 100 theta_MC = 1.04090, the published Planck mean.
REF = dict(wb=0.02236, wc=0.1202, h=0.6727)


def reference(q):
    """(R, l_A) given by the script's own formulas for LCDM at the Planck reference point, and its omega_m and Lambda"""
    wb, wm, h = REF['wb'], REF['wb'] + REF['wc'] + WNU, REF['h']
    lam = h * h - wm - q.OR
    E = lambda z: math.sqrt(wm * (1 + z)**3 + q.OR * (1 + z)**4 + lam)
    g1 = 0.0783 * wb**-0.238 / (1 + 39.5 * wb**0.763); g2 = 0.560 / (1 + 21.1 * wb**1.81)
    zst = 1048 * (1 + 0.00124 * wb**-0.738) * (1 + g1 * wm**g2)
    dm = quad(lambda z: 1 / E(z), 0, zst, limit=400)[0]
    Rb = lambda z: 31500 * wb * (2.7255 / 2.7)**-4 / (1 + z)
    rs = quad(lambda a: 1 / (a * a * E(1 / a - 1) * math.sqrt(3 * (1 + Rb(1 / a - 1)))), 0, 1 / (1 + zst), epsabs=1e-12)[0]
    return math.sqrt(wm) * dm, math.pi * dm / rs, wm, lam


def calibrate(q, apply=True):
    """sets the l_A target of the script's prior to the reference value (unless apply is False); returns the record"""
    R_ref, lA_ref, wm, lam = reference(q)
    published = float(q.cm[1])
    sn = q.SNNAMES[0]
    chi2_published = q.observables(q.e_fluid(wm, lam), wm, REF['wb'], sn)[2]
    if apply:
        q.cm[1] = lA_ref                           # read by observables() at every call, also in the forked workers
                                                   # (forked: see the note on the start method in the main block)
    chi2_now = q.observables(q.e_fluid(wm, lam), wm, REF['wb'], sn)[2]
    return dict(l_A_target=float(q.cm[1]), l_A_published=published, l_A_formula_at_planck_lcdm=lA_ref,
                R_formula_at_planck_lcdm=R_ref, chi2_cmb_of_planck_lcdm_published_target=chi2_published,
                chi2_cmb_of_planck_lcdm=chi2_now, reference=REF, calibrated=bool(apply))


if __name__ == '__main__':
    script = sys.argv[1]
    sys.argv = [script] + sys.argv[2:]             # the script reads its data folder and output from the command line
    sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
    q = importlib.import_module(os.path.basename(script)[:-3])
    info = calibrate(q)
    json.dump(info, open(q.OUT + '.calibrazione.json', 'w'), indent=1)
    print('l_A: published %.3f, formula at the Planck LCDM point %.3f (R %.4f); chi2 of that point from the prior: '
          '%.2f with the published target, %.4f with the calibrated one'
          % (info['l_A_published'], info['l_A_formula_at_planck_lcdm'], info['R_formula_at_planck_lcdm'],
             info['chi2_cmb_of_planck_lcdm_published_target'], info['chi2_cmb_of_planck_lcdm']), flush=True)
    # The script fits in a pool of processes, which must inherit the target set above: that needs the start method
    # 'fork'. With 'forkserver' (the default on Linux from Python 3.14) each worker imports the script again and
    # fits with the PUBLISHED target, silently (found in the review of 22 December 2026; the results in
    # risultati_calibrazione/ were made with fork and are right).
    import multiprocessing
    multiprocessing.set_start_method('fork', force=True)
    main = open(script).read().split("if __name__=='__main__':", 1)[1]
    exec(textwrap.dedent(main), q.__dict__)        # the script's own main block, with the calibrated target

"""Check of the installation and of the stellar clock table, background only (a few seconds).
1. Emergent clock (clock_fine.dat) at the stored best fit without lensing: the closure must give back the stored H0,
   matter and vacuum densities (regression test of the modified CLASS and of the closure).
2. Stellar clock (clock_stellare.dat) at the starting point of the new runs: the closure must converge.
The closure code is the one of the analysis (ivac_theory.ivac_classy), called on its own.
Usage (in the run folder, where ivac_theory.py and the clock files are):
  python prova_stellare.py [minimum file, default catene/ivac.minimum] [stellar start: ln alpha, ln gamma]"""
import os, sys, math, time, types, hashlib
import classy
sys.path.insert(0, os.getcwd())            # the run folder holds ivac_theory.py
from ivac_theory import ivac_classy

SHA_STELLARE = 'd18be4f356134e29f3e0b909c011c28b8cd195e2b81969eacc9abbfbf753ce15'


def read_minimum(path):
    best = {}
    for line in open(path):
        p = line.split()
        if len(p) >= 3 and p[0].isdigit():
            best[p[2]] = float(p[1])
    return best


def closure(best, clock, logalpha=None, loggamma=None):
    """runs the analysis' own closure for one point; returns H0, matter, vacuum, budget correction, runs, seconds"""
    a = dict(omega_b=best['omega_b'], omega_cdm=best['omega_cdm'], A_s=1e-10 * math.exp(best['logA']),
             n_s=best['n_s'], tau_reio=best['tau_reio'], N_ur=2.0328, N_ncdm=1, m_ncdm=0.06,
             ivac_alpha=math.exp(best['logalpha'] if logalpha is None else logalpha),
             ivac_gamma=math.exp(best['loggamma'] if loggamma is None else loggamma), ivac_clock=clock)
    a['ivac_omega_ref'] = a['omega_b'] + a['omega_cdm'] + 0.06 / 93.14
    me = types.SimpleNamespace(_bgc=classy.Class(), n_closure_runs=0, closure_tol=1e-7, classy_module=classy,
                               _h=0.677, _corr=0.689, _mine={})
    me._bg_run = types.MethodType(ivac_classy._bg_run, me)
    t = time.time()
    h, corr = ivac_classy._closure(me, a)
    return dict(H0=100 * h, Omega_m_today=me._mine['Omega_m_today'], Omega_ivac=me._mine['Omega_ivac'],
                Omega_ivac_corr=corr, runs=me.n_closure_runs, seconds=time.time() - t)


if __name__ == '__main__':
    fmin = sys.argv[1] if len(sys.argv) > 1 else 'catene/ivac.minimum'
    best = read_minimum(fmin)
    ok = True
    r = closure(best, 'clock_fine.dat')
    print('emergent clock at %s: H0 %.4f (stored %.4f), Omega_m %.5f (%.5f), Omega_vac %.5f (%.5f); %d background '
          'runs, %.1f s' % (fmin, r['H0'], best['H0'], r['Omega_m_today'], best['Omega_m_today'], r['Omega_ivac'],
                            best['Omega_ivac'], r['runs'], r['seconds']))
    if abs(r['H0'] - best['H0']) > 2e-3 or abs(r['Omega_m_today'] - best['Omega_m_today']) > 2e-5:
        print('  FAILED: the closure does not reproduce the stored best fit'); ok = False
    sha = hashlib.sha256(open('clock_stellare.dat', 'rb').read()).hexdigest()
    if sha != SHA_STELLARE:
        print('  FAILED: clock_stellare.dat is not the registered table (sha256 %s)' % sha); ok = False
    la, lg = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (None, None)
    try:
        r = closure(best, 'clock_stellare.dat', la, lg)
        print('stellar clock, same early parameters, ln alpha %s, ln gamma %s: H0 %.3f, Omega_m %.4f, Omega_vac %.4f; '
              '%d background runs, %.1f s' % ('%.3f' % la if la is not None else 'as stored',
                                              '%.3f' % lg if lg is not None else 'as stored', r['H0'],
                                              r['Omega_m_today'], r['Omega_ivac'], r['runs'], r['seconds']))
    except Exception as e:           # a failed closure here only means that the point is far from the valley
        print('stellar clock: closure failed at this point (%s: %s)' % (type(e).__name__, str(e)[:120]))
        ok = False
    sys.exit(0 if ok else 1)

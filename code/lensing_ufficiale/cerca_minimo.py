"""Best-fit search along axes taken from the posterior covariance, for likelihoods with curved degeneracies.

Why. In the runs of v1.5 with Union3, DES-Dovekie and DESY5 cobaya's BOBYQA did not move from its starting point
(note on version 1.8 of the article). It steps along the parameter axes by one CONDITIONAL standard deviation: along
the degeneracy directions (w0-wa, alpha-gamma-H0, calibrations) such a step changes chi2 very little. The likely
reason for the stall is that this change is below the numerical roughness of the likelihood (a few tenths in chi2:
two minimizations of the same model from different starting points ended 0.2 to 0.4 apart in -log posterior).

Method. The parameters are moved along axes u_k taken from a posterior covariance C of a previous chain, with
C = U U^T, so that a step t changes the chi2 of that posterior by t^2:   x = x0 + sum_k t_k u_k.
The axes are built in blocks, to use cobaya's cache. The parameters that enter the theory code (cosmology) come
first: their axes are the principal axes of their covariance, and along them every nuisance parameter follows its
regression on the cosmology. The nuisance parameters are grouped by the likelihoods that use them; the axes of a
group are the principal axes of its covariance at fixed cosmology and move only that group. A probe along a nuisance
axis therefore costs one likelihood, not a run of CLASS. (Correlations between nuisance parameters of different
likelihoods at fixed cosmology are neglected in the axes; this affects the efficiency of the search, not its result.)
One sweep has three parts.
 1. Every axis k is evaluated at t_k = +2 and -2 (about 4 in chi2 on each side, well above the roughness). If the two
    values differ by more than 0.5 (1 in chi2), or one of them is below the starting value, the axis is also
    evaluated at +1 and -1, and its step is the minimum, within -2 and +2, of the quartic through the five points
    (so that a skewed posterior is not mistaken for a slope).
 2. All steps are applied together; the new point is kept if it lowers f (otherwise half and a quarter of the step
    are tried). If the joint step gains less than half of what the axes promise one by one, the steps are also
    tried one axis at a time, largest promise first.
 3. The degeneracies of the cosmological parameters are curved valleys (alpha-gamma, w0-wa) along which chi2
    changes slowly: probes along single axes cannot follow them. On the cosmological axes (at most 10; the nuisance
    parameters follow by regression) Py-BOBYQA is therefore run in sigma units, radius from 1 to 0.05. It is run
    after the first sweep, and again as long as it or the sweep before it gains 0.25 or more.
The best point evaluated anywhere is kept. The search has converged when a sweep gains less than 0.25 (0.5 in chi2)
and the BOBYQA step after it, if one was due, also gains less than 0.25. With --cobaya-bobyqa, cobaya's own BOBYQA
is then started from the result (the standard minimizer, as a cross-check), followed by a new check.
What cannot be resolved: differences in chi2 of the order of the numerical roughness (a few tenths).

Output:  <prefix>.best.txt      one row in the layout of cobaya's .minimum.txt (-log posterior, parameters, chi2),
                                with all the digits: CLASS's output jumps between numerical states when the last
                                digits of a parameter change (prova_rumore.py), and with 10 digits the stored
                                -log posterior was not reproduced when the file was read back (up to 0.38 higher)
         <prefix>.ricerca.json  the record of the search: every probe of every sweep, the steps, the timings

Usage (in the run folder):
  python cerca_minimo.py RUN.yaml [--covmat A.covmat,B.covmat] [--start FILE] [--prefix catene/RUN]
                                  [--sweeps 4] [--cobaya-bobyqa] [--prova]
  --covmat  covariance files (cobaya format); a parameter is taken from the first file that has it, the others get
            their 'proposal' width. Default: the covmat of the yaml's minimize block.
  --start   .minimum.txt or .best.txt to start from (default: the 'ref' values of the yaml)
  --prova   only evaluates the starting point: chi2 of each likelihood and time per evaluation of each group of axes"""
import os, sys, json, time, argparse
import numpy as np
import yaml

sys.path.insert(0, os.getcwd())                    # the run folder holds ivac_theory.py and shear_like.py
BIG = 1e20
S_PROBE, THR, TOL = 2.0, 0.5, 0.25                # probe distance (sigma), difference that flags an axis, tolerance
MIN_PRED, GREEDY_MAX = 0.02, 12                   # smallest promise worth a step; axes tried one by one at most
K_MAX, RADII = 10, ((1.0, 0.05),)                 # BOBYQA step: axes at most; initial and final radius (sigma) of each call


def read_table(path):
    """cobaya's .minimum.txt or our .best.txt: a header with the column names and one row"""
    head = open(path).readline().lstrip('#').split()
    return dict(zip(head, np.loadtxt(path, ndmin=2)[0]))


def start_values(pinfo, names, start_file=None):
    tab = read_table(start_file) if start_file else {}
    x = []
    for p in names:
        if p in tab:
            x.append(float(tab[p]))
            continue
        ref = pinfo[p].get('ref')
        if isinstance(ref, dict):
            ref = ref.get('loc')
        if ref is None:
            raise SystemExit('no starting value for %s' % p)
        x.append(float(ref))
    return np.array(x)


def load_cov(files, names, pinfo, bounds):
    """covariance of the sampled parameters: blocks from the files (first file that has a parameter), the rest diagonal"""
    n = len(names)
    C, src = np.zeros((n, n)), {}
    for path in files:
        head = open(path).readline().lstrip('#').split()
        M = np.loadtxt(path)
        new = [p for p in names if p in head and p not in src]
        ih, ii = [head.index(p) for p in new], [names.index(p) for p in new]
        C[np.ix_(ii, ii)] = M[np.ix_(ih, ih)]
        src.update({p: os.path.basename(path) for p in new})
    for i, p in enumerate(names):
        if p in src:
            continue
        pr = pinfo[p].get('prior') or {}
        sig = pinfo[p].get('proposal') or pr.get('scale') or (bounds[i, 1] - bounds[i, 0]) / 20.
        C[i, i], src[p] = float(sig)**2, 'proposal'
    return C, src


def principal_axes(C):
    """columns u_k with C = U U^T: a step t along them changes the chi2 of the covariance's own Gaussian by |t|^2"""
    s = np.sqrt(np.diag(C))
    lam, V = np.linalg.eigh(C / np.outer(s, s))
    order = np.argsort(lam)[::-1]
    lam = np.clip(lam[order], 1e-12, None)
    return s[:, None] * V[:, order] * np.sqrt(lam)[None, :]


def block_axes(C, groups):
    """columns u_k, block triangular: the axes of the first group (slow parameters) are the principal axes of its
    covariance, with the other parameters following their regression on it; the axes of each later group are the
    principal axes of its covariance conditional on the first group, and move only that group"""
    groups = [list(g) for g in groups if len(g)]
    n = C.shape[0]
    if len(groups) <= 1:
        return principal_axes(C)
    s, rest = groups[0], [i for g in groups[1:] for i in g]
    U = np.zeros((n, n))
    Us = principal_axes(C[np.ix_(s, s)])
    U[np.ix_(s, range(len(s)))] = Us
    B = np.linalg.solve(C[np.ix_(s, s)], C[np.ix_(s, rest)]).T          # regression of the others on the first group
    U[np.ix_(rest, range(len(s)))] = B @ Us
    col = len(s)
    for g in groups[1:]:
        Cg = C[np.ix_(g, g)] - C[np.ix_(g, s)] @ np.linalg.solve(C[np.ix_(s, s)], C[np.ix_(s, g)])
        U[np.ix_(g, range(col, col + len(g)))] = principal_axes(Cg)
        col += len(g)
    return U


class CobayaTarget:
    """-log posterior of a cobaya input, with the parameters kept inside the prior bounds"""

    def __init__(self, info):
        from cobaya.model import get_model
        info = {k: v for k, v in info.items() if k not in ('sampler', 'output', 'resume', 'force', 'debug')}
        self.model = get_model(info)
        self.names = list(self.model.parameterization.sampled_params())
        self.bounds = np.array(self.model.prior.bounds(confidence_for_unbounded=0.9999995))
        eps = 1e-9 * (self.bounds[:, 1] - self.bounds[:, 0])
        self.lo, self.hi = self.bounds[:, 0] + eps, self.bounds[:, 1] - eps
        self.n_eval = 0
        self.groups, self.group_names = self._groups()

    def _groups(self):
        """indices of the sampled parameters, grouped: first those that enter a theory code (slow), then one group
        for each set of likelihoods (parameters used only by likelihoods are fast: cobaya keeps the theory result)"""
        try:
            from cobaya.likelihood import Likelihood
            dep = self.model.sampled_dependence
            slow, fast = [], {}
            for i, p in enumerate(self.names):
                if any(not isinstance(c, Likelihood) for c in dep[p]):
                    slow.append(i)
                else:
                    fast.setdefault(tuple(sorted(c.get_name() for c in dep[p])), []).append(i)
            if not slow:
                raise ValueError('no theory parameter')
            return [slow] + list(fast.values()), ['theory'] + ['+'.join(n.split('.')[-1] for n in k) for k in fast]
        except Exception:
            return [list(range(len(self.names)))], ['all']

    def clip(self, x):
        return np.clip(x, self.lo, self.hi)

    def f(self, x):
        self.n_eval += 1
        lp = self.model.logposterior(dict(zip(self.names, self.clip(x))), make_finite=True)
        v = -float(lp.logpost)
        return v if np.isfinite(v) and v < BIG else BIG

    def detail(self, x):
        lp = self.model.logposterior(dict(zip(self.names, self.clip(x))), return_derived=True)
        likes = list(self.model.likelihood)
        return dict(minuslogpost=-float(lp.logpost), logpriors=[float(v) for v in lp.logpriors],
                    chi2={k: -2 * float(v) for k, v in zip(likes, lp.loglikes)},
                    derived=dict(zip(self.model.parameterization.derived_params(), map(float, lp.derived))))

    def bobyqa(self, x, covmat):
        """cobaya's own minimizer started from x; returns its best point"""
        from cobaya.sampler import get_sampler
        self.model.prior.set_reference(dict(zip(self.names, map(float, self.clip(x)))))
        opts = {'method': 'bobyqa', 'best_of': 1, 'max_evals': '1e4d', 'confidence_for_unbounded': 0.9999995}
        if covmat:
            opts['covmat'] = covmat
        smp = get_sampler({'minimize': opts}, self.model)
        smp.run()
        m = smp.products()['minimum']
        return np.array([float(m[p]) for p in self.names])


def axis_step(f0, fp2, fm2, fp1, fm1):
    """minimum, between -S_PROBE and +S_PROBE, of the quartic through f at t = -2h, -h, 0, h, 2h (h = S_PROBE/2);
    returns the step t and the gain it promises"""
    A1, A2 = (fp1 - fm1) / 2, (fp2 - fm2) / 2
    S1, S2 = (fp1 + fm1) / 2 - f0, (fp2 + fm2) / 2 - f0
    d = (A2 - 2 * A1) / 6; g = A1 - d              # f - f0 = g u + q u^2 + d u^3 + e u^4, with u = t/h
    e = (S2 - 4 * S1) / 12; q = S1 - e
    u = np.linspace(-2, 2, 801)
    m = g * u + q * u**2 + d * u**3 + e * u**4
    i = int(np.argmin(m))
    return float(u[i] * S_PROBE / 2), float(-m[i])


def sweep(T, x0, f0, U, say=print):
    """one step in the principal axes from x0; returns the best point found and a record"""
    n = U.shape[1]
    t, gain, rows = np.zeros(n), np.zeros(n), []
    probe = [f0, x0]

    def ev(x):
        x = T.clip(x); fx = T.f(x)
        if fx < probe[0]:
            probe[0], probe[1] = fx, x
        return fx

    for k in range(n):
        fp, fm = ev(x0 + S_PROBE * U[:, k]), ev(x0 - S_PROBE * U[:, k])
        fp1 = fm1 = None
        if fp < BIG and fm < BIG:
            if abs(fp - fm) > THR or min(fp, fm) < f0:
                fp1, fm1 = ev(x0 + S_PROBE / 2 * U[:, k]), ev(x0 - S_PROBE / 2 * U[:, k])
                if fp1 < BIG and fm1 < BIG:
                    tk, pk = axis_step(f0, fp, fm, fp1, fm1)
                    if pk > MIN_PRED:
                        t[k], gain[k] = tk, pk
        elif fp < f0 - THR:                         # the other side is outside the prior or failed
            t[k], gain[k] = S_PROBE / 2, f0 - fp
        elif fm < f0 - THR:
            t[k], gain[k] = -S_PROBE / 2, f0 - fm
        rows.append([None if v is None or v >= BIG else round(float(v - f0), 3) for v in (fp, fm, fp1, fm1)]
                    + [round(float(t[k]), 3)])
        if (k + 1) % 15 == 0 and k + 1 < n:
            say('    probed %d of %d axes, %d with a step so far' % (k + 1, n, np.count_nonzero(t)))
    pred = float(gain.sum())
    cand = [(probe[0], probe[1])]
    if np.any(t):
        for frac in (1.0, 0.5, 0.25):               # all the steps together
            x1 = T.clip(x0 + U @ (frac * t))
            f1 = T.f(x1)
            cand.append((f1, x1))
            if f1 < f0 - 0.5 * frac * pred:         # at least half of the gain promised for this step
                break
        if f0 - min(c[0] for c in cand) < 0.5 * pred:
            xc, fc = x0, f0                         # one axis at a time, the largest promise first
            for k in np.argsort(-gain)[:GREEDY_MAX]:
                if gain[k] <= 0:
                    break
                x1 = T.clip(xc + t[k] * U[:, k])
                f1 = T.f(x1)
                if f1 < fc:
                    xc, fc = x1, f1
            cand.append((fc, xc))
    fb, xb = min(cand, key=lambda c: c[0])
    if not fb < f0:
        fb, xb = f0, x0
    rec = dict(f_before=float(f0), f_after=float(fb), gain=float(f0 - fb), predicted=pred,
               moved=int(np.count_nonzero(t)), t_max=float(np.max(np.abs(t))), best_probe_gain=float(f0 - probe[0]),
               probes=rows)
    say('  sweep: -log post %.3f -> %.3f (gain %.3f, promised %.3f), %d axes moved, largest step %.2f sigma'
        % (f0, fb, f0 - fb, pred, rec['moved'], rec['t_max']))
    return xb, fb, rec, gain


def subspace_step(T, x0, f0, U, axes, say=print):
    """Py-BOBYQA on the given axes, in sigma units, the other axes fixed; returns the best point evaluated"""
    import pybobyqa
    K = len(axes)
    UA = U[:, axes]
    best, n0 = [f0, x0], T.n_eval

    def g(tau):
        x = T.clip(x0 + UA @ np.asarray(tau))
        v = T.f(x)
        if v < best[0]:
            best[0], best[1] = v, x
        if (T.n_eval - n0) % 25 == 0:
            say('    BOBYQA: %d evaluations, best so far %.3f' % (T.n_eval - n0, best[0]))
        return float(min(v, f0 + 1e3))              # a failed point must not wreck the quadratic model

    try:
        import logging, warnings
        logging.getLogger('pybobyqa').setLevel(logging.ERROR)
        tau = np.zeros(K)
        for rhobeg, rhoend in RADII:                # each call starts from the best point of the one before
            with warnings.catch_warnings():
                warnings.simplefilter('ignore')
                sol = pybobyqa.solve(g, tau, rhobeg=rhobeg, rhoend=rhoend, maxfun=12 * K + 40,
                                     bounds=(-8 * np.ones(K), 8 * np.ones(K)), do_logging=False)
            tau = np.asarray(sol.x)
    except Exception as e:                          # the points already evaluated are kept
        say('  BOBYQA step stopped: %s: %s' % (type(e).__name__, str(e)[:120]))
    say('  BOBYQA on %d axes: -log post %.3f -> %.3f (gain %.3f), %d evaluations'
        % (K, f0, best[0], f0 - best[0], T.n_eval - n0))
    return best[1], best[0], dict(axes=[int(k) for k in axes], gain=float(f0 - best[0]), evaluations=T.n_eval - n0)


def search(T, x, f, U, max_sweeps, say=print, after=None, n_slow=None):
    """sweeps, each followed by BOBYQA on the cosmological axes when due, until nothing gains TOL or more;
    n_slow: the first n_slow axes are the cosmological ones (None: the axes that promised most are used instead)"""
    recs, hist, last_b = [], np.zeros(U.shape[1]), None
    for i in range(max_sweeps):
        f_in = f
        x, f, rec, gain = sweep(T, x, f, U, say)
        hist += gain
        rec['sweep_gain'] = float(f_in - f)
        due = i == 0 or rec['sweep_gain'] >= TOL or (last_b is not None and last_b >= TOL)
        if n_slow:
            axes = list(range(n_slow)) if n_slow <= K_MAX else [int(k) for k in np.argsort(-hist[:n_slow])[:K_MAX]]
        else:
            axes = [int(k) for k in np.argsort(-hist)[:K_MAX]]
        last_b = None
        if due and len(axes) >= 2:
            f_b = f
            x, f, rec['subspace'] = subspace_step(T, x, f, U, axes, say)
            last_b = f_b - f
        rec.update(f_after=float(f), gain=float(f_in - f),
                   converged=bool(rec['sweep_gain'] < TOL and (last_b is None or last_b < TOL)))
        recs.append(rec)
        if after:
            after(x, f, recs)                       # the best point so far is saved after every sweep
        if rec['converged']:
            break
    return x, f, recs


def write_best(T, x, prefix):
    d = T.detail(x)
    cols = ['weight', 'minuslogpost'] + T.names + list(d['derived']) + ['minuslogprior', 'minuslogprior__0', 'chi2'] \
        + ['chi2__' + k for k in d['chi2']]
    vals = [1.0, d['minuslogpost']] + [float(v) for v in T.clip(x)] + list(d['derived'].values()) \
        + [-sum(d['logpriors']), -d['logpriors'][0], sum(d['chi2'].values())] + list(d['chi2'].values())
    with open(prefix + '.best.txt', 'w') as fo:
        fo.write('#' + ' '.join('%s' % c for c in cols) + '\n' + ' '.join('%.17g' % v for v in vals) + '\n')
    return d


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('yaml')
    ap.add_argument('--covmat')
    ap.add_argument('--start')
    ap.add_argument('--prefix')
    ap.add_argument('--sweeps', type=int, default=4)
    ap.add_argument('--cobaya-bobyqa', action='store_true')
    ap.add_argument('--prova', action='store_true')
    a = ap.parse_args()
    import pybobyqa                                 # noqa: F401  (needed by the search: fail here if it is missing)
    info = yaml.safe_load(open(a.yaml))
    run = os.path.basename(a.yaml)[:-5]
    prefix = a.prefix or 'catene/' + run
    cov_yaml = ((info.get('sampler') or {}).get('minimize') or {}).get('covmat')
    cov_files = a.covmat.split(',') if a.covmat else ([cov_yaml] if cov_yaml else [])
    t0 = time.time()
    T = CobayaTarget(info)
    x = T.clip(start_values(info['params'], T.names, a.start))
    t1 = time.time()
    f = T.f(x)
    dt = time.time() - t1
    d = T.detail(x)
    print('%s: %d sampled parameters; model ready in %.0f s; one evaluation %.1f s' % (run, len(T.names), t1 - t0, dt))
    print('start: -log posterior %.3f, chi2 %.3f  [%s]' % (f, sum(d['chi2'].values()), ', '.join(
        '%s %.2f' % (k.split('.')[-1], v) for k, v in d['chi2'].items())), flush=True)
    if a.start:
        tab = read_table(a.start)
        if 'minuslogpost' in tab and all(abs(tab[p] - v) < 1e-12 + 1e-9 * abs(v) for p, v in zip(T.names, x) if p in tab):
            print('  stored in %s: -log posterior %.3f (difference %+.3f)' % (a.start, tab['minuslogpost'], f - tab['minuslogpost']))
    if f >= BIG:
        print('FAILED: the starting point has no finite posterior')
        sys.exit(1)
    C, src = load_cov(cov_files, T.names, info['params'], T.bounds)
    U = block_axes(C, T.groups)
    first, times = 0, []
    for g, name in zip(T.groups, T.group_names):    # time of a small step along one axis of each group
        t1 = time.time(); T.f(x + 0.01 * U[:, first]); times.append(time.time() - t1)
        first += len(g)
    print('axes: ' + '; '.join('%d %s, %.1f s per evaluation' % (len(g), nm, tm)
                               for g, nm, tm in zip(T.groups, T.group_names, times)), flush=True)
    if a.prova:
        sys.exit(0)
    rep = dict(run=run, yaml=a.yaml, covmat=cov_files, covmat_source=src, names=T.names, seconds_per_evaluation=dt,
               start=dict(x=[float(v) for v in x], minuslogpost=float(f), chi2=d['chi2']), probe=S_PROBE,
               threshold=THR, tolerance=TOL,
               probes_columns='f(+2) - f0, f(-2) - f0, f(+1) - f0, f(-1) - f0, step taken (sigma)',
               subspace=dict(axes_max=K_MAX, radii=RADII),
               groups=[dict(name=nm, parameters=[T.names[i] for i in g], seconds_per_evaluation=tm)
                       for g, nm, tm in zip(T.groups, T.group_names, times)])

    def save(extra=None):
        rep.update(extra or {})
        rep.update(evaluations=T.n_eval, seconds=time.time() - t0)
        json.dump(rep, open(prefix + '.ricerca.json', 'w'), indent=1)

    print('search along the principal axes (up to %d sweeps of at least %d evaluations)' % (a.sweeps, 2 * len(x)), flush=True)

    def keep(x, f, recs, key='sweeps'):
        write_best(T, x, prefix)
        save({key: recs, 'best': dict(x=[float(v) for v in x], minuslogpost=float(f))})

    n_slow = len(T.groups[0]) if len(T.groups) > 1 else None
    x, f, rep['sweeps'] = search(T, x, f, U, a.sweeps, lambda s: print(s, flush=True), keep, n_slow)
    if a.cobaya_bobyqa:
        try:
            t1 = time.time()
            xb = T.bobyqa(x, cov_files[0] if cov_files else None)
            fb = T.f(xb)
            print('cobaya BOBYQA from that point: -log posterior %.3f (%+.3f), %.0f s' % (fb, fb - f, time.time() - t1), flush=True)
            rep['bobyqa'] = dict(minuslogpost=float(fb), change=float(fb - f), seconds=time.time() - t1)
            if fb < f:
                x, f = xb, fb
        except Exception as e:                      # the search above does not depend on this step
            print('cobaya BOBYQA step skipped: %s: %s' % (type(e).__name__, str(e)[:200]), flush=True)
            rep['bobyqa'] = dict(error='%s: %s' % (type(e).__name__, str(e)[:200]))
        if rep['bobyqa'].get('change', 0) < -0.05:  # the point moved: check again
            print('check after BOBYQA', flush=True)
            x, f, rep['check'] = search(T, x, f, U, 2, lambda s: print(s, flush=True),
                                        lambda x, f, recs: keep(x, f, recs, 'check'), n_slow)
    d = write_best(T, x, prefix)
    last = (rep.get('check') or rep['sweeps'])[-1]
    save(dict(best=dict(x=[float(v) for v in x], minuslogpost=float(f), chi2=d['chi2'], derived=d['derived']),
              converged=bool(last['converged']), residual_gain=last['gain']))
    print('%s: -log posterior %.3f, chi2 %.3f, %d evaluations, %.0f min; last sweep and BOBYQA step gained %.3f (%s)'
          % (run, f, sum(d['chi2'].values()), T.n_eval, (time.time() - t0) / 60, last['gain'],
             'converged' if last['converged'] else 'NOT converged: run again from %s.best.txt' % prefix))


if __name__ == '__main__':
    main()

"""Numerical states of the likelihood at the best fits (found in the review of 22 December 2026).

What was found. CLASS at default precision does not return a smooth function of its inputs: a change of one part in
1e9, or even 1e15, of omega_cdm or omega_b can switch the CMB spectra between two numerical states that differ by
about 1.5e-4 (rms) in TT (checked with the modified CLASS, on another machine, without the Planck data; see
../revisione_v19/rumore_class.py). In the run of 21 December the same thing shows in the likelihood: the best points
of lcdm_pp and ivacst_pp, read back from their .best.txt (10 digits) at the start of stage sn, gave a high-l Planck
chi2 0.76 and 0.74 higher than the values stored a few minutes earlier; those of w0wa_pp and ivac_pp gave the same
value. This is the 'numerical roughness of a few tenths' met since v1.5, and the reason why three of the six minima
stored by cobaya (8 digits) are not reproduced. A minimizer ends in the lower state, so every stored minimum is
'lucky' by a similar amount; what matters for the comparison of the models is how equal that amount is among them.

What this script does. For each run it evaluates the posterior (a) at the best point with all its digits, from the
record of the search; (b) at the point as written in .best.txt; (c) at N points with every cosmological parameter
changed by one part in 1e9 (random signs). It prints -log posterior and the high-l Planck chi2 of each: if the
explanation holds, (a) reproduces the stored value exactly and the others fall in groups a few tenths apart. The
last table compares the models with LCDM using, for every model, the stored minimum, the lowest and the mean of the
points (c): the mean does not depend on which state the search happened to end in.

Usage (in the run folder; about 4 minutes per run with 8 threads):
  python prova_rumore.py [run ...] [--n 8]         default runs: lcdm_pp w0wa_pp ivac_pp ivacst_pp
Output: catene/<run>.rumore.json and the tables on screen (also in log/rumore.txt)."""
import os, sys, json, math, argparse
import numpy as np
import yaml

sys.path.insert(0, os.getcwd())
EPS = 1e-9


def one(run, n, out):
    import cerca_minimo as cm
    import lancia_stellare as L
    s = L.spec(run)
    for k in L.NBODY:                              # the environment of the search: with or without the N-body correction
        os.environ.pop(k, None)
    os.environ.update(s['env'])
    info = yaml.safe_load(open(run + '.yaml'))
    T = cm.CobayaTarget(info)
    rec = json.load(open('catene/%s.ricerca.json' % run))
    tab = cm.read_table('catene/%s.best.txt' % run)
    assert rec['names'] == T.names
    high = [k for k in T.model.likelihood if 'TTTEEE' in k]
    pts = [('record of the search (all digits)', np.array(rec['best']['x'], dtype=float)),
           ('.best.txt as written', np.array([float(tab[p]) for p in T.names]))]
    rng = np.random.default_rng(1)
    slow = T.groups[0]
    for i in range(n):
        x = pts[0][1].copy()
        x[slow] *= 1 + EPS * rng.choice([-1., 1.], size=len(slow))
        pts.append(('cosmology changed by 1e-9 (%d)' % (i + 1), x))
    rows = []
    out('%s: stored -log posterior %.3f' % (run, rec['best']['minuslogpost']))
    for name, x in pts:
        d = T.detail(x)
        hi = sum(d['chi2'][k] for k in high)
        rows.append(dict(point=name, minuslogpost=d['minuslogpost'], chi2_high_l=hi, chi2=sum(d['chi2'].values())))
        out('   %-36s -log posterior %.3f (%+.3f)   high-l Planck chi2 %.3f' % (
            name, d['minuslogpost'], d['minuslogpost'] - rec['best']['minuslogpost'], hi))
    v = np.array([r['minuslogpost'] for r in rows[2:]])
    res = dict(run=run, stored=rec['best']['minuslogpost'], exact=rows[0]['minuslogpost'], rounded=rows[1]['minuslogpost'],
               perturbed_min=float(v.min()), perturbed_mean=float(v.mean()), perturbed_max=float(v.max()), points=rows)
    json.dump(res, open('catene/%s.rumore.json' % run, 'w'), indent=1)
    out('   spread of the changed points: %.3f in -log posterior (lowest %.3f, mean %.3f)\n' % (v.max() - v.min(), v.min(), v.mean()))
    return res


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('runs', nargs='*', default=['lcdm_pp', 'w0wa_pp', 'ivac_pp', 'ivacst_pp'])
    ap.add_argument('--n', type=int, default=8)
    A = ap.parse_args()
    os.makedirs('log', exist_ok=True)
    logf = open('log/rumore.txt', 'a')

    def out(line):
        print(line, flush=True); logf.write(line + '\n'); logf.flush()

    if len(A.runs) > 1:                            # one process per run: each loads its own model
        import subprocess
        res = {}
        for run in A.runs:
            subprocess.run([sys.executable, __file__, run, '--n', str(A.n)])
            f = 'catene/%s.rumore.json' % run
            if os.path.exists(f):
                res[run] = json.load(open(f))
        ref = next((res[r] for r in res if r.startswith('lcdm_')), None)
        if ref:
            U = {'lcdm': 2 * math.log(30), 'w0wa': 2 * math.log(300)}
            out('Delta against %s (2 x -log posterior minus the constants of the uniform priors), with the minimum as '
                'stored, with the lowest and with the mean of the changed points:' % ref['run'])
            for run, r in res.items():
                m = run.split('_')[0]
                if m == 'lcdm' or run.split('_', 1)[1] != ref['run'].split('_', 1)[1]:
                    continue
                c = U.get(m, 2 * math.log(42)) - U['lcdm']
                out('   %-12s stored %+.2f   lowest %+.2f   mean %+.2f' % (run, *[2 * (r[k] - ref[k]) - c for k in (
                    'stored', 'perturbed_min', 'perturbed_mean')]))
    else:
        one(A.runs[0], A.n, out)

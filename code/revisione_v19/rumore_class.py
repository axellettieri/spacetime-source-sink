"""Review of v1.9, check 3: the numerical states of CLASS and the minima that are not reproduced.

Part 1 (needs only the result files). In the run of 21 December 2026 on nexus:
  a) the minima stored by cobaya (8 digits), evaluated at the start of the searches of stages nl and pp;
  b) the best points of stage pp (10 digits in .best.txt), evaluated again at the start of stage sn.
For each, the chi2 of every likelihood other than the supernovae is compared with the stored one.
Part 2 (needs the modified CLASS; no Planck data). At the stored LCDM and w0wa minima without weak lensing, with the
settings of those runs: lensed TT, EE and lensing potential computed twice at the same point (same object after
another point; new object; 1 and 2 threads) and at points with one or all parameters changed by tiny amounts.

Usage: python rumore_class.py [--no-class]        (about 10 minutes on 2 cores; output also in rumore_class.txt)"""
import os, sys, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, '..', 'lensing_ufficiale') + '/'
LMAX = 2600


def tab(p):
    h = open(p).readline().lstrip('#').split()
    return dict(zip(h, np.loadtxt(p, ndmin=2)[0]))


def part1(out):
    J = lambda r: json.load(open(R + 'risultati_stellare/catene/%s.ricerca.json' % r))
    out('1a. Minima stored by cobaya (8 digits), evaluated on nexus at the start of the searches: change of -log posterior')
    out('    and of the chi2 terms that changed by more than 0.004')
    for run, stored in (('lcdm_nl', 'lcdm'), ('w0wa_nl', 'w0wa'), ('ivac_nl', 'ivac'), ('lcdm_pp', 'lcdm_giro3'),
                        ('w0wa_pp', 'w0wa_giro3'), ('ivac_pp', 'ivac_nbk2')):
        j, t = J(run), tab(R + 'minimi/%s.minimum.txt' % stored)
        x = dict(zip(j['names'], j['start']['x']))
        assert max(abs(x[k] - t[k]) for k in x) == 0.               # the search started exactly at the stored point
        d = {k.split('.')[-1]: j['start']['chi2'][k] - t['chi2__' + k] for k in j['start']['chi2']}
        out('    %-22s %+.3f   %s' % (stored + '.minimum.txt', j['start']['minuslogpost'] - t['minuslogpost'],
                                      ', '.join('%s %+.3f' % kv for kv in d.items() if abs(kv[1]) > 0.004) or 'no term changed'))
    out('1b. Best points of stage pp read back from .best.txt (10 digits) at the start of stage sn, 40 to 70 minutes later,')
    out('    same machine and code: change of the chi2 terms other than the supernovae')
    for m in ('lcdm', 'w0wa', 'ivac', 'ivacst'):
        b = J(m + '_pp')['best']['chi2']
        st = J(m + '_union3')['start']['chi2']
        d = {k.split('.')[-1]: st[k] - b[k] for k in b if k in st}
        out('    %-22s %s' % (m + '_pp.best.txt', ', '.join('%s %+.3f' % kv for kv in d.items() if abs(kv[1]) > 0.004) or 'no term changed'))


CODE = r'''
import sys, math, json, numpy as np, classy
def tab(p):
    h = open(p).readline().lstrip('#').split(); return dict(zip(h, np.loadtxt(p, ndmin=2)[0]))
R, LMAX, case = sys.argv[1], int(sys.argv[2]), sys.argv[3]
t = tab(R + 'minimi/%s.minimum.txt' % case)
names = ['logA', 'n_s', 'omega_b', 'omega_cdm', 'tau_reio', 'H0'] + (['w0_fld', 'wa_fld'] if case == 'w0wa' else [])
def args(x):
    a = dict(N_ur=2.0328, N_ncdm=1, m_ncdm=0.06, non_linear='hmcode', lensing='yes', output='tCl,pCl,lCl,mPk', l_max_scalars=LMAX,
             A_s=1e-10 * math.exp(x[0]), n_s=x[1], omega_b=x[2], omega_cdm=x[3], tau_reio=x[4], H0=x[5])
    if case == 'w0wa':
        a.update(Omega_Lambda=0, use_ppf='yes', w0_fld=x[6], wa_fld=x[7])
    return a
def run(x, c=None):
    c = c or classy.Class(); c.set(**args(x)); c.compute(); cl = c.lensed_cl(LMAX)
    return np.array([cl[k][30:2501] for k in ('tt', 'ee', 'pp')]), c
x0 = np.array([t[k] for k in names]); res = {}
a, c = run(x0)
if len(sys.argv) > 5:                          # only the reference point (run with another number of threads)
    np.save(sys.argv[4], a); sys.exit(0)
b, _ = run(x0 * np.where(np.arange(len(x0)) == 3, 1.01, 1.0), c)
a2, _ = run(x0, c); a3, _ = run(x0)
rms = lambda u, v: [float(np.sqrt(np.mean((u[i] / v[i] - 1) ** 2))) for i in range(3)]
res['same point, same object after another point'] = rms(a2, a)
res['same point, new object'] = rms(a3, a)
rng = np.random.default_rng(1)
for eps in (1e-15, 1e-12, 1e-10, 5e-9, 1e-7, 1e-5):
    for rep in (1, 2, 3):
        res['all parameters changed by %.0e (%d)' % (eps, rep)] = rms(run(x0 * (1 + eps * rng.choice([-1., 1.], len(x0))))[0], a)
for j, nm in enumerate(names):
    for sgn in (1, -1):
        x = x0.copy(); x[j] *= 1 + sgn * 5e-9
        res['%s changed by %+.0e' % (nm, sgn * 5e-9)] = rms(run(x)[0], a)
np.save(sys.argv[4], a)
print(json.dumps(res))
'''


def part2(out):
    for case in ('lcdm', 'w0wa'):
        files = []
        for threads in ('2', '1'):
            f = '/tmp/rumore_%s_%s.npy' % (case, threads); files.append(f)
            p = subprocess.run([sys.executable, '-c', CODE, R, str(LMAX), case, f] + (['base'] if threads == '1' else []),
                               capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS=threads))
            if p.returncode:
                raise SystemExit(p.stderr[-2000:])
            if threads == '2':
                res = json.loads(p.stdout.strip().split('\n')[-1])
        same = float(np.max(np.abs(np.load(files[0]) / np.load(files[1]) - 1)))
        out('2. %s minimum without weak lensing (minimi/%s.minimum.txt): rms relative change of the lensed TT, EE and of the' % (case, case))
        out('   lensing potential, multipoles 30 to 2500, with respect to the same point computed once')
        out('   %-46s %.1e (largest)' % ('1 thread against 2 threads', same))
        for k, v in res.items():
            out('   %-46s TT %.1e   EE %.1e   lensing %.1e' % (k, *v))


if __name__ == '__main__':
    logf = open(os.path.join(HERE, 'rumore_class.txt'), 'w')

    def out(line):
        print(line, flush=True); logf.write(line + '\n'); logf.flush()

    part1(out)
    if '--no-class' not in sys.argv:
        part2(out)

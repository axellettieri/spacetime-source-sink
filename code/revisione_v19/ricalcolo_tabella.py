"""Review of v1.9, check 1: the comparison table of the run of 21 December 2026, recomputed independently.

lancia_stellare.py computes Delta = [2 x (-log posterior) - constants of the uniform priors] of a model minus the
same for LCDM, with the constants written by hand (2 ln 30, 2 ln 300, 2 ln 42). Here the same quantity is computed
without those constants: chi2 of the likelihoods (stored in <run>.best.txt) plus the sum of the squared pulls of
the Gaussian priors, computed from the priors in <run>.yaml and the best-fit values. Also checked for every run:
-log posterior = chi2 / 2 - log prior; the prior rebuilt from the yaml (widths of the uniform priors, Gaussian
priors with their normalisation) equals the stored one; the record of the search holds the same best value.

Usage: python ricalcolo_tabella.py [folder of the results, default ../lensing_ufficiale/risultati_stellare]"""
import os, sys, glob, json, math
import numpy as np
import yaml
from scipy.stats import chi2, norm

HERE = os.path.dirname(os.path.abspath(__file__))
R = (sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lensing_ufficiale', 'risultati_stellare')).rstrip('/') + '/'
K = dict(w0wa=2, ivac=2, ivacst=1, ivacsth=1)      # extra parameters with respect to LCDM (protocol, section 3)


def tab(run):
    p = R + 'catene/%s.best.txt' % run
    head = open(p).readline().lstrip('#').split()
    return dict(zip(head, np.loadtxt(p, ndmin=2)[0]))


def priors(run, t):
    """sum of ln(width) of the uniform priors; sum of squared pulls and log normalisation of the Gaussian ones"""
    info = yaml.safe_load(open(R + run + '.yaml'))
    lw = z2 = ln = 0.
    for k, v in info['params'].items():
        if isinstance(v, dict) and 'prior' in v:
            pr = v['prior']
            if pr.get('dist', 'uniform') == 'uniform':
                lw += math.log(pr['max'] - pr['min'])
            else:
                assert pr['dist'] == 'norm'
                z2 += ((t[k] - pr['loc']) / pr['scale']) ** 2
                ln += math.log(pr['scale'] * math.sqrt(2 * math.pi))
    return lw, z2, ln


sig = lambda d, k: norm.isf(chi2.sf(-d, k) / 2) if d < 0 else 0.
runs = sorted(os.path.basename(f)[:-9] for f in glob.glob(R + 'catene/*.best.txt'))
S, bad = {}, 0
for r in runs:
    t = tab(r)
    lw, z2, ln = priors(r, t)
    j = json.load(open(R + 'catene/%s.ricerca.json' % r))
    parts = sum(v for k, v in t.items() if k.startswith('chi2__') and '.' in k)
    err = [abs(t['minuslogpost'] - t['chi2'] / 2 - t['minuslogprior']), abs(t['chi2'] - parts),
           abs(t['minuslogprior'] - (lw + z2 / 2 + ln)), abs(j['best']['minuslogpost'] - t['minuslogpost'])]
    bad += max(err) > 2e-3
    S[r] = dict(mlp=t['minuslogpost'], stat=t['chi2'] + z2, lw=lw, sweeps=len(j['sweeps']), last=j['residual_gain'],
                start=j['start']['minuslogpost'], evals=j['evaluations'])
print('%d runs; internal consistency of the files (four identities, tolerance 0.002): %s' % (len(runs), 'all ok' if not bad else '%d FAILED' % bad))
print('constants of the uniform priors, 2 x [sum of ln(width) of the model - of LCDM], from the yaml files: '
      + ', '.join('%s %.4f' % (m, 2 * (S[m + '_pp']['lw'] - S['lcdm_pp']['lw'])) for m in K)
      + '   (launcher: w0wa %.4f, clocks %.4f)' % (2 * math.log(10), 2 * math.log(1.4)))


def best(m, d):
    c = [r for r in ('%s_%s' % (m, d), '%s_%s_b' % (m, d)) if r in S]
    return min(c, key=lambda r: S[r]['mlp']) if c else None


print('\nDelta against LCDM = difference of [chi2 + squared pulls of the Gaussian priors], lower of the two starts;')
print('in brackets the two-sided Gaussian equivalent for 2, 2, 1, 1 extra parameters, then AIC = Delta + 2 x parameters')
print('%-34s %-22s %-22s %-22s %s' % ('', 'w0wa', 'emergent clock', 'stellar clock', 'stellar, HMcode only'))
for name, d in (('no weak lensing, Pantheon+', 'nl'), ('weak lensing, Pantheon+', 'pp'), ('weak lensing, Union3', 'union3'),
                ('weak lensing, DES-Dovekie', 'desdovekie'), ('weak lensing, DESY5', 'desy5')):
    L = S[best('lcdm', d)]
    cells = []
    for m, k in K.items():
        r = best(m, d)
        if r:
            dd = S[r]['stat'] - L['stat']
            cells.append('%+.2f (%.2fσ) %+.1f' % (dd, sig(dd, k), dd + 2 * k))
    print('%-34s %s' % (name, '   '.join('%-20s' % c for c in cells)))

d2 = [2 * (S[m + '_' + s + '_b']['mlp'] - S[m + '_' + s]['mlp']) for m in ('lcdm', 'w0wa', 'ivac', 'ivacst') for s in ('union3', 'desdovekie', 'desy5')]
rms = float(np.sqrt(np.mean(np.square(d2))))
print('\ntwo starts of the same search (12 pairs): rms difference %.2f in 2 x (-log posterior), largest %.2f;' % (rms, max(map(abs, d2))))
print('  -> one search is reproducible to about %.2f (1 sigma), a Delta between two single searches to about %.2f' % (rms / 2 ** 0.5, rms))
one = [r for r in runs if S[r]['sweeps'] == 1]
print('searches that stopped after one sweep and one BOBYQA step (no sweep around the final point): %d of %d' % (len(one), len(runs)))
big = [(r, S[r]['last']) for r in runs if S[r]['last'] >= 0.25]
print('searches called converged whose last round gained 0.25 or more in all (each part below 0.25): '
      + ', '.join('%s %.3f' % x for x in big))

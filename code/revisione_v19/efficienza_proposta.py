"""Review of v1.9, check 4: how far can the chains of one night go? Two toy estimates of the efficiency of cobaya's
proposal for the 8 parameters that need a run of CLASS, with the proposal covariance of the earlier chains.

Input from the run of 21 December 2026: the search of ivacst_pp probed the posterior at +-2 sigma along the principal
axes of catene/ivac_lente.covmat. If that covariance were the local shape of the posterior, -log posterior would
rise by 2 at every probe; along the axes of the cosmological parameters it rose by 8.6, 12.2, 4.2, 2.2, 2.2, 3.3,
2.1, 7.6: the posterior is narrower than the covariance there (ratio of widths 0.41 to 0.97), as expected for a
curved valley (alpha-gamma) whose length the covariance of a chain includes. The nuisance axes are fine (1.8 to 2.5).
Toy 1: Gaussian target with those ratios. Toy 2: the same with a curved valley in the first two axes.
Proposal as in cobaya (BlockedProposer): one direction of a random orthonormal basis per step, length = scale x r,
r from 1/3 exponential + 2/3 Rayleigh. Result: integrated autocorrelation time in steps that run CLASS.

Usage: python efficienza_proposta.py      (about 5 minutes)"""
import json, os
import numpy as np
from scipy.stats import special_ortho_group

HERE = os.path.dirname(os.path.abspath(__file__))
j = json.load(open(os.path.join(HERE, '..', 'lensing_ufficiale', 'risultati_stellare', 'catene', 'ivacst_pp.ricerca.json')))
P = j['sweeps'][-1]['probes'][:len(j['groups'][0]['parameters'])]
RATIO = np.array([np.sqrt(2 / ((p[0] + p[1]) / 2)) for p in P])       # width of the posterior / width of the covariance


def tau(v):
    """integrated autocorrelation time (Sokal window)"""
    v = v - v.mean(); f = np.fft.rfft(v, 2 * len(v)); c = np.fft.irfft(f * np.conj(f))[:len(v)]; c /= c[0]
    t = 1.
    for k in range(1, len(v)):
        t += 2 * c[k]
        if k > 6 * t:
            break
    return t


def chain(logp, x, scale, n, seed=1):
    rng = np.random.default_rng(seed); d = len(x)
    lp = logp(x); acc = 0; xs = np.empty((n, d))
    for i in range(n):
        if i % d == 0:
            Rm = special_ortho_group.rvs(d, random_state=rng)
        r = rng.standard_exponential() if rng.uniform() < 0.33 else np.sqrt(rng.chisquare(2))
        y = x + Rm[:, i % d] * r * scale; lq = logp(y)
        if lq > lp or rng.standard_exponential() > lp - lq:
            x, lp = y, lq; acc += 1
        xs[i] = x
    return acc / n, [tau(xs[:, k]) for k in range(d)]


print('width of the posterior / width of the proposal covariance along the 8 cosmological axes (from the probes):')
print('  ' + ' '.join('%.2f' % r for r in RATIO))
print('Toy 1, Gaussian target with those widths:')
for sc in (1.9, 1.2):
    a, t = chain(lambda x: -0.5 * np.sum((x / RATIO) ** 2), np.zeros(8), sc, 200000)
    print('  proposal scale %.1f: acceptance %.2f, autocorrelation time: worst %.0f, mean %.0f steps' % (sc, a, max(t), np.mean(t)))
a, t = chain(lambda x: -0.5 * np.sum(x ** 2), np.zeros(8), 1.9, 200000)
print('  (a covariance that matches the target, scale 1.9: acceptance %.2f, worst %.0f, mean %.0f)' % (a, max(t), np.mean(t)))
w = float(RATIO[:2].min()); b = np.sqrt((1 - w * w) / 2); rest = RATIO[2:]
banana = lambda x: -0.5 * x[0] ** 2 - 0.5 * ((x[1] - b * (x[0] ** 2 - 1)) / w) ** 2 - 0.5 * np.sum((x[2:] / rest) ** 2)
print('Toy 2, curved valley in the first two axes (unit variance in both, width %.2f across), the others as above:' % w)
x0 = np.zeros(8); x0[1] = -b
for sc in (1.9, 1.2):
    a, t = chain(banana, x0.copy(), sc, 300000, seed=2)
    print('  proposal scale %.1f: acceptance %.2f, autocorrelation time: along the valley %.0f and %.0f, others at most %.0f steps'
          % (sc, a, t[0], t[1], max(t[2:])))
print('One night: about 1300 runs of CLASS per chain (8 chains, 3 threads, 10 hours, 27 s each). With an autocorrelation')
print('time of 50 to 300 steps that is 4 to 25 independent points per chain, 35 to 200 in all: R-1 of the order of')
print('1 / (points per chain) = 0.04 to 0.25 on the parameters of the valley.')

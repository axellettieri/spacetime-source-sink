"""Gives a chain a better proposal when it is stuck (R-1 above 2: cobaya stops learning the proposal by itself).
Builds the covariance of all sampled parameters from the four chains together (second half), which captures the
foreground parameters of Planck that wander between chains, writes it as the model's starting covmat (leaving out
A_planck, so that cobaya also goes back to learning early, at R-1 < 30), and removes the stale learned covmat.
Run with the model's chains STOPPED; then relaunch with lancia.sh (the chains resume, nothing is lost).
Usage: python migliora_covmat.py ivac"""
import sys, glob, os, shutil, numpy as np
m = sys.argv[1] if len(sys.argv) > 1 else 'ivac'
old = 'catene/%s.covmat' % m
names = open(old).readline().lstrip('#').split()
X, W = [], []
for f in sorted(glob.glob('catene/%s.[0-9]*.txt' % m)):
    cols = open(f).readline().lstrip('#').split(); d = np.loadtxt(f, ndmin=2); d = d[len(d) // 2:]
    X.append(d[:, [cols.index(p) for p in names]]); W.append(d[:, 0])
X = np.concatenate(X); W = np.concatenate(W)
C = np.cov(X.T, aweights=W)
keep = [i for i, p in enumerate(names) if p != 'A_planck']
C = C[np.ix_(keep, keep)]; kn = [names[i] for i in keep]
w, V = np.linalg.eigh(C); C = (V * np.maximum(w, 1e-12 * w.max())) @ V.T      # keep it positive definite
if os.path.exists('%s.covmat' % m) and not os.path.exists('%s.covmat.iniziale' % m):
    shutil.copy('%s.covmat' % m, '%s.covmat.iniziale' % m)
np.savetxt('%s.covmat' % m, C, header=' '.join(kn), comments='# ')
os.replace(old, old + '.vecchia')
print('new starting covmat for %s: %d parameters, from %d points' % (m, len(kn), len(X)))
for p in ('amp_143', 'amp_217', 'n_143x217', 'logalpha', 'loggamma'):
    if p in kn: print('  %-10s sigma %.3g' % (p, np.sqrt(C[kn.index(p), kn.index(p)])))

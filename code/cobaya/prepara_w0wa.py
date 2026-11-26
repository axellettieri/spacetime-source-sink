"""Better starting proposal for w0wa, borrowed from the converged LCDM chains: all shared parameters (cosmology and
Planck nuisance) from the LCDM samples, plus w0 and wa with the usual DESI-like widths and correlations. A_planck is left
out so that cobaya learns the proposal early (R-1 < 30). Removes w0wa's stale learned covmat.
Run with the w0wa chains STOPPED, then relaunch with lancia.sh."""
import glob, os, numpy as np
names = open('catene/lcdm.covmat').readline().lstrip('#').split()
X, W = [], []
for f in sorted(glob.glob('catene/lcdm.[0-9]*.txt')):
    cols = open(f).readline().lstrip('#').split(); d = np.loadtxt(f, ndmin=2); d = d[len(d) // 2:]
    X.append(d[:, [cols.index(p) for p in names]]); W.append(d[:, 0])
C = np.cov(np.concatenate(X).T, aweights=np.concatenate(W))
keep = [i for i, p in enumerate(names) if p != 'A_planck']; C = C[np.ix_(keep, keep)]; names = [names[i] for i in keep]
n = len(names); big = np.zeros((n + 2, n + 2)); big[:n, :n] = C
s0, sa = 0.06, 0.25; big[n, n] = s0 ** 2; big[n + 1, n + 1] = sa ** 2; big[n, n + 1] = big[n + 1, n] = -0.85 * s0 * sa
iH = names.index('H0'); sH = 0.7                       # w0wa lets H0 move more than LCDM
big[iH, iH] = sH ** 2
for j, r in ((n, -0.6), (n + 1, 0.3)):
    big[iH, j] = big[j, iH] = r * sH * np.sqrt(big[j, j])
w, V = np.linalg.eigh(big); big = (V * np.maximum(w, 1e-12 * w.max())) @ V.T
np.savetxt('w0wa.covmat', big, header=' '.join(names + ['w0_fld', 'wa_fld']), comments='# ')
if os.path.exists('catene/w0wa.covmat'): os.replace('catene/w0wa.covmat', 'catene/w0wa.covmat.vecchia')
print('w0wa starting covmat: %d parameters (from %d LCDM points)' % (n + 2, sum(len(x) for x in X)))

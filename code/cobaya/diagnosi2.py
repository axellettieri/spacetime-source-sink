"""Which parameters are slow to converge: per-parameter R-1 (spread of the chain means / typical spread inside a chain).
Usage: python diagnosi2.py ivac"""
import sys, glob, numpy as np
m = sys.argv[1] if len(sys.argv) > 1 else 'ivac'
fs = sorted(glob.glob('catene/%s.[0-9]*.txt' % m)); names = open(fs[0]).readline().lstrip('#').split()
ch = []
for f in fs:
    d = np.loadtxt(f, ndmin=2); ch.append(d[len(d) // 2:])
res = []
for j, p in enumerate(names[2:], start=2):
    mus, vs = [], []
    for d in ch:
        w = d[:, 0]; x = d[:, j]; mu = np.average(x, weights=w); mus.append(mu); vs.append(np.average((x - mu) ** 2, weights=w))
    W = np.mean(vs); B = np.var(mus, ddof=1)
    if W > 0: res.append((B / W, p, np.mean(mus), np.sqrt(W), mus))
res.sort(reverse=True)
print('parameter            R-1(approx)   mean     spread   chain means')
for r, p, mu, sd, mus in res[:12]:
    print('%-20s %8.3f   %9.4g %9.3g   %s' % (p, r, mu, sd, ' '.join('%.4g' % x for x in mus)))

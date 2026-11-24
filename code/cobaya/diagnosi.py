"""Per-chain summary of a model (to see why R-1 is high): mean and spread of the main parameters in each chain.
Usage: python diagnosi.py ivac"""
import sys, glob, numpy as np
m = sys.argv[1] if len(sys.argv) > 1 else 'ivac'
want = ['logalpha', 'loggamma', 'H0', 'omega_cdm', 'Omega_m_today', 'logA', 'tau_reio']
for f in sorted(glob.glob('catene/%s.[0-9]*.txt' % m)):
    names = open(f).readline().lstrip('#').split(); d = np.loadtxt(f, ndmin=2)
    w = d[:, 0]; d = d[len(d) // 3:]; w = w[len(w) // 3:]     # drop the first third
    out = []
    for p in want:
        if p in names:
            x = d[:, names.index(p)]; mu = np.average(x, weights=w); sd = np.sqrt(np.average((x - mu) ** 2, weights=w))
            out.append('%s %.4g±%.2g' % (p, mu, sd))
    print('%s  n=%d  best -2lnP %.2f | %s' % (f.split('/')[-1], len(d), 2 * d[:, 1].min(), '  '.join(out)))

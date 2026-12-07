import numpy as np, sys
D0 = sys.argv[1] if len(sys.argv) > 1 else '.'
def load(f):
    h = open(f).readline().lstrip('#').split(); return h, np.loadtxt(f)
keys = ['logA', 'n_s', 'omega_b', 'omega_cdm', 'tau_reio', 'H0', 'logalpha', 'loggamma', 'Omega_m_today',
        'sigma8', 'S8_today', 'ivac_alpha', 'ivac_gamma', 'log10T_heat_hmcode']
for m in ['lcdm', 'ivac']:
    ch = [load(f'{D0}/{m}_lente.{i}.txt') for i in range(1, 5)]; h = ch[0][0]
    print('==', m, [len(c[1]) for c in ch])
    for fr in (0.3, 0.5):
        res = {}
        for k in h[2:]:
            j = h.index(k); M = []; V = []
            for _, d in ch:
                d = d[int(fr * len(d)):]; w = d[:, 0]; x = d[:, j]
                mu = np.average(x, weights=w); M.append(mu); V.append(np.average((x - mu) ** 2, weights=w))
            V = np.mean(V); res[k] = np.var(M, ddof=1) / V if V > 0 else 0
        print(' burn', fr, 'worst:', [(k, round(v, 3)) for k, v in sorted(res.items(), key=lambda t: -t[1])[:6]])
        print('   key:', [(k, round(res[k], 3)) for k in keys if k in res])
    D = np.concatenate([d[int(.3 * len(d)):] for _, d in ch]); w = D[:, 0]
    for k in keys + ['chi2']:
        if k in h:
            x = D[:, h.index(k)]; o = np.argsort(x); c = np.cumsum(w[o]) / w.sum()
            lo, me, hi = [x[o][np.searchsorted(c, q)] for q in (0.16, 0.5, 0.84)]
            print('   %-20s mean %.4f  median %.4f  68%%: [%.4f, %.4f]' % (k, np.average(x, weights=w), me, lo, hi))
    print('   min chi2 in chains', D[:, h.index('chi2')].min())

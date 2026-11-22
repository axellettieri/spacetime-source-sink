import json, glob, numpy as np
print('run      | V max at step | F at V max | absorbed/created at V max | F at 2x step | sink per merged mass / expansion rate (early)')
for f in sorted(glob.glob(__import__('sys').argv[1] if len(__import__('sys').argv)>1 else 'r_*.json')):
    d = json.load(open(f)); r = np.array(d['rows']); t, V, cre, ab, F = r[:, 0], r[:, 1], r[:, 2], r[:, 3], r[:, 4]
    Vs = np.convolve(V, np.ones(5) / 5, 'same'); i = np.argmax(Vs[2:-2]) + 2
    print('%-8s | %7d | %.3f | %.3f | ' % (f[2:-5], t[i], F[i], ab[i] / max(cre[i], 1)), end='')
    # vacuum-like quantity = V; ratio of absorption to creation over time
    for q in (0.25, 0.5, 2, 4):
        j = np.argmin(abs(t - q * t[i])); print('%.2f/%.2f ' % (F[j], ab[j] / max(cre[j], 1)), end='')
    print()

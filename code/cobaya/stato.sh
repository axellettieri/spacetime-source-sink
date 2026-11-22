#!/bin/bash
# Shows how far the chains are: convergence R-1 (stops at 0.01), number of accepted points, best chi2 so far.
QUI="$(cd "$(dirname "$0")" && pwd)"; cd "$QUI"
source ~/cosmo-venv/bin/activate
for m in ivac lcdm w0wa; do
  r=$(grep -o "R-1 = [0-9.e+-]*" log/$m.log 2>/dev/null | tail -1)
  run=$(pgrep -f "cobaya-run -r $m.yaml" > /dev/null && echo running || echo stopped)
  python - "$m" "$r" "$run" <<'PY'
import sys, glob, numpy as np
m, r, run = sys.argv[1:4]; n = 0; best = None
for f in glob.glob('catene/%s.[0-9]*.txt' % m):
    try:
        d = np.loadtxt(f, ndmin=2)
        if len(d): n += int(d[:, 0].sum()); b = 2*d[:, 1].min(); best = b if best is None else min(best, b)
    except Exception: pass
print('%-5s %-8s  points %7d   %-14s  best -2lnP %s' % (m, run, n, r or 'R-1 = (not yet)', '%.2f' % best if best else '-'))
PY
done

#!/bin/bash
# Shows how far the chains are.
#  accepted = accepted points (rows), steps = total steps (weights)
#  R-1 = convergence (cobaya computes it only after a few thousand accepted points; the chain stops at 0.01)
#  best -2lnP = best point found so far (lower is better)
QUI="$(cd "$(dirname "$0")" && pwd)"; cd "$QUI"
source ~/cosmo-venv/bin/activate
for m in ivac lcdm w0wa; do
  r=$(grep -o "R-1 = [0-9.e+-]* after [0-9]* accepted" log/$m.log 2>/dev/null | tail -1)
  run=$(pgrep -f "cobaya-run -r $m.yaml" > /dev/null && echo running || ( (grep -qs "converged: true" catene/$m.checkpoint || [ -e catene/$m.fatto ]) && echo DONE || echo waiting))
  pgrep -f "cobaya-run -M -r catene/$m" > /dev/null && run=bestfit
  python - "$m" "$r" "$run" <<'PY'
import sys, glob, numpy as np
m, r, run = sys.argv[1:4]; n = 0; acc = 0; best = None
for f in glob.glob('catene/%s.[0-9]*.txt' % m):
    try:
        d = np.loadtxt(f, ndmin=2)
        if len(d):
            n += int(d[:, 0].sum()); acc += len(d); b = 2*d[:, 1].min(); best = b if best is None else min(best, b)
    except Exception: pass
r = r.split(' after')[0] if r else 'R-1 not computed yet'
print('%-5s %-8s accepted %6d  steps %7d   %-22s best -2lnP %s' % (m, run, acc, n, r, '%.2f' % best if best else '-'))
PY
done
for m in ivac lcdm w0wa; do [ -s catene/$m.minimum ] && echo "$m best fit: $(grep -m1 -i "chi2\|minuslogpost" catene/$m.minimum)"; done
exit 0

#!/bin/bash
# Launches or resumes the chains, automatically and in order. Safe to run any time (also from cron every 20 minutes):
#  - at most two models at once (32 GB of RAM): first ivac and lcdm, then w0wa as soon as one of them has converged;
#  - a model that has converged (cobaya writes 'converged: true' in catene/<model>.checkpoint) is not relaunched;
#  - when all three have converged, it runs the precise best fit (minimize) of each model, one at a time.
# Force specific models:  bash lancia.sh w0wa
QUI="$(cd "$(dirname "$0")" && pwd)"; cd "$QUI"
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=${THREADS:-1}   # THREADS=4 bash lancia.sh ivac : 4 threads per chain when a model runs alone
mkdir -p catene log
finito() { grep -qs "converged: true" "catene/$1.checkpoint" || [ -e "catene/$1.fatto" ]; }   # .fatto = stopped by hand, close enough
gira() { pgrep -f "cobaya-run -r $1.yaml" > /dev/null || pgrep -f "cobaya-run -M -f catene/$1.updated" > /dev/null; }
avvia() { setsid nohup mpirun -n 4 --bind-to none cobaya-run -r $1.yaml >> log/$1.log 2>&1 < /dev/null & echo "$1: started (log in log/$1.log)"; }
if [ $# -gt 0 ]; then
  for m in "$@"; do gira $m && echo "$m: already running" || avvia $m; done; exit 0
fi
attivi=0; for m in ivac lcdm w0wa; do gira $m && attivi=$((attivi+1)); done
for m in ivac lcdm w0wa; do
  if finito $m; then echo "$m: converged"; continue; fi
  if gira $m; then echo "$m: running"; continue; fi
  if [ $attivi -lt 2 ]; then avvia $m; attivi=$((attivi+1)); else echo "$m: waiting for a free slot"; fi
done
if finito ivac && finito lcdm && finito w0wa && [ $attivi -eq 0 ]; then
  for m in ivac lcdm w0wa; do
    if [ ! -s catene/$m.minimum ]; then
      # -M: start from the best point of the chain; -f only replaces old best-fit files (the minimizer cannot resume)
      setsid nohup mpirun -n 4 --bind-to none cobaya-run -M -f catene/$m.updated.yaml >> log/${m}_minimo.log 2>&1 < /dev/null &
      echo "$m: best-fit search started (log/${m}_minimo.log)"; exit 0
    fi
  done
  echo "ALL DONE: chains converged and best fits in catene/*.minimum"
fi

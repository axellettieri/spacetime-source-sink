#!/bin/bash
# Launches (or resumes, if already started) the three chains in the background: source-sink model, LCDM, w0wa.
# Each model: 4 MPI chains x 1 thread. With 32 GB of RAM only two models fit at once (about 2.8 GB per chain):
# by default ivac and lcdm; w0wa afterwards with:  bash lancia.sh w0wa
# Safe to close the terminal. Relaunching this script resumes from where it stopped (e.g. after a reboot).
QUI="$(cd "$(dirname "$0")" && pwd)"; cd "$QUI"
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=1
mkdir -p catene log
MODELLI="${@:-ivac lcdm}"
for m in $MODELLI; do
  if pgrep -f "cobaya-run -r $m.yaml" > /dev/null; then echo "$m: already running"; continue; fi
  setsid nohup mpirun -n 4 --bind-to none cobaya-run -r $m.yaml > log/$m.log 2>&1 < /dev/null &
  echo "$m: started (log in log/$m.log)"
done

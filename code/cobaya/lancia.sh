#!/bin/bash
# Launches (or resumes, if already started) the three chains in the background: source-sink model, LCDM, w0wa.
# Each model: 4 MPI chains x 1 thread = 12 processes in total (the Ryzen 1700 has 16 threads: 4 stay free).
# Safe to close the terminal. Relaunching this script resumes from where it stopped (e.g. after a reboot).
QUI="$(cd "$(dirname "$0")" && pwd)"; cd "$QUI"
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=1
mkdir -p catene log
for m in ivac lcdm w0wa; do
  if pgrep -f "cobaya-run -r $m.yaml" > /dev/null; then echo "$m: already running"; continue; fi
  setsid nohup mpirun -n 4 --bind-to none cobaya-run -r $m.yaml > log/$m.log 2>&1 < /dev/null &
  echo "$m: started (log in log/$m.log)"
done

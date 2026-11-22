#!/bin/bash
# After the chains: precise best fit of each model, starting from the best point of its chain. Gives the final delta chi2.
QUI="$(cd "$(dirname "$0")" && pwd)"; cd "$QUI"
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=1
for m in ivac lcdm w0wa; do
  setsid nohup mpirun -n 4 --bind-to none cobaya-run -M -r catene/$m.updated.yaml > log/${m}_minimo.log 2>&1 &
done
wait
for m in ivac lcdm w0wa; do echo "$m: $(grep -h 'chi2' catene/$m.minimum 2>/dev/null | head -1) $(head -3 catene/$m.minimum 2>/dev/null | tail -1)"; done

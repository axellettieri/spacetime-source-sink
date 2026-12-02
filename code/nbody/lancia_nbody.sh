#!/bin/bash
# N-body calibration of the non-linear power spectrum of the source-sink model (paired LCDM / ivac runs).
#   bash ~/calcoli_finali/nbody_pkg/lancia_nbody.sh
# Needs the GPU free (cockpit-rerank and ollama stopped). Each run ~20-40 min on the V100; 8 runs in sequence.
# Already finished runs are skipped, so the script can be relaunched after an interruption.
set -e
Q=~/calcoli_finali; cd $Q
cp nbody_pkg/*.py .
source ~/cosmo-venv/bin/activate
[ -f nbody/tables_ivac.npz ] || python prepara_nbody.py lcdm ivac
deactivate
cd nbody
for L in 1000 250; do for s in 1 2; do for m in lcdm ivac; do
  [ -f sim_${m}_L${L}_s${s}.npz ] || MANAGED=1 ~/cosmo/venv/bin/python ../nbody_ivac.py tables_$m.npz sim_${m}_L${L}_s${s} \
       --np 512 --ng 640 --L $L --steps 300 --seed $s > log_${m}_L${L}_s${s}.txt 2>&1
  echo "$(date +%H:%M) sim_${m}_L${L}_s${s} done"
done; done; done
source ~/cosmo-venv/bin/activate
python ../analizza_nbody.py

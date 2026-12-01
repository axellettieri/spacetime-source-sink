#!/bin/bash
# Second round of best-fit searches with weak lensing (see prepara_giro2.py). One process per run, 3 threads each.
#   bash ~/calcoli_finali/lente_ai_one/giro2.sh
Q=~/calcoli_finali; cd $Q
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=3
cp lente_ai_one/prepara_giro2.py .
python prepara_giro2.py || exit 1
for r in ivac lcdm w0wa w0wa_da_lcdm; do
  setsid nohup cobaya-run -f ${r}_giro2.yaml > log/${r}_giro2.log 2>&1 < /dev/null &
  echo "$r: second round started (log/${r}_giro2.log)"
done

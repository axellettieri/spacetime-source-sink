#!/bin/bash
# Third round: each model restarts from its round-2 minimum (convergence check).
#   bash ~/calcoli_finali/lente_ai_one/giro3.sh
Q=~/calcoli_finali; cd $Q
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=4
cp lente_ai_one/prepara_giro2.py .
python prepara_giro2.py giro2 giro3 || exit 1
for r in ivac lcdm w0wa; do
  setsid nohup cobaya-run -f ${r}_giro3.yaml > log/${r}_giro3.log 2>&1 < /dev/null &
  echo "$r: third round started (log/${r}_giro3.log)"
done

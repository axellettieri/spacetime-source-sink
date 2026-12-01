#!/bin/bash
# Systematic check of the non-linear modelling: the source-sink model with HMcode's own growth history
# (vacuum treated as constant, IVAC_HMCODE_GROWTH=const) instead of the true one, starting from the round-3 minimum.
#   bash ~/calcoli_finali/lente_ai_one/giro_const.sh
Q=~/calcoli_finali; cd $Q
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=8 IVAC_HMCODE_GROWTH=const
python prepara_giro2.py giro3 const | grep ivac || exit 1
setsid nohup cobaya-run -f ivac_const.yaml > log/ivac_const.log 2>&1 < /dev/null &
echo "ivac (HMcode growth with constant vacuum) started (log/ivac_const.log)"

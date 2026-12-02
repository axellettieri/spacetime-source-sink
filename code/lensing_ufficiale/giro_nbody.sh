#!/bin/bash
# Source-sink model with the non-linear spectrum corrected by the paired N-body runs (C = R_sim / R_HMcode),
# starting from the round-3 minimum. Two variants bracket the small-scale extrapolation:
#   nb    correction held at its last measured value beyond k ~ 3/Mpc
#   nbk2  correction tapered to 1 between k = 2 and 4/Mpc (where the simulations lose resolution)
#   bash ~/calcoli_finali/lente_ai_one/giro_nbody.sh
Q=~/calcoli_finali; cd $Q
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=6 IVAC_NBODY_CORR=$Q/nbody/correzione_nbody.npz
cp lente_ai_one/shear_like.py lente_ai_one/prepara_giro2.py .
for v in nb nbk2; do
  python prepara_giro2.py giro3 $v | grep ivac || exit 1
done
setsid nohup cobaya-run -f ivac_nb.yaml > log/ivac_nb.log 2>&1 < /dev/null &
IVAC_NBODY_KMAX=2 setsid nohup cobaya-run -f ivac_nbk2.yaml > log/ivac_nbk2.log 2>&1 < /dev/null &
echo "ivac with N-body correction started: log/ivac_nb.log, log/ivac_nbk2.log"

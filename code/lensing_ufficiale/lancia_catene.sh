#!/bin/bash
# Full chains with weak lensing: LCDM and the source-sink model (N-body correction, k_max 2), 4 MPI chains each
# with 2 threads (16 cores), R-1 < 0.02. Proposal from the one-hour test. About one day.
#   bash ~/calcoli_finali/lente_ai_one/lancia_catene.sh          start
#   bash ~/calcoli_finali/lente_ai_one/lancia_catene.sh stato    progress and convergence
Q=~/calcoli_finali; cd $Q
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=2
if [ "$1" = stato ]; then
  for m in lcdm ivac; do
    echo "== $m"; grep -h -E 'Progress' log/${m}_lente.log | tail -n 1
    grep -h -E 'Convergence of means|Convergence of bounds|has converged|Mean of distances' log/${m}_lente.log | tail -n 2
  done
  ps -C cobaya-run -o pid= | wc -l | xargs echo "cobaya processes:"
  exit 0
fi
cp lente_ai_one/prepara_catene.py .
python prepara_catene.py lente lcdm:giro3 ivac:nbk2 || exit 1
setsid nohup mpirun -n 4 --bind-to none -x OMP_NUM_THREADS -x COBAYA_PACKAGES_PATH \
  cobaya-run -f lcdm_lente.yaml > log/lcdm_lente.log 2>&1 < /dev/null &
setsid nohup mpirun -n 4 --bind-to none -x OMP_NUM_THREADS -x COBAYA_PACKAGES_PATH \
  -x IVAC_NBODY_CORR=$Q/nbody/correzione_nbody.npz -x IVAC_NBODY_KMAX=2 \
  cobaya-run -f ivac_lente.yaml > log/ivac_lente.log 2>&1 < /dev/null &
echo "chains started: log/lcdm_lente.log, log/ivac_lente.log"

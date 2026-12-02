#!/bin/bash
# One-hour timing test of the full chains with weak lensing (one chain per model, LCDM and source-sink model
# with the N-body correction). Afterwards: bash ~/calcoli_finali/lente_ai_one/prova_catene.sh report
#   bash ~/calcoli_finali/lente_ai_one/prova_catene.sh
Q=~/calcoli_finali; cd $Q
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=6
if [ "$1" = report ]; then
  for m in lcdm ivac; do
    echo "== $m"
    grep -h -i -E 'speed|evaluat' log/${m}_prova.log | head -n 8
    grep -h -E 'Progress|accept' log/${m}_prova.log | tail -n 3
    f=catene/${m}_prova.1.txt; [ -f $f ] || f=catene/${m}_prova.txt
    [ -f $f ] && echo "rows in chain: $(grep -vc '^#' $f)   (file $f)"
  done
  exit 0
fi
cp lente_ai_one/shear_like.py lente_ai_one/prepara_catene.py .
python prepara_catene.py prova lcdm:giro3 ivac:nbk2 || exit 1
rm -f catene/lcdm_prova.* catene/ivac_prova.*
setsid nohup timeout 3600 cobaya-run -f lcdm_prova.yaml > log/lcdm_prova.log 2>&1 < /dev/null &
IVAC_NBODY_CORR=$Q/nbody/correzione_nbody.npz IVAC_NBODY_KMAX=2 \
  setsid nohup timeout 3600 cobaya-run -f ivac_prova.yaml > log/ivac_prova.log 2>&1 < /dev/null &
echo "timing test started, stops by itself after one hour: log/lcdm_prova.log, log/ivac_prova.log"

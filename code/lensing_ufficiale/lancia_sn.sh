#!/bin/bash
# Supernova-sample check with weak lensing: LCDM, w0wa and the source-sink model with Union3, DES-Dovekie and
# DESY5 in place of Pantheon+ (9 minimizations, 3 at a time, about 3-4 hours).
#   bash ~/calcoli_finali/lente_ai_one/lancia_sn.sh          checks, installs the data, starts in background
#   bash ~/calcoli_finali/lente_ai_one/lancia_sn.sh stato    progress and results
Q=~/calcoli_finali; cd $Q
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=5
SAMPLES="union3 desdovekie desy5"
if [ "$1" = stato ]; then
  for s in $SAMPLES; do for m in lcdm w0wa ivac; do
    f=catene/${m}_sn_${s}.minimum
    if [ -f $f ]; then python -c "import numpy as np; h=open('$f.txt').readline().lstrip('#').split(); d=np.loadtxt('$f.txt',ndmin=2)[0]; r=dict(zip(h,d)); sn=[v for k,v in r.items() if k.startswith('chi2__sn.')][0]; print('%-5s %-11s chi2 %.2f  SN %.2f  KiDS %.2f  DES %.2f' % ('$m','$s',r['chi2'],sn,r['chi2__shear_like.KiDSLegacy'],r['chi2__shear_like.DESY6Shear']))"
    elif [ -f log/${m}_sn_${s}.log ]; then echo "$m $s running: $(tail -n 1 log/${m}_sn_${s}.log | cut -c1-80)"
    else echo "$m $s waiting"; fi
  done; done
  exit 0
fi
if [ "$1" = run ]; then
  for s in $SAMPLES; do
    for m in lcdm w0wa ivac; do
      if [ $m = ivac ]; then
        IVAC_NBODY_CORR=$Q/nbody/correzione_nbody.npz IVAC_NBODY_KMAX=2 cobaya-run -f ${m}_sn_${s}.yaml > log/${m}_sn_${s}.log 2>&1 &
      else
        cobaya-run -f ${m}_sn_${s}.yaml > log/${m}_sn_${s}.log 2>&1 &
      fi
    done
    wait
    echo "$(date +%H:%M) $s done" >> log/sn.log
  done
  exit 0
fi
python -c "import cobaya, cobaya.likelihoods.sn.desdovekie, cobaya.likelihoods.sn.union3, cobaya.likelihoods.sn.desy5; print('cobaya', cobaya.__version__, ': SN likelihoods present')" || { python -c "import cobaya; print('cobaya', cobaya.__version__, ': DES-Dovekie missing (needs cobaya >= 3.6.2)')"; exit 1; }
cobaya-install sn.union3 sn.desdovekie sn.desy5 -p $COBAYA_PACKAGES_PATH 2>&1 | tail -n 2
cp lente_ai_one/prepara_sn.py lente_ai_one/shear_like.py .
python prepara_sn.py $SAMPLES || exit 1
setsid nohup bash lente_ai_one/lancia_sn.sh run > /dev/null 2>&1 < /dev/null &
echo "started in background; progress: bash ~/calcoli_finali/lente_ai_one/lancia_sn.sh stato"

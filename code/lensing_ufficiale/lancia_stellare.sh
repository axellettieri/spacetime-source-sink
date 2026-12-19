#!/bin/bash
# Final analysis with the stellar clock, and true minima for every supernova sample (protocollo_stellare.md).
# 33 searches in 3 stages, several hours on the analysis machine: the checks print an estimate from measured times.
#   bash ~/calcoli_finali/lente_ai_one/lancia_stellare.sh             checks (a few minutes), then starts in background
#   bash ~/calcoli_finali/lente_ai_one/lancia_stellare.sh prova       checks only, starts nothing
#   bash ~/calcoli_finali/lente_ai_one/lancia_stellare.sh stato       progress
#   bash ~/calcoli_finali/lente_ai_one/lancia_stellare.sh riassunto   comparison tables (written at the end anyway)
# Launching again after an interruption resumes from the first unfinished search.
# Only some stages:  STELLARE_STAGES=nl,pp bash ~/calcoli_finali/lente_ai_one/lancia_stellare.sh   (stages: nl, pp, sn)
# Files expected in lente_ai_one/: lancia_stellare.py cerca_minimo.py prova_stellare.py clock_stellare.dat
# (ivac_theory.py, shear_like.py and the data of the earlier runs are used as they are in the run folder).
Q=~/calcoli_finali; S=lente_ai_one
cd $Q || exit 1
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages
if [ "$1" = stato ] || [ "$1" = riassunto ]; then
  [ -f lancia_stellare.py ] || cp $S/lancia_stellare.py .
  python lancia_stellare.py $1
  exit $?
fi
if pgrep -f "lancia_stellare.py run" > /dev/null; then
  echo "already running; progress: bash ~/calcoli_finali/lente_ai_one/lancia_stellare.sh stato"
  exit 1
fi
mkdir -p log catene
cp $S/lancia_stellare.py $S/cerca_minimo.py $S/prova_stellare.py $S/clock_stellare.dat . || exit 1
python -c "import cobaya.likelihoods.sn.union3, cobaya.likelihoods.sn.desdovekie, cobaya.likelihoods.sn.desy5" \
  || { echo "supernova likelihoods missing in this cobaya: nothing was started"; exit 1; }
python lancia_stellare.py prova 2>&1 | tee log/stellare_prova.log
[ ${PIPESTATUS[0]} = 0 ] || { echo "checks FAILED: nothing was started (the output is in log/stellare_prova.log)"; exit 1; }
[ "$1" = prova ] && exit 0
setsid nohup python lancia_stellare.py run > log/stellare.out 2>&1 < /dev/null &
echo "started in background; progress: bash ~/calcoli_finali/lente_ai_one/lancia_stellare.sh stato"

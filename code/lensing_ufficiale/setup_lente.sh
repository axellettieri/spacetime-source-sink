#!/bin/bash
# Weak-lensing step on ai-one. Run from anywhere:  bash ~/calcoli_finali/lente_ai_one/setup_lente.sh
#  1. applies the HMcode fix to the modified CLASS (the ivac vacuum was invisible to HMcode) and rebuilds classy
#  2. copies the shear likelihoods and data next to the other run files
#  3. checks the KiDS module against the official KiDS chain (chi2 must be ~127)
#  4. writes <model>_kids.yaml and starts the three best-fit searches (Planck + ACT + DESI + Pantheon+ + KiDS-Legacy)
set -e
Q=~/calcoli_finali; L=$Q/lente_ai_one
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=1
cd ~/class_ivac
if git apply --check "$L/hmcode_ivac.patch" 2>/dev/null; then git apply "$L/hmcode_ivac.patch"; echo "HMcode fix applied"; else echo "HMcode fix already present"; fi
make -j8 class > /dev/null && pip install -q . && echo "classy rebuilt"
cd $Q
cp $L/ivac_theory.py $L/shear_like.py $L/prepara_yaml.py $L/verifica.py .
mkdir -p dati_lente log catene && cp $L/dati_lente/*.npz dati_lente/
python verifica.py lensing_dati/KiDS_Legacy_cosmic_shear_data_release/chains_and_config_files/cosebis/output_nautilus_cosebis_Fiducial.txt 2>&1 | tail -2
python prepara_yaml.py kids lcdm w0wa ivac
for m in ivac lcdm w0wa; do
  setsid nohup mpirun -n 2 --bind-to none cobaya-run -f ${m}_kids.yaml > log/${m}_kids.log 2>&1 < /dev/null &
  echo "$m: best-fit search with KiDS started (log/${m}_kids.log)"
done

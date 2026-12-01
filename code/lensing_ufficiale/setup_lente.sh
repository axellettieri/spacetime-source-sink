#!/bin/bash
# Weak-lensing step on ai-one. Run from anywhere:  bash ~/calcoli_finali/lente_ai_one/setup_lente.sh
#  1. applies the HMcode fixes to the modified CLASS (ivac vacuum invisible to HMcode, CDM today in halos,
#     true growth history) and rebuilds classy, if not done yet
#  2. copies the shear likelihoods and data next to the other run files
#  3. checks both modules against the official chains (KiDS: chi2 ~127.2 vs 127.3; DES: ours ~ official, 8 points)
#  4. writes <model>_both.yaml and starts the three best-fit searches (Planck + ACT + DESI + Pantheon+ + KiDS + DES)
set -e
Q=~/calcoli_finali; L=$Q/lente_ai_one
source ~/cosmo-venv/bin/activate
export COBAYA_PACKAGES_PATH=~/cosmo-packages OMP_NUM_THREADS=1
pkill -f "_kids.yaml" 2>/dev/null && echo "stopped the previous KiDS-only runs" || true
cd ~/class_ivac
if git apply --check "$L/hmcode_ivac.patch" 2>/dev/null; then
  git apply "$L/hmcode_ivac.patch"; make -j8 class > /dev/null 2>&1 && pip install -q . && echo "HMcode fix applied, classy rebuilt"
else
  echo "HMcode fix already present"
fi
cd $Q
cp $L/ivac_theory.py $L/shear_like.py $L/legendre_csl.py $L/prepara_yaml.py $L/verifica.py $L/verifica_des.py .
mkdir -p dati_lente log catene && cp $L/dati_lente/*.npz dati_lente/
python verifica.py lensing_dati/KiDS_Legacy_cosmic_shear_data_release/chains_and_config_files/cosebis/output_nautilus_cosebis_Fiducial.txt 2>&1 | tail -1
python verifica_des.py lensing_dati/shear_nla_wolensbin2_lcdm_DV0723_R0723.txt 4 2>&1 | grep chi2
python prepara_yaml.py both lcdm w0wa ivac
for m in ivac lcdm w0wa; do
  setsid nohup mpirun -n 2 --bind-to none cobaya-run -f ${m}_both.yaml > log/${m}_both.log 2>&1 < /dev/null &
  echo "$m: best-fit search with KiDS + DES started (log/${m}_both.log)"
done

#!/bin/bash
# Installs everything needed for the final chains on a Linux machine (tested target: ai-one, Ubuntu).
# - Python environment in ~/cosmo-venv
# - CLASS v3.4.3 with the source-sink patch (../class_ivac.patch, including the HMcode fixes), Python wrapper 'classy'
# - cobaya, MPI, ACT DR6 lensing likelihood, data (about 1.5 GB) in ~/cosmo-packages
set -e
QUI="$(cd "$(dirname "$0")" && pwd)"
PATCH="$QUI/../class_ivac.patch"   # the up-to-date patch (source-sink exchange + HMcode fixes)
echo "== system packages (asks for the sudo password) =="
sudo apt-get update -qq
sudo apt-get install -y -qq build-essential gfortran git python3-venv python3-dev openmpi-bin libopenmpi-dev
echo "== Python environment =="
[ -d ~/cosmo-venv ] || python3 -m venv ~/cosmo-venv
source ~/cosmo-venv/bin/activate
pip install -q --upgrade pip wheel setuptools
pip install -q "numpy<2.4" scipy cython mpi4py cobaya act_dr6_lenslike py-bobyqa getdist pyyaml
echo "== CLASS v3.4.3 + source-sink patch =="
if [ ! -d ~/class_ivac ]; then
  git clone -q --branch v3.4.3 --depth 1 https://github.com/lesgourg/class_public.git ~/class_ivac
  (cd ~/class_ivac && git apply "$PATCH")
fi
cd ~/class_ivac && make -j8 class > /dev/null && pip install -q . && cd "$QUI"
python -c "import classy; print('classy OK', classy.__file__)"
echo "== likelihoods and data =="
export COBAYA_PACKAGES_PATH=~/cosmo-packages
cobaya-install planck_2018_lowl.TT planck_2018_lowl.EE_sroll2 planck_NPIPE_highl_CamSpec.TTTEEE \
  act_dr6_lenslike.ACTDR6LensLike bao.desi_dr2.desi_bao_all sn.pantheonplus sn.union3 sn.desdovekie sn.desy5 -p ~/cosmo-packages --skip-global
echo "== quick test: one full evaluation per model =="
python prova.py
echo "== installation complete =="

#!/bin/bash
# Final run with the stellar clock (protocollo_stellare.md) on a machine that is not ours: everything lives in the
# folder of this script (e.g. ~/ivac). No sudo, no system packages, no change to ~/.bashrc or other settings: the
# variables below hold only while this script runs, and every cache is kept inside the folder.
#   bash ~/ivac/ivac.sh installa          Python 3.14, the packages of ai-one, CLASS v3.4.3 with the patch (~15 min, internet)
#   bash ~/ivac/ivac.sh prova             checks: the published minima must be reproduced; prints the expected duration
#   bash ~/ivac/ivac.sh lancia [stadi]    checks (once), then starts in background; stadi: nl,pp,sn (default: all)
#   bash ~/ivac/ivac.sh stato             progress
#   bash ~/ivac/ivac.sh ferma             stops everything; 'lancia' again resumes (each search from its best point)
#   bash ~/ivac/ivac.sh riassunto         comparison tables (written at the end anyway, with risultati_stellare.tgz)
#   bash ~/ivac/ivac.sh verifica          lists what this work may have left outside the folder
# Runs at a time and threads per run: STELLARE_PARALLEL=nl=4x4,pp=5x5,sn=12x2 (default here). Removing everything: rm -rf ~/ivac
# Expected in the folder: calcoli_finali/ and cosmo-packages/ (copied from ai-one), requisiti_ai_one.txt,
# lancia_stellare.py (if newer than the repository's), this script.
B="$(cd "$(dirname "$0")" && pwd)"
Q=$B/calcoli_finali
REPO=https://github.com/axellettieri/spacetime-source-sink.git
export PATH="$B/bin:$B/venv/bin:$PATH" VIRTUAL_ENV=$B/venv
export UV_CACHE_DIR=$B/cache/uv UV_PYTHON_INSTALL_DIR=$B/python UV_PYTHON_BIN_DIR=$B/python/bin \
       UV_TOOL_DIR=$B/cache/uv-tools UV_TOOL_BIN_DIR=$B/cache/uv-tools/bin UV_NO_MODIFY_PATH=1 \
       XDG_CACHE_HOME=$B/cache XDG_CONFIG_HOME=$B/cache/config XDG_DATA_HOME=$B/cache/data \
       XDG_STATE_HOME=$B/cache/state PIP_CACHE_DIR=$B/cache/pip MPLCONFIGDIR=$B/cache/mpl \
       COBAYA_PACKAGES_PATH=$B/cosmo-packages PYTHONNOUSERSITE=1
export STELLARE_PARALLEL=${STELLARE_PARALLEL:-nl=4x4,pp=5x5,sn=12x2}
mkdir -p $B/bin $B/cache

copy_run_files() {
  cd $Q || exit 1
  mkdir -p log catene
  ( cd $B/repo && git pull -q --ff-only ) || echo "(repository not updated: using the copy already there)"
  cp $B/repo/code/lensing_ufficiale/cerca_minimo.py $B/repo/code/lensing_ufficiale/prova_stellare.py \
     $B/repo/code/lensing_ufficiale/lancia_stellare.py $B/repo/code/cobaya/clock_stellare.dat . || exit 1
  [ -f $B/lancia_stellare.py ] && cp $B/lancia_stellare.py .
  python -c "import cobaya.likelihoods.sn.union3, cobaya.likelihoods.sn.desdovekie, cobaya.likelihoods.sn.desy5" \
    || { echo "supernova likelihoods missing in this cobaya: nothing was started"; exit 1; }
}

running() { [ -f $Q/log/stellare.pid ] && kill -0 "$(cat $Q/log/stellare.pid)" 2>/dev/null; }

case "$1" in
installa)
  set -e
  [ -d $Q ] && [ -d $B/cosmo-packages/data ] || { echo "calcoli_finali/ or cosmo-packages/ missing in $B"; exit 1; }
  echo "== uv (one file, in $B/bin) =="
  [ -x $B/bin/uv ] || curl -LsSf https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-unknown-linux-gnu.tar.gz \
    | tar xz -C $B/bin --strip-components=1
  echo "== Python 3.14 and packages (versions of ai-one) =="
  [ -x $B/venv/bin/python ] || uv venv -q --python 3.14 --managed-python $B/venv
  grep -viE '^(classy|mpi4py)[=@ ]|^-e |@ file:' $B/requisiti_ai_one.txt > $B/cache/requisiti.txt
  uv pip install -q --python $B/venv/bin/python -r $B/cache/requisiti.txt setuptools wheel
  echo "== repository and CLASS v3.4.3 with the source-sink patch =="
  [ -d $B/repo ] || git clone -q $REPO $B/repo
  if [ ! -d $B/class_ivac ]; then
    git clone -q --branch v3.4.3 --depth 1 https://github.com/lesgourg/class_public.git $B/class_ivac
    (cd $B/class_ivac && git apply $B/repo/code/class_ivac.patch)
  fi
  (cd $B/class_ivac && make -j 16 class > $B/cache/make_class.log 2>&1 \
     && uv pip install -q --python $B/venv/bin/python --no-build-isolation .)
  echo "== paths of ai-one in the copied files =="
  grep -rlIZ /home/axel $Q 2>/dev/null | xargs -0 -r sed -i "s#/home/axel/calcoli_finali#$Q#g; s#/home/axel/cosmo-packages#$B/cosmo-packages#g"
  n=$(grep -rlI /home/axel $Q 2>/dev/null | grep -v '^.*/log/' | wc -l)
  echo "files still naming /home/axel (outside log/): $n"
  python -c "import sys, numpy, cobaya, classy, pybobyqa; print('python', sys.version.split()[0], '| numpy', numpy.__version__, '| cobaya', cobaya.__version__, '| classy', classy.__file__)"
  echo "== installation complete: next  bash $B/ivac.sh prova =="
  ;;
prova)
  running && { echo "the run is going: checks not repeated"; exit 1; }
  copy_run_files
  python lancia_stellare.py prova 2>&1 | tee log/stellare_prova.log
  [ ${PIPESTATUS[0]} = 0 ] && touch log/stellare_prova.ok || { rm -f log/stellare_prova.ok; echo "checks FAILED"; exit 1; }
  ;;
lancia)
  running && { echo "already running: bash $B/ivac.sh stato"; exit 1; }
  copy_run_files
  if [ ! -f log/stellare_prova.ok ]; then
    python lancia_stellare.py prova 2>&1 | tee log/stellare_prova.log
    [ ${PIPESTATUS[0]} = 0 ] && touch log/stellare_prova.ok || { echo "checks FAILED: nothing was started"; exit 1; }
  fi
  [ -n "$2" ] && export STELLARE_STAGES=$2
  setsid nohup python lancia_stellare.py run >> log/stellare.out 2>&1 < /dev/null &
  echo $! > log/stellare.pid
  echo "started in background (stages: ${STELLARE_STAGES:-nl,pp,sn}; $STELLARE_PARALLEL); progress: bash $B/ivac.sh stato"
  ;;
stato|riassunto)
  cd $Q || exit 1
  running && echo "RUNNING (pid $(cat log/stellare.pid))" || echo "NOT RUNNING"
  python lancia_stellare.py $1
  ;;
ferma)
  if running; then
    p=$(cat $Q/log/stellare.pid)
    kill -TERM -- -"$(ps -o pgid= -p $p | tr -d ' ')" 2>/dev/null
    sleep 10; pgrep -f "$B/venv/bin/python" > /dev/null && pkill -KILL -f "$B/venv/bin/python"
    echo "$(date '+%d/%m %H:%M')  stopped by hand" >> $Q/log/stellare.log
    echo "stopped; to resume: bash $B/ivac.sh lancia"
  else
    echo "not running"
  fi
  ;;
verifica)
  echo "Left outside $B by this work (nothing listed = clean):"
  for f in ~/.cache/uv ~/.local/share/uv ~/.local/bin/uv ~/.local/bin/python3.14 ~/.config/cobaya ~/.cache/pip \
           ~/.cache/matplotlib ~/.config/matplotlib ~/class_ivac ~/cosmo-venv ~/cosmo-packages; do
    [ -e "$f" ] && echo "  $f"
  done
  grep -l ivac ~/.bashrc ~/.profile 2>/dev/null | sed 's/^/  mentions ivac: /'
  echo "The ssh key added for WIN-ONE is the last line of ~/.ssh/authorized_keys (remove it at the end if you wish)."
  ;;
*)
  sed -n '2,12p' "$0"
  ;;
esac

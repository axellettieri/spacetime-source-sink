#!/bin/bash
# N-body correction of the non-linear spectrum for the stellar clock, on a machine with GPUs (nexus: 4 x V100),
# then the best fits of the stellar clock with that correction (stage nb of lancia_stellare.py, on the CPUs).
# Same method as lancia_nbody.sh for the emergent clock: paired LCDM / source-sink simulations, 512^3 particles,
# 640^3 mesh, boxes of 1000 and 250 Mpc, seeds 1 and 2, 300 steps; here from the best fits with weak lensing of the
# run of 21 December 2026 (lcdm_pp, ivacst_pp). Everything stays in the folder of this script (see ivac.sh).
# The simulations use nbody_ivac_v2.py, which fits in the memory of one GPU (about 11 of 16 GB) and never uses
# unified memory: the first attempt, with nbody_ivac.py and MANAGED=1, filled the system memory (that mode never
# released its cached blocks; see nbody_ivac_v2.py) and ended in a kernel panic of the machine (22 December 2026).
#   bash ~/ivac/nbody_stellare.sh installa   CuPy in ~/ivac/venv_gpu (versions of ai-one) and a test on one GPU
#   bash ~/ivac/nbody_stellare.sh prova      before the first run (10 minutes, one GPU): small simulations with the
#                                            two versions of the code must give the same spectra; then 3 steps at
#                                            full size, to read the memory really used
#   bash ~/ivac/nbody_stellare.sh lancia     stops llama (it holds the GPU memory), then in background: tables,
#                                            8 simulations, analysis, llama restarted, stage nb (4 best-fit
#                                            searches, unless the chains are running). Asks the sudo password only
#                                            at the start, and only if docker needs it.
#   bash ~/ivac/nbody_stellare.sh stato      progress
#   bash ~/ivac/nbody_stellare.sh llama      restarts the llama containers stopped by 'lancia' or 'prova'
#   bash ~/ivac/nbody_stellare.sh ferma      stops the simulations (finished ones are kept) and restarts llama
# Simulations at a time: NBODY_GPUS=1 (default: one, on GPU 0; up to 4, one per GPU, each about 3 GB of system memory).
# Launching again resumes: finished simulations and searches are not repeated.
B="$(cd "$(dirname "$0")" && pwd)"
Q=$B/calcoli_finali; N=$Q/nbody_st
export PATH="$B/bin:$B/venv/bin:$PATH" VIRTUAL_ENV=$B/venv
export UV_CACHE_DIR=$B/cache/uv UV_PYTHON_INSTALL_DIR=$B/python UV_PYTHON_BIN_DIR=$B/python/bin \
       UV_TOOL_DIR=$B/cache/uv-tools UV_TOOL_BIN_DIR=$B/cache/uv-tools/bin UV_NO_MODIFY_PATH=1 \
       XDG_CACHE_HOME=$B/cache XDG_CONFIG_HOME=$B/cache/config XDG_DATA_HOME=$B/cache/data \
       XDG_STATE_HOME=$B/cache/state PIP_CACHE_DIR=$B/cache/pip MPLCONFIGDIR=$B/cache/mpl \
       CUPY_CACHE_DIR=$B/cache/cupy CUDA_CACHE_PATH=$B/cache/nv COBAYA_PACKAGES_PATH=$B/cosmo-packages PYTHONNOUSERSITE=1
G=$B/venv_gpu/bin/python
SIM=nbody_ivac_v2.py
JOBS="lcdm:1000:1 ivac:1000:1 lcdm:1000:2 ivac:1000:2 lcdm:250:1 ivac:250:1 lcdm:250:2 ivac:250:2"
W=${NBODY_GPUS:-1}                                   # simulations at a time, one per GPU (GPU 0, 1, ...)
NP=${NBODY_NP:-512}; NG=${NBODY_NG:-640}; STEPS=${NBODY_STEPS:-300}      # other values: tests of this script only

say() { echo "$(date '+%d/%m %H:%M')  $*"; }
gpu_libs() {        # CUDA libraries installed as Python packages in venv_gpu (no CUDA toolkit on the machine)
  local d; for d in $B/venv_gpu/lib/python3*/site-packages/nvidia/*/lib; do LD_LIBRARY_PATH="$d:$LD_LIBRARY_PATH"; done
  export LD_LIBRARY_PATH
}
docker_cmd() { docker info > /dev/null 2>&1 && echo docker || echo "sudo docker"; }
running() { pgrep -f "nbody_stellare.sh _catena" > /dev/null; }
copy_code() {       # the scripts of the repository; a copy next to this script wins
  ( cd $B/repo && git pull -q --ff-only ) || echo "(repository not updated: using the copy already there)"
  local f; for f in nbody_ivac.py nbody_ivac_v2.py prova_nbody_v2.py analizza_nbody.py prepara_nbody_stellare.py; do
    if [ -f $B/$f ]; then cp $B/$f $Q/; else cp $B/repo/code/nbody/$f $Q/; fi || return 1
  done
}
llama_stop() {      # stops the containers that run a llama server (found by their processes, whatever their names)
  local D C id; D=$(docker_cmd)
  [ "$D" = docker ] || sudo -v || return 1
  C=$(for id in $($D ps -q); do $D top $id 2>/dev/null | grep -q llama && $D inspect -f '{{.Name}}' $id | tr -d /; done)
  [ -z "$C" ] && return 0
  echo "$C" >> $N/llama_fermati.txt
  $D stop $C > /dev/null && echo "stopped: $(echo $C)"
}
llama_start() {     # restarts them; 'auto' (from the background): only if docker needs no password
  [ -s $N/llama_fermati.txt ] || return 0
  local D; D=$(docker_cmd)
  if [ "$1" = auto ] && [ "$D" != docker ]; then
    say "LLAMA IS STILL STOPPED (docker needs the password): bash $B/nbody_stellare.sh llama"; return 0
  fi
  $D start $(sort -u $N/llama_fermati.txt) > /dev/null && rm -f $N/llama_fermati.txt && say "llama restarted" \
    || say "llama NOT restarted: bash $B/nbody_stellare.sh llama"
  return 0
}
gpus_free() {       # the GPUs to be used must be empty: prints the largest memory in use (MiB) and fails above 2000
  local used; used=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -n $1 | sort -n | tail -1)
  [ -n "$used" ] && [ "$used" -lt 2000 ] && return 0
  echo "a GPU to be used still has ${used:-?} MiB in use (nvidia-smi shows by whom): nothing was started"; return 1
}

case "$1" in
installa)
  set -e
  v=$(grep -oE '[0-9]+\.[0-9]+' $B/python_gpu_ai_one.txt 2>/dev/null | head -1); v=${v:-3.12}
  pins=$(grep -iE '^(numpy|cupy-cuda[0-9a-z]*|fastrlock)==' $B/requisiti_gpu_ai_one.txt 2>/dev/null \
         | sed 's/^cupy-cuda11x/cupy-cuda12x/' | tr '\n' ' ')     # CUDA 12 libraries below
  echo "== Python $v and CuPy (from ai-one: ${pins:-not found, using cupy-cuda12x<14}) =="
  [ -x $G ] || uv venv -q --python $v --managed-python $B/venv_gpu
  uv pip install -q --python $G ${pins:-"cupy-cuda12x<14" numpy} \
     nvidia-cuda-runtime-cu12 nvidia-cuda-nvrtc-cu12 nvidia-cufft-cu12 nvidia-curand-cu12
  gpu_libs
  CUDA_VISIBLE_DEVICES=0 $G -c "
import cupy as cp
from cupyx import scatter_add
a = cp.zeros(4); scatter_add(a, cp.array([1, 1]), cp.array([1., 2.]))
f = cp.fft.rfftn(cp.random.random((64, 64, 64), dtype=cp.float32))
print('GPU test ok:', cp.cuda.runtime.getDeviceProperties(0)['name'].decode(), '| CuPy', cp.__version__,
      '| scatter_add', float(a[1]), '| FFT', f.shape)"
  ;;
prova)
  [ -x $G ] || { echo "GPU environment missing: bash $B/nbody_stellare.sh installa"; exit 1; }
  running && { echo "the simulations are running: test not started"; exit 1; }
  mkdir -p $N/prova
  copy_code || exit 1
  [ -f $N/tables_ivac.npz ] || ( cd $Q && python prepara_nbody_stellare.py ) || exit 1
  llama_stop || exit 1
  [ "$(docker_cmd)" = docker ] || { ( while sleep 200; do sudo -n -v 2> /dev/null || break; done ) & KEEP=$!; }
  trap 'llama_start; [ -n "$KEEP" ] && kill $KEEP 2> /dev/null' EXIT      # the password is not asked again at the end
  sleep 5; gpus_free 1 || exit 1
  gpu_libs; cd $N/prova
  T=$B/repo/code/nbody/risultati/tables_ivac.npz     # tables of the emergent clock: any table serves this comparison
  o="--np 64 --ng 80 --L 250 --steps 60 --seed 1"
  echo "== 1. small simulations on GPU 0: the two versions of the code must give the same power spectra =="
  CUDA_VISIBLE_DEVICES=0 $G $Q/nbody_ivac.py $T v1 $o > v1.log 2>&1 || { tail -n 5 v1.log; echo "version 1 FAILED"; exit 1; }
  CUDA_VISIBLE_DEVICES=0 $G $Q/$SIM $T v2 $o > v2.log 2>&1 || { tail -n 5 v2.log; echo "version 2 FAILED"; exit 1; }
  $G $Q/prova_nbody_v2.py confronta v1.npz v2.npz 1e-3 || { echo "test FAILED: do not launch"; exit 1; }
  echo "== 2. version 2 at full size, 3 steps: time and memory (system memory is not used) =="
  CUDA_VISIBLE_DEVICES=0 $G $Q/$SIM $N/tables_ivac.npz mem --np $NP --ng $NG --L 1000 --steps $STEPS --seed 1 --memory 3 \
    > mem.log 2>&1 || { tail -n 5 mem.log; echo "memory test FAILED: do not launch"; exit 1; }
  grep -E "GPU memory|memory test" mem.log
  echo "test passed: bash $B/nbody_stellare.sh lancia"
  ;;
lancia)
  [ -x $G ] || { echo "GPU environment missing: bash $B/nbody_stellare.sh installa"; exit 1; }
  running && { echo "already running: bash $B/nbody_stellare.sh stato"; exit 1; }
  mkdir -p $N
  llama_stop || exit 1
  sleep 5; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
  gpus_free $W || { llama_start; exit 1; }
  setsid nohup bash $B/nbody_stellare.sh _catena >> $N/catena.log 2>&1 < /dev/null &
  echo "started in background ($W at a time); progress: bash $B/nbody_stellare.sh stato"
  ;;
_catena)
  set -e
  trap 'llama_start auto' EXIT                       # however this ends, llama comes back (if docker lets us)
  say "started"
  copy_code
  cd $Q
  [ -f $N/tables_ivac.npz ] || { python prepara_nbody_stellare.py; say "tables written"; }
  gpu_libs
  for g in $(seq 0 $((W - 1))); do
    ( for j in $(echo $JOBS | tr ' ' '\n' | awk -v g=$g -v w=$W '(NR - 1) % w == g'); do
        IFS=: read m L s <<< "$j"; f=sim_${m}_L${L}_s${s}
        [ -f $N/$f.npz ] && continue
        free=$(awk '/MemAvailable/ {print int($2 / 1048576)}' /proc/meminfo)
        [ "$free" -ge ${NBODY_MIN_GB:-8} ] || { say "$f NOT started: only $free GB of system memory free"; break; }
        # if the system runs out of memory all the same, ours is the first process to go (oom_score_adj)
        cd $N && ( echo 1000 > /proc/self/oom_score_adj || true; CUDA_VISIBLE_DEVICES=$g exec $G $Q/$SIM tables_$m.npz $f \
                     --np $NP --ng $NG --L $L --steps $STEPS --seed $s ) > log_$f.txt 2>&1 \
          && say "$f done (GPU $g)" \
          || { say "$f FAILED (GPU $g): see nbody_st/log_$f.txt; nothing else is started on this GPU"; break; }
      done ) &
  done
  wait
  llama_start auto
  n=$(ls $N/sim_*_L*_s*.npz 2>/dev/null | wc -l)
  [ $n = 8 ] || { say "only $n of 8 simulations: stopped here (relaunch to retry the missing ones)"; exit 1; }
  cd $N && python $Q/analizza_nbody.py > /dev/null && python - << 'EOF'
import numpy as np
old, new = np.load('../nbody/correzione_nbody.npz'), np.load('correzione_nbody.npz')
lines = ['N-body correction C(k, z) applied to HMcode: emergent clock (old) and stellar clock (new)', '',
         '   z     k [1/Mpc]   emergent   stellar']
for z in (0.0, 0.5, 1.0, 2.0):
    for k in (0.1, 0.5, 1.0, 2.0):
        c = [np.interp(np.log(k), np.log(t['k_z%.2f' % z]), t['C_z%.2f' % z]) for t in (old, new)]
        lines.append('  %4.2f    %5.2f      %6.3f    %6.3f' % (z, k, c[0], c[1]))
open('confronto_correzioni.txt', 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
EOF
  say "correction written: nbody_st/correzione_nbody.npz (comparison in nbody_st/confronto_correzioni.txt)"
  if [ -f $Q/log/catena.pid ] && kill -0 "$(cat $Q/log/catena.pid)" 2>/dev/null; then
    say "the chains are running: stage nb NOT started (when they have stopped: bash $B/ivac.sh lancia nb)"
  else
    bash $B/ivac.sh lancia nb && say "stage nb started (bash $B/ivac.sh stato)"
  fi
  ;;
stato)
  running && echo "SIMULATIONS RUNNING" || echo "simulations not running"
  [ -s $N/llama_fermati.txt ] && echo "LLAMA IS STOPPED ($(sort -u $N/llama_fermati.txt | tr '\n' ' ')): bash $B/nbody_stellare.sh llama restarts it"
  [ -f $N/catena.log ] && tail -n 12 $N/catena.log
  for f in $N/log_sim_*.txt; do [ -f "$f" ] && echo "$(basename $f .txt): $(tail -n 1 $f | cut -c1-110)"; done
  nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader 2>/dev/null
  [ -f $Q/log/stellare.log ] && grep -q ivacstn $Q/log/stellare.log && bash $B/ivac.sh stato | grep -E "ivacstn|stage nb|RUNNING"
  ;;
ferma)
  pkill -f "nbody_stellare.sh [_]catena"; pkill -f "nbody_[i]vac(_v2)?.py"; sleep 3
  pgrep -f "nbody_[i]vac(_v2)?.py" > /dev/null && pkill -KILL -f "nbody_[i]vac(_v2)?.py"; echo "simulations stopped"
  llama_start
  ;;
llama)
  llama_start; [ -s $N/llama_fermati.txt ] && echo "llama NOT restarted" || true
  ;;
*)
  sed -n '2,22p' "$0"
  ;;
esac

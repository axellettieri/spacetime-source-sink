#!/bin/bash
# N-body correction of the non-linear spectrum for the stellar clock, on a machine with GPUs (nexus: 4 x V100),
# then the best fits of the stellar clock with that correction (stage nb of lancia_stellare.py, on the CPUs).
# Same method as lancia_nbody.sh for the emergent clock: paired LCDM / source-sink simulations, 512^3 particles,
# 640^3 mesh, boxes of 1000 and 250 Mpc, seeds 1 and 2, 300 steps; here from the best fits with weak lensing of the
# run of 21 December 2026 (lcdm_pp, ivacst_pp). Everything stays in the folder of this script (see ivac.sh).
#   bash ~/ivac/nbody_stellare.sh installa   CuPy in ~/ivac/venv_gpu (versions of ai-one) and a test on one GPU
#   bash ~/ivac/nbody_stellare.sh lancia     stops llama (it holds the GPU memory), then in background: tables,
#                                            8 simulations (one per GPU, two rounds), analysis, llama restarted,
#                                            stage nb (4 best-fit searches). Asks the sudo password only at the start,
#                                            and only if docker needs it.
#   bash ~/ivac/nbody_stellare.sh stato      progress
#   bash ~/ivac/nbody_stellare.sh llama      restarts the llama containers stopped by 'lancia'
#   bash ~/ivac/nbody_stellare.sh ferma      stops the simulations (finished ones are kept)
# Simulations at a time: NBODY_GPUS=2 (default; each simulation also uses about 10 GB of system memory).
# Launching again resumes: finished simulations and searches are not repeated.
B="$(cd "$(dirname "$0")" && pwd)"
Q=$B/calcoli_finali; N=$Q/nbody_st
export PATH="$B/bin:$B/venv/bin:$PATH" VIRTUAL_ENV=$B/venv
export UV_CACHE_DIR=$B/cache/uv UV_PYTHON_INSTALL_DIR=$B/python UV_PYTHON_BIN_DIR=$B/python/bin \
       UV_TOOL_DIR=$B/cache/uv-tools UV_TOOL_BIN_DIR=$B/cache/uv-tools/bin UV_NO_MODIFY_PATH=1 \
       XDG_CACHE_HOME=$B/cache XDG_CONFIG_HOME=$B/cache/config XDG_DATA_HOME=$B/cache/data \
       XDG_STATE_HOME=$B/cache/state PIP_CACHE_DIR=$B/cache/pip MPLCONFIGDIR=$B/cache/mpl \
       CUPY_CACHE_DIR=$B/cache/cupy COBAYA_PACKAGES_PATH=$B/cosmo-packages PYTHONNOUSERSITE=1
G=$B/venv_gpu/bin/python
JOBS="lcdm:1000:1 ivac:1000:1 lcdm:1000:2 ivac:1000:2 lcdm:250:1 ivac:250:1 lcdm:250:2 ivac:250:2"

gpu_libs() {        # CUDA libraries installed as Python packages in venv_gpu (no CUDA toolkit on the machine)
  local d; for d in $B/venv_gpu/lib/python3*/site-packages/nvidia/*/lib; do LD_LIBRARY_PATH="$d:$LD_LIBRARY_PATH"; done
  export LD_LIBRARY_PATH
}
docker_cmd() { docker info > /dev/null 2>&1 && echo docker || echo "sudo docker"; }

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
lancia)
  [ -x $G ] || { echo "GPU environment missing: bash $B/nbody_stellare.sh installa"; exit 1; }
  if pgrep -f "nbody_stellare.sh _catena" > /dev/null; then echo "already running: bash $B/nbody_stellare.sh stato"; exit 1; fi
  mkdir -p $N
  D=$(docker_cmd)
  [ "$D" = docker ] || sudo -v || exit 1
  # the containers that run a llama server (found by their processes, whatever their names)
  C=$(for id in $($D ps -q); do $D top $id 2>/dev/null | grep -q llama && $D inspect -f '{{.Name}}' $id | tr -d /; done)
  if [ -n "$C" ]; then echo "$C" >> $N/llama_fermati.txt; $D stop $C > /dev/null && echo "stopped: $C"; fi
  sleep 5; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
  used=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | sort -n | tail -1)
  [ "$used" -lt 2000 ] || { echo "a GPU still has $used MiB in use: nothing was started (nvidia-smi shows by whom)"; exit 1; }
  setsid nohup bash $B/nbody_stellare.sh _catena >> $N/catena.log 2>&1 < /dev/null &
  echo "started in background; progress: bash $B/nbody_stellare.sh stato"
  ;;
_catena)
  set -e
  say() { echo "$(date '+%d/%m %H:%M')  $*"; }
  say "started"
  cd $B/repo && git pull -q --ff-only || say "(repository not updated)"
  for f in nbody_ivac.py analizza_nbody.py prepara_nbody_stellare.py; do      # a copy in the folder wins
    if [ -f $B/$f ]; then cp $B/$f $Q/; else cp $B/repo/code/nbody/$f $Q/; fi
  done
  cd $Q
  [ -f $N/tables_ivac.npz ] || { python prepara_nbody_stellare.py; say "tables written"; }
  gpu_libs
  W=${NBODY_GPUS:-2}           # simulations at a time: each needs more than the 16 GB of a V100, the rest goes to the
                               # system memory (61 GB), so 4 at once fill it; 2 at once leave room
  for g in $(seq 0 $((W - 1))); do
    ( for j in $(echo $JOBS | tr ' ' '\n' | awk -v g=$g -v w=$W '(NR - 1) % w == g'); do
        IFS=: read m L s <<< "$j"; f=sim_${m}_L${L}_s${s}
        [ -f $N/$f.npz ] && continue
        cd $N && CUDA_VISIBLE_DEVICES=$g MANAGED=1 $G $Q/nbody_ivac.py tables_$m.npz $f \
          --np 512 --ng 640 --L $L --steps 300 --seed $s > log_$f.txt 2>&1 \
          && echo "$(date '+%d/%m %H:%M')  $f done (GPU $g)" || echo "$(date '+%d/%m %H:%M')  $f FAILED (GPU $g): see nbody_st/log_$f.txt"
      done ) &
  done
  wait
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
  if [ "$(docker_cmd)" = docker ] && [ -f $N/llama_fermati.txt ]; then
    docker start $(sort -u $N/llama_fermati.txt) > /dev/null && say "llama restarted" && rm $N/llama_fermati.txt
  else
    say "llama NOT restarted (docker needs sudo): bash $B/nbody_stellare.sh llama"
  fi
  bash $B/ivac.sh lancia nb && say "stage nb started (bash $B/ivac.sh stato)"
  ;;
stato)
  pgrep -f "nbody_stellare.sh _catena" > /dev/null && echo "SIMULATIONS RUNNING" || echo "simulations not running"
  [ -f $N/catena.log ] && tail -n 12 $N/catena.log
  for f in $N/log_sim_*.txt; do [ -f "$f" ] && echo "$(basename $f .txt): $(tail -n 1 $f | cut -c1-110)"; done
  nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader 2>/dev/null
  [ -f $Q/log/stellare.log ] && grep -q ivacstn $Q/log/stellare.log && bash $B/ivac.sh stato | grep -E "ivacstn|stage nb|RUNNING"
  ;;
ferma)
  pkill -f "nbody_stellare.sh [_]catena"; pkill -f "nbody_[i]vac.py"; sleep 3
  pgrep -f "nbody_[i]vac.py" > /dev/null && pkill -KILL -f "nbody_[i]vac.py"; echo "simulations stopped"
  ;;
llama)
  D=$(docker_cmd)
  [ -f $N/llama_fermati.txt ] && $D start $(sort -u $N/llama_fermati.txt) && rm $N/llama_fermati.txt && echo "llama restarted"
  ;;
*)
  sed -n '2,15p' "$0"
  ;;
esac

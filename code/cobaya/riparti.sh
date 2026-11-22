#!/bin/bash
# Stops the chains, keeps the old ones aside (in vecchie/), and restarts them with the new settings
# (starting proposal covmat + earlier learning). Use only when the settings change.
QUI="$(cd "$(dirname "$0")" && pwd)"; cd "$QUI"
pkill -f "cobaya-run -r" ; sleep 10; pkill -9 -f "cobaya-run -r" 2>/dev/null; pkill -f "mpirun -n 4" 2>/dev/null; sleep 2
d=vecchie/$(date +%Y%m%d_%H%M); mkdir -p $d; mv catene log $d/ 2>/dev/null; echo "old chains moved to $d"
bash lancia.sh

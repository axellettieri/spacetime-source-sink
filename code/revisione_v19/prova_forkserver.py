"""Review of v1.9, check 6: quick_calibrato.py under the multiprocessing start method 'forkserver'.

From Python 3.14 the default start method on Linux is 'forkserver' instead of 'fork' (3.14 is the version installed
by ivac.sh on nexus). quick_calibrato.py sets the calibrated acoustic scale in the imported script and then runs its
pool of processes: with 'fork' the workers inherit the calibrated target; with 'forkserver' they import the script
again and fit with the PUBLISHED target, while the main process prints the calibration message. This script starts
quick_calibrato.py with 'forkserver' set, as Python 3.14 does by default, to show the effect (before the fix of
22 December 2026) and that the fix (the start method forced to 'fork' inside quick_calibrato.py) holds.

Usage: python prova_forkserver.py ../revisione_v18/quick_calibrato.py ../revisione_v18/quick.py <data folder> <out.json>
then compare <out.json> with ../revisione_v18/risultati_calibrazione/quick_cal.json and quick_pub.json.
Result of 22 December 2026 (Python 3.13, 36 fits; largest difference of chi2 from the stored results):
  before the fix, start method fork (default up to 3.13):  calibrated 0.0000   published 4.3605   -> right
  before the fix, forkserver:                              calibrated 4.3605   published 0.0000   -> NOT calibrated
  after the fix, forkserver:                               calibrated 0.0000   published 4.3605   -> right"""
import multiprocessing as mp, runpy, sys

if __name__ == '__main__':
    mp.set_start_method('forkserver')
    script = sys.argv[1]
    sys.argv = sys.argv[1:]
    runpy.run_path(script, run_name='__main__')

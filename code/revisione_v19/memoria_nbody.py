"""Review of v1.9, check 5: memory of the arrays of nbody_ivac.py and nbody_ivac_v2.py, stage by stage.

Both versions are run on the CPU at 128^3 particles and 160^3 cells (1/64 of the production size) with Python's
tracemalloc, which follows NumPy's allocations, and blocks of particles in the same proportion as in production
(1/8 of the particles for version 1, 1/16 for version 2). The table gives the peak of each stage and the same
stages from the array-by-array budget (docstring of nbody_ivac_v2.py). On the CPU the transform (NumPy) needs about
six real grids of temporary space, which says nothing about the GPU (cuFFT's work area must be measured there with
--memory); everything else is the same code on the GPU.

Usage: python memoria_nbody.py      (about 3 minutes)"""
import os, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
NB = os.path.join(HERE, '..', 'nbody')
WRAP = r'''
import sys, tracemalloc
tracemalloc.start()
script = sys.argv[1]; sys.argv = sys.argv[1:]
src = open(script).read()
hook = """
import tracemalloc as _tm
_pk = {}
print('STAGE after the initial conditions %.0f' % (_tm.get_traced_memory()[0] / 1e6))
def _wrap(name):
    f = globals()[name]
    def g(*a, **k):
        _tm.reset_peak(); r = f(*a, **k); _pk[name] = max(_pk.get(name, 0), _tm.get_traced_memory()[1]); return r
    globals()[name] = g
for _n in ('force_and_kick', 'accel', 'drift', 'exchange', 'power'):
    if _n in globals(): _wrap(_n)
import atexit as _ae
_ae.register(lambda: [print('STAGE %s %.0f' % (k, v / 1e6)) for k, v in _pk.items()])
"""
key = "alist = np.geomspace(a_ini, 1.0, A.steps + 1)"
assert src.count(key) == 1
exec(compile(src.replace(key, hook + key), script, 'exec'), {'__name__': '__main__', '__file__': script})
'''
N0, NG = 128, 160
tab = os.path.join(NB, 'risultati', 'tables_ivac.npz')
out = {}
for script, chunk in (('nbody_ivac.py', N0 ** 3 // 8), ('nbody_ivac_v2.py', N0 ** 3 // 16)):
    p = subprocess.run([sys.executable, '-W', 'ignore', '-c', WRAP, os.path.join(NB, script), tab, '/tmp/memoria_nbody', '--np', str(N0),
                        '--ng', str(NG), '--L', '250', '--steps', '12', '--seed', '1', '--chunk', str(chunk)],
                       capture_output=True, text=True, env=dict(os.environ, CPU='1'))
    if p.returncode:
        raise SystemExit(p.stderr[-1500:])
    out[script] = {line.split(' ', 1)[1].rsplit(' ', 1)[0]: float(line.rsplit(' ', 1)[1]) for line in p.stdout.split('\n') if line.startswith('STAGE')}
cap = int(N0 ** 3 * (1 + 0.335360898745388 + 0.02)) + 1000; n = int(N0 ** 3 * 1.3354); modes = NG * NG * (NG // 2 + 1); cells = NG ** 3
MB = 1e6
budget = {'nbody_ivac.py': dict(held=(cap * 28 + modes * 4) / MB, acc=3 * n * 4 / MB),
          'nbody_ivac_v2.py': dict(held=(cap * 25 + modes * 4) / MB, acc=0.)}
print('Peak memory of the arrays, MB, at %d^3 particles and %d^3 cells (source-sink model, tables of the emergent clock)' % (N0, NG))
for s, d in out.items():
    b = budget[s]
    print('%s' % s)
    print('   held after the initial conditions: %.0f measured; budget (positions, momenta, masses, Green function) %.0f' % (d['after the initial conditions'], b['held']))
    for k, v in d.items():
        if k != 'after the initial conditions':
            print('   %-16s %.0f' % (k, v))
    if b['acc']:
        print('   (accelerations kept between the steps: %.0f in the budget; included in the stages above)' % b['acc'])
print('One real grid is %.0f MB here; the transform of NumPy takes about 100 MB of temporary space (not so on the GPU).' % (cells * 4 / MB))
print('Production size (x64): multiply by 64; e.g. held after the initial conditions %.1f GB (v1) and %.1f GB (v2) with these tables.'
      % (budget['nbody_ivac.py']['held'] * 64 / 1e3, budget['nbody_ivac_v2.py']['held'] * 64 / 1e3))

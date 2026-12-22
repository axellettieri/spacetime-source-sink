"""Test of nbody_ivac_v2.py against nbody_ivac.py: same power spectra at small size (no GPU needed).

Both versions are run on the CPU (CPU=1) from the same tables and seed, for LCDM and for the source-sink model, and
their outputs are compared: power spectrum at every output redshift, number of modes, shot noise, particles.
What to expect. With one block of particles (the default at these sizes) version 2 does the same single-precision
operations in the same order as version 1: the spectra agree to rounding. Two things are different by design and
can change the last digits: v2 counts the total mass exactly (v1 sums single-precision numbers), which can change
by a few units the number of particles created at a step; with --chunk smaller than the number of particles the
masses reach a cell in a different order (the test repeats v2 with small blocks to exercise that path).
The comparison alone, e.g. of two runs on a GPU:   python prova_nbody_v2.py confronta a.npz b.npz [tolerance]

Usage: python prova_nbody_v2.py [folder with tables_lcdm.npz and tables_ivac.npz, default risultati]
                                [--np 32 --ng 40 --L 250 --steps 40]"""
import os, sys, subprocess, tempfile, argparse
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def compare(fa, fb, tol, say=print):
    """largest relative difference of the power spectra of two outputs; True if all are within tol"""
    a, b = np.load(fa), np.load(fb)
    ok = sorted(a.files) == sorted(b.files) and len(a['k']) == len(b['k'])
    worst = 0.
    if ok:
        for key in sorted(a.files):
            if key.startswith(('P_z', 'shot_z')) or key in ('k', 'N'):
                d = float(np.max(np.abs(np.asarray(a[key], float) / np.asarray(b[key], float) - 1)))
                if key.startswith('P_z'):
                    worst = max(worst, d)
                    say('    %-8s largest relative difference %.1e%s' % (key, d, '' if d <= tol else '   <-- above %.0e' % tol))
                ok &= d <= (tol if key.startswith('P_z') else max(tol, 1e-5))
    na, nb = int(a['n_final']), int(b['n_final'])
    say('    particles at the end: %d and %d%s' % (na, nb, '' if na == nb else '  (difference %d)' % (nb - na)))
    ok &= abs(na - nb) <= max(5, 1e-6 * na)
    return ok, worst


def run(script, tab, name, opts, extra=()):
    cmd = [sys.executable, os.path.join(HERE, script), tab, name] + opts + list(extra)
    r = subprocess.run(cmd, env=dict(os.environ, CPU='1'), capture_output=True, text=True)
    if r.returncode:
        raise SystemExit('%s failed:\n%s' % (' '.join(cmd), r.stdout[-800:] + r.stderr[-800:]))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'confronta':
        good, _ = compare(sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 1e-3)
        print('same power spectra' if good else 'DIFFERENT')
        sys.exit(0 if good else 1)
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('tables', nargs='?', default=os.path.join(HERE, 'risultati'))
    ap.add_argument('--np', type=int, default=32); ap.add_argument('--ng', type=int, default=40)
    ap.add_argument('--L', type=float, default=250.); ap.add_argument('--steps', type=int, default=40)
    A = ap.parse_args()
    opts = ['--np', str(A.np), '--ng', str(A.ng), '--L', str(A.L), '--steps', str(A.steps), '--seed', '1']
    good = True
    with tempfile.TemporaryDirectory() as tmp:
        for model in ('lcdm', 'ivac'):
            tab = os.path.join(A.tables, 'tables_%s.npz' % model)
            out = lambda tag: os.path.join(tmp, '%s_%s' % (model, tag))
            run('nbody_ivac.py', tab, out('v1'), opts)
            run('nbody_ivac_v2.py', tab, out('v2'), opts)
            run('nbody_ivac_v2.py', tab, out('v2_blocks'), opts, ['--chunk', str(max(1000, A.np ** 3 // 7))])
            print('%s, %d^3 particles, %d^3 cells, %d steps' % (model, A.np, A.ng, A.steps))
            print('  version 2 against version 1 (tolerance 1e-5):')
            g1, _ = compare(out('v1') + '.npz', out('v2') + '.npz', 1e-5)
            print('  version 2 in blocks of %d particles against version 1 (tolerance 1e-3):' % max(1000, A.np ** 3 // 7))
            g2, _ = compare(out('v1') + '.npz', out('v2_blocks') + '.npz', 1e-3)
            good &= g1 and g2
    print('\ntest %s' % ('passed: the two versions give the same power spectra' if good else 'FAILED'))
    sys.exit(0 if good else 1)

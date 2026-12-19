"""Synthetic test of the search of cerca_minimo.py (no cosmology code needed: numpy, scipy and Py-BOBYQA only).

A function with the features that stopped the minimizer in the supernova runs of v1.5: narrow valleys (axes up to
300 times longer than others), parameters in very different units, a minimum displaced along the long axes, and a
deterministic numerical noise. In the 'tilted' cases the four longest axes of the new function are also rotated with
respect to the old covariance (by about 35 degrees) and have different widths, as when a new data set changes the
direction of a degeneracy. Two searches start from the same point:
  - the search of the analysis (cerca_minimo.search: principal axes, then a quadratic model on the axes that move);
  - BOBYQA set up as cobaya does (steps along the parameter axes of one conditional standard deviation, rhobeg 1,
    rhoend 0.05).
'f_clean' is the function without the noise, 0 at the true minimum: the search has worked if it ends well below 1
(the tolerance of the search is 0.25).

Usage:  python prova_ricerca.py          (the results of 19 December 2026 are in code/README.md)"""
import os, sys
import numpy as np
import pybobyqa

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cerca_minimo as cm                           # noqa: E402


def make(n, seed, shift_sigma, noise, tilt=0.0):
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(n, n)); Q, _ = np.linalg.qr(A)
    ev = 10 ** rng.uniform(-2.5, 0, n); ev[0] = 1.0; ev[1] = 0.6          # two long axes
    C_old = (Q * ev) @ Q.T                                               # covariance of the 'previous chain'
    D = np.diag(10 ** rng.uniform(-3, 2, n)); C_old = D @ C_old @ D      # very different parameter units
    U = cm.principal_axes(C_old)
    tstar = np.zeros(n); tstar[:3] = shift_sigma * np.array([1.0, -0.7, 0.4])
    xstar = U @ tstar                                                    # minimum displaced along the long axes
    scale = 1 + rng.uniform(-0.3, 0.4, n)                                # shape distorted by 20-40%
    Ht = np.diag(scale)                                                  # Hessian in the units of the old axes
    if tilt:                                                             # the four longest axes rotated and reshaped
        from scipy.linalg import expm
        A = rng.normal(size=(4, 4)); A = A - A.T; A *= tilt / np.sqrt((A**2).sum() / 2)
        R = np.eye(n); R[:4, :4] = expm(A)
        scale[:4] = [0.3, 2.5, 1.0, 0.6]
        Ht = R.T @ np.diag(scale) @ R
    Hn = np.linalg.inv(U).T @ Ht @ np.linalg.inv(U)
    w = rng.normal(size=(6, n)) * 40

    def f_clean(x):
        d = x - xstar
        return 0.5 * d @ Hn @ d

    def f(x):
        tt = np.linalg.solve(U, x)
        return f_clean(x) + noise * np.mean(np.sin(w @ tt + np.arange(6))) * np.sqrt(2) * 1.6
    return C_old, U, f, f_clean, xstar


class Target:
    def __init__(self, f, n):
        self.f_, self.n_eval = f, 0
        self.lo, self.hi = -np.inf * np.ones(n), np.inf * np.ones(n)

    def clip(self, x):
        return x

    def f(self, x):
        self.n_eval += 1
        return float(self.f_(x))


if __name__ == '__main__':
    quiet = lambda s: None
    for n, seed, shift, noise, tilt in ((12, 1, 1.5, 0.25, 0), (45, 2, 1.5, 0.25, 0), (45, 3, 3.0, 0.25, 0),
                                        (45, 4, 1.5, 0.5, 0), (45, 5, 0.0, 0.25, 0), (45, 6, 5.0, 0.25, 0),
                                        (12, 7, 1.5, 0.25, 0.6), (45, 8, 1.5, 0.25, 0.6), (45, 9, 3.0, 0.25, 0.6),
                                        (45, 10, 3.0, 0.5, 0.6), (45, 11, 0.0, 0.25, 0.6)):
        C, U, f, fc, xs = make(n, seed, shift, noise, tilt)
        x0 = np.zeros(n)
        rng = np.random.default_rng(0)
        sd = np.std([f(p) - fc(p) for p in (xs + U @ rng.normal(size=n) * 0.5 for _ in range(300))])
        t = Target(f, n)
        x, fx, recs = cm.search(t, x0, t.f(x0), U, 5, say=quiet)
        sc = 1 / np.sqrt(np.diag(np.linalg.inv(C)))                      # cobaya: conditional sigma of each parameter
        tb = Target(f, n)
        sol = pybobyqa.solve(lambda y: tb.f(x0 + sc * y), np.zeros(n), rhobeg=1.0, rhoend=0.05, maxfun=20000,
                             bounds=(-1e3 * np.ones(n), 1e3 * np.ones(n)), do_logging=False)
        xb = x0 + sc * sol.x
        print('n=%2d, minimum %.1f sigma away, %s, noise sd %.2f: f_clean %5.2f at the start | search %.3f in %d '
              'evaluations (%d sweeps, last gain %.2f) | cobaya-like BOBYQA %.3f in %d evaluations'
              % (n, shift, 'tilted' if tilt else 'aligned', sd, fc(x0), fc(x), t.n_eval, len(recs), recs[-1]['gain'],
                 fc(xb), tb.n_eval))

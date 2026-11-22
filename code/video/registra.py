"""Runs experiment 5 (same rules and random numbers) and records, at chosen steps, a 3D layout of the graph for the video.
Layout: the graph is a closed triangulated sphere; the 3 lowest non-trivial Laplacian eigenvectors give its natural shape
on a sphere; each frame is rotated (Procrustes) onto the previous one so that the picture moves continuously."""
import sys, json, pickle, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
sys.path.insert(0, '/home/claude/spacetime-source-sink/code/grafo')
src = open('/home/claude/spacetime-source-sink/code/grafo/esperimento5.py').read().replace('max(1,passi//2000)', 'OGNI')
src = src.replace("if __name__=='__main__':", "if False:")
g = {'__name__': 'e5v'}; exec(compile(src, 'e5v', 'exec'), g)
name, TC, tfile, passi = sys.argv[1], float(sys.argv[2]), sys.argv[3], int(sys.argv[4])
targets = sorted(set(json.load(open(tfile))))
g['OGNI'] = int(__import__('os').environ.get('OGNI', '2'))
tset = set(targets); frames = {}; prev = {}

from scipy.ndimage import gaussian_filter, map_coordinates
NG = 48
def relax(X, E, iters):
    n = len(X)
    for _ in range(iters):
        Fo = np.zeros_like(X)
        if len(E):
            d = X[E[:, 1]] - X[E[:, 0]]; L = np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
            f = (L - 1.0) * d / L * 0.5
            np.add.at(Fo, E[:, 0], f); np.add.at(Fo, E[:, 1], -f)
        c = X.mean(0); ext = np.abs(X - c).max() * 1.15 + 2.0; h = 2 * ext / NG
        gi = (X - c + ext) / h
        rho = np.zeros((NG, NG, NG)); ii = np.clip(gi.astype(int), 0, NG - 1)
        np.add.at(rho, (ii[:, 0], ii[:, 1], ii[:, 2]), 1.0)
        rho = gaussian_filter(rho, 1.2) / h**3
        gx, gy, gz = np.gradient(rho, h)
        co = gi.T - 0.5
        G = np.stack([map_coordinates(g, co, order=1, mode='nearest') for g in (gx, gy, gz)], 1)
        Fo += -0.6 * G
        Fo += -0.002 * (X - c)
        step = np.linalg.norm(Fo, axis=1, keepdims=True); Fo *= np.minimum(1.0, 0.5 / (step + 1e-9))
        X = X + Fo
    return X

def layout(R):
    vs = sorted(R.nbr); ix = {v: i for i, v in enumerate(vs)}; n = len(vs)
    X = np.zeros((n, 3)); known = np.zeros(n, bool)
    for i, v in enumerate(vs):
        if v in prev: X[i] = prev[v]; known[i] = True
    todo = [i for i in range(n) if not known[i]]; rng = np.random.default_rng(len(vs))
    if not known.any():
        X = rng.normal(0, 0.3, (n, 3)); known[:] = True; todo = []
    while todo:
        rest = []
        for i in todo:
            nb = [ix[u] for u in R.nbr[vs[i]] if known[ix[u]]]
            if nb: X[i] = X[nb].mean(0) + rng.normal(0, 0.15, 3); known[i] = True
            else: rest.append(i)
        if len(rest) == len(todo):
            for i in rest: X[i] = rng.normal(0, 0.3, 3); known[i] = True
            break
        todo = rest
    edges = np.array([(ix[v], ix[u]) for v in vs for u in R.nbr[v] if u > v], dtype=np.int32).reshape(-1, 2)
    nnew = int((~np.isin(np.arange(n), [i for i, v in enumerate(vs) if v in prev])).sum())
    X = relax(X, edges, 12 + min(40, nnew // 50))
    return vs, X, edges

def osserva(t, R, objs):
    global prev
    if t not in tset: return
    vs, X, edges = layout(R)
    prev = {v: X[i] for i, v in enumerate(vs)}
    ix = {v: i for i, v in enumerate(vs)}
    ob = np.array([(ix[p], mm) for p, mm, ee in objs], dtype=np.int32)
    frames[t] = dict(X=X.astype(np.float32), E=edges, O=ob, V=len(vs), ids=np.array(vs, dtype=np.int64))

g['esegui'](300, 0.02, 0.9, 0.05, 0.005, passi, TC, 0.01, 1, verbose=False, osserva=osserva)
pickle.dump(frames, open('frames_%s.pkl' % name, 'wb'))
print(name, len(frames), 'frames')

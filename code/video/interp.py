"""Smooth in-between frames of the graph: nodes present in both frames glide, new nodes sprout from the nearest
existing node and fade in, removed nodes fade out. Used for the first, very fast phase of the big bang."""
import numpy as np
from scipy.spatial import cKDTree

def between(A, B, s):
    s = float(np.clip(s, 0, 1)); e = s * s * (3 - 2 * s)
    ia = {v: i for i, v in enumerate(A['ids'])}; ib = {v: i for i, v in enumerate(B['ids'])}
    com = [v for v in B['ids'] if v in ia]
    union = list(A['ids']) + [v for v in B['ids'] if v not in ia]; iu = {v: i for i, v in enumerate(union)}
    X = np.zeros((len(union), 3), np.float32); w = np.zeros(len(union), np.float32)
    if len(com):
        ca = np.array([ia[v] for v in com]); cb = np.array([ib[v] for v in com])
        treeB = cKDTree(B['X'][cb]); treeA = cKDTree(A['X'][ca])
    for v in union:
        u = iu[v]
        if v in ia and v in ib:
            X[u] = (1 - e) * A['X'][ia[v]] + e * B['X'][ib[v]]; w[u] = 1
        elif v in ib:                          # new node: sprouts from the nearest common node
            p = B['X'][ib[v]]
            if len(com):
                k = treeB.query(p)[1]; p0 = A['X'][ca[k]]
            else: p0 = np.zeros(3)
            X[u] = (1 - e) * p0 + e * p; w[u] = e
        else:                                  # removed node: shrinks into the nearest common node
            p = A['X'][ia[v]]
            if len(com):
                k = treeA.query(p)[1]; p1 = B['X'][cb[k]]
            else: p1 = np.zeros(3)
            X[u] = (1 - e) * p + e * p1; w[u] = 1 - e
    EA = np.array([[iu[A['ids'][a]], iu[A['ids'][b]]] for a, b in A['E']], np.int32).reshape(-1, 2)
    EB = np.array([[iu[B['ids'][a]], iu[B['ids'][b]]] for a, b in B['E']], np.int32).reshape(-1, 2)
    E = np.concatenate([EA, EB]); Ew = np.concatenate([np.full(len(EA), 1 - e), np.full(len(EB), e)]).astype(np.float32)
    src, ids = (A, A['ids']) if s < 0.5 else (B, B['ids'])
    O = np.array([(iu[ids[p]], m) for p, m in src['O']], np.int32).reshape(-1, 2)
    return dict(X=X, E=E, Ew=Ew, Xw=w, O=O, V=int(round((1 - e) * A['V'] + e * B['V'])))

def at(frames, keys, t):
    """graph at a fractional step t, between the two recorded frames around it"""
    j = np.searchsorted(keys, t)
    if j <= 0: return frames[keys[0]], keys[0]
    if j >= len(keys): return frames[keys[-1]], keys[-1]
    a, b = keys[j - 1], keys[j]
    return between(frames[a], frames[b], (t - a) / (b - a)), t

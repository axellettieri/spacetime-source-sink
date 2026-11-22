"""Measures, in the graph of experiment 5, the two terms of the source-sink balance:
source = space created by events, sink = space absorbed by masses, both per step,
together with the collapsed fraction F (mass in merged objects, m>=2) and the expansion rate of the graph.
Usage: python misura_grafo.py C PM G EPS passi out.json"""
import sys, json, numpy as np
src = open('/home/claude/spacetime-source-sink/code/grafo/esperimento5.py').read()
src = src.replace('max(1,passi//2000)', 'OGNI').replace("if __name__=='__main__':", 'if False:')
src = src.replace('n=int(resto/EPS); resto-=n*EPS; nuovi=[]', 'n=int(resto/EPS); resto-=n*EPS; nuovi=[]; CNT[0]+=n')
src = src.replace('k=G*m[i]; n=int(k)', 'k=(G*m[i] if m[i]>=MMIN else 0.0); n=int(k)')
src = src.replace('e[i]+=EPS; toccati+=vicini', 'e[i]+=EPS; toccati+=vicini; CNT[1]+=1')
sys.path.insert(0, '/home/claude/spacetime-source-sink/code/grafo')
g = {'__name__': 'm5', 'CNT': [0, 0], 'OGNI': 50, 'MMIN': int(sys.argv[7])}; exec(compile(src, 'm5', 'exec'), g)
C, PM, G, EPS, passi, out = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
NP = 300; rows = []
def osserva(t, R, objs):
    M = sum(m for _, m, _ in objs); Fc = sum(m for _, m, _ in objs if m >= 2) / M
    rows.append((t, len(R.nbr), g['CNT'][0], g['CNT'][1], Fc, sum(e for _, _, e in objs)))
g['esegui'](NP, EPS, C, PM, G, passi, 0.0, 0.01, 1, verbose=False, osserva=osserva)
json.dump(dict(C=C, PM=PM, G=G, EPS=EPS, rows=rows), open(out, 'w'))

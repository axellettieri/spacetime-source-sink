import sys; sys.path.insert(0,'/tmp/referee')
from proxy import *
clock=sys.argv[1]; tag=sys.argv[2]
starts=[[0.1190,math.log(0.0166),math.log(1.5)],[0.1195,math.log(0.013),math.log(0.6)],[0.1185,math.log(0.022),math.log(3.5)]]
if len(sys.argv)>3: starts=[list(map(float,sys.argv[3].split(',')))]+starts[:1]
best=None
for s in starts:
    r=minimize(lambda p: model(p,clock),s,method='Nelder-Mead',options=dict(xatol=1e-4,fatol=2e-3,maxiter=500,adaptive=True,initial_simplex=np.array([s,[s[0]+0.001,s[1],s[2]],[s[0],s[1]+0.15,s[2]],[s[0],s[1],s[2]+0.4]])))
    print(tag,'start',np.round(s,4),'-> chi2=%.3f x=%s nfev=%d'%(r.fun,np.round(r.x,5),r.nfev),flush=True)
    if best is None or r.fun<best.fun: best=r
print('RESULT',tag,'min chi2=%.3f  dchi2 vs LCDM=%+.3f  x=%s'%(best.fun,best.fun-1420.742,np.round(best.x,5).tolist()),flush=True)

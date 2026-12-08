import sys; sys.path.insert(0,'/tmp/referee')
from proxy import *
x0=[0.11773,-4.20538,-0.38469]
for tag in sys.argv[1:]:
    clock='/tmp/referee/clock_%s.dat'%tag if tag!='base' else '/tmp/referee/itC_3.dat'
    c0=model(x0,clock)
    s=x0
    r=minimize(lambda p: model(p,clock),s,method='Nelder-Mead',options=dict(xatol=1e-4,fatol=2e-3,maxiter=400,adaptive=True,initial_simplex=np.array([s,[s[0]+0.001,s[1],s[2]],[s[0],s[1]+0.15,s[2]],[s[0],s[1],s[2]+0.4]])))
    print('VAR %-9s chi2 at baseline best-fit params=%.2f ; re-minimized chi2=%.3f (dchi2 vs LCDM %+.3f) x=%s nfev=%d'%(tag,c0,r.fun,r.fun-1420.742,np.round(r.x,4).tolist(),r.nfev),flush=True)

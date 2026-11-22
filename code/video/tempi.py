import numpy as np, json
FPS=30; N2=540; N4=600; TB=126880
f=np.arange(N2); t2=np.round(6000*(f/(N2-1))**3/2)*2
# split section: density of frames per step, with slow motion around the bounce
ts=np.arange(6000,140001,2.0); dens=1+40*np.exp(-0.5*((ts-TB)/400)**2)+4*np.exp(-0.5*((ts-TB-3000)/2500)**2)
c=np.cumsum(dens); c=(c-c[0])/(c[-1]-c[0])*(N4-1); t4=np.round(np.interp(np.arange(N4),c,ts)/2)*2
json.dump(dict(t2=t2.astype(int).tolist(),t4=t4.astype(int).tolist()),open('tempi.json','w'))
json.dump(sorted(set(t2.astype(int).tolist()+t4.astype(int).tolist())),open('targetA.json','w'))
json.dump(sorted(set(t4.astype(int).tolist())),open('targetB.json','w'))
print(len(set(t2)),len(set(t4)), t4[380:440:5])

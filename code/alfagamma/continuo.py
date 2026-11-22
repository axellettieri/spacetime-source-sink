"""Source and sink terms of the continuum model at its best fit (modified CLASS)."""
import math, json, numpy as np
from classy import Class
wm,wb,la,lg,logA,ns,tau=[0.14229538933794095,0.022395556947814352,-2.164062823282281,0.43739600638989873,3.047155397100375,0.9661141877036874,0.05761365991157254]
al,ga=math.exp(la),math.exp(lg); wc=wm-wb-0.000645; h=0.6767710463795432; corr=0.6892471227708813
c=Class(); c.set(dict(omega_b=wb,omega_cdm=wc,N_ur=2.0328,N_ncdm=1,m_ncdm=0.06,A_s=math.exp(logA)*1e-10,n_s=ns,tau_reio=tau,h=h,Omega_ivac_corr=corr,
  ivac_clock='/home/claude/prev/clock_fine.dat',ivac_alpha=al,ivac_gamma=ga,ivac_omega_ref=wm)); c.compute(level=['background'])
bg=c.get_background(); z=bg['z']; a=1/(1+z); H=bg['H [1/Mpc]']; rm=bg['(.)rho_b']+bg['(.)rho_cdm']; rv=bg['(.)rho_ivac']
d=np.loadtxt('/home/claude/prev/clock_fine.dat'); F=np.interp(np.log(a),d[:,0],d[:,1]); dF=np.interp(np.log(a),d[:,0],d[:,2])
K=1/2997.92458
src=al*rm*dF                       # per e-fold
snk=ga*K**3*wm*F/H                 # per e-fold
print('alpha=%.4f gamma=%.4f  Omega_ivac(0)=%.3f'%(al,ga,rv[-1]/bg['(.)rho_crit'][-1]))
out=[]
for zz in (3,2,1.5,1,0.7,0.5,0.3,0.2,0.1,0):
    i=np.argmin(abs(z-zz)); out.append((zz,F[i],src[i]/rm[i],snk[i]/rm[i],snk[i]/max(src[i],1e-30),rv[i]/(rv[i]+rm[i])))
    print('z=%.1f F=%.3f source/rho_m=%.4f sink/rho_m=%.4f sink/source=%.3f vac fraction=%.3f'%out[-1])
# sink rate per unit collapsed matter in units of H: (dE_sink/dt)/(F rho_m) / H
i0=len(z)-1; print('sink per collapsed mass per Hubble time today: %.3f'%(snk[i0]/(F[i0]*rm[i0])))
# cumulative created / absorbed up to today, relative to matter today
lna=np.log(a); m=a>1/31
cre=np.trapezoid((src*a**3)[m],lna[m]); ab=np.trapezoid((snk*a**3)[m],lna[m])
print('created %.3f, absorbed %.3f (comoving, in units of rho_m today %.3e): absorbed/created=%.3f'%(cre/rm[-1],ab/rm[-1],rm[-1],ab/cre))
json.dump(out,open('continuo.json','w'))
q=bg['(.)Q_ivac/H']; 
for zz in (2,1,0.5,0):
    i=np.argmin(abs(z-zz)); print('z',zz,'Q/H col',q[i],'src-snk',src[i]-snk[i], 'drho_vac/dlna', np.gradient(rv,lna)[i])
cre=np.trapezoid(src[m],lna[m]); ab=np.trapezoid(snk[m],lna[m]); rc=bg['(.)rho_crit'][-1]
print('proper: created %.3f absorbed %.3f (units of rho_crit today), absorbed/created %.3f'%(cre/rc,ab/rc,ab/cre))
ip=np.argmax(rv); print('vacuum maximum at z=%.2f, F=%.3f, vac fraction there %.3f, vac(max)/vac(today)=%.3f'%(z[ip],F[ip],rv[ip]/(rv[ip]+rm[ip]),rv[ip]/rv[-1]))
mm=m&(lna<=lna[ip]); print('continuum: absorbed/created up to the vacuum maximum = %.3f'%(np.trapezoid(snk[mm],lna[mm])/np.trapezoid(src[mm],lna[mm])))
for f in (0.5,0.25):
    j=np.argmin(abs(bg['proper time [Gyr]']-f*bg['proper time [Gyr]'][ip])); mj=m&(lna<=lna[j])
    print(' at %.2f x time of maximum: F=%.3f absorbed/created=%.3f'%(f,F[j],np.trapezoid(snk[mj],lna[mj])/max(np.trapezoid(src[mj],lna[mj]),1e-40)))
print('time of vacuum max %.2f Gyr, today %.2f Gyr'%(bg['proper time [Gyr]'][ip],bg['proper time [Gyr]'][-1]))

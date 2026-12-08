import sys; sys.path.insert(0,'/tmp/referee')
from clockgen import *
def iterate(early, al, ga, F0path, nit=6, kmax=150., zmaxpk=30., tag='it', Dsource='pk', rho_choice='z', Mform='H', mfac=1.0, kind='st', verbose=True):
    a0=dict(early); a0['ivac_omega_ref']=early['omega_b']+early['omega_cdm']+0.06/93.14
    path=F0path; prev=np.loadtxt(F0path); hist=[]
    for n in range(nit):
        a=dict(a0,ivac_clock=path,ivac_alpha=al,ivac_gamma=ga)
        t=time.time(); h,corr,nr=closure(a); tcl=time.time()-t
        c=Class(); p=dict(a,h=h,Omega_ivac_corr=corr-1e-8,output='mPk',z_max_pk=zmaxpk); p['P_k_max_1/Mpc']=kmax
        c.set(p); t=time.time(); c.compute(); tpk=time.time()-t
        t=time.time(); lna_n,nus,sp=clock_from_class(c,zmaxpk,kmax,mfac=mfac,kind=kind,rho_choice=rho_choice,Mform=Mform,Dsource=Dsource); tcf=time.time()-t
        lna,F,dF=table_from_nu(sp,-np.log1p(zmaxpk),kind=kind)
        newpath='/tmp/referee/%s_%d.dat'%(tag,n+1); write_clock(newpath,lna,F,dF)
        sel=(lna>=-np.log(21.))&(lna<=0.0)&(prev[:,1]>0)
        rel=np.max(np.abs(F[sel]-prev[sel,1])/prev[sel,1]); absd=np.max(np.abs(F[sel]-prev[sel,1]))
        # where is the max rel change
        imax=np.argmax(np.abs(F[sel]-prev[sel,1])/prev[sel,1]); zmax_rel=np.expm1(-lna[sel][imax])
        hist.append((n+1,h,rel,absd,zmax_rel))
        if verbose: print(' iter %d: h=%.5f  max|dF/F|(0<z<20)=%.2e at z=%.1f  max|dF|=%.2e  F(3)=%.4f F(0)=%.4f  sigma8=%.4f  [closure %d runs %.1fs, mPk %.1fs, clock %.1fs]'%(n+1,h,rel,zmax_rel,absd,np.interp(-np.log(4),lna,F),np.interp(0,lna,F),c.sigma8(),nr,tcl,tpk,tcf),flush=True)
        prev=np.column_stack([lna,F,dF]); path=newpath
        c.struct_cleanup()
        if rel<1e-3: break
    return hist, path

import sys; sys.path.insert(0,'/tmp/referee')
from stclock import *
from scipy.interpolate import interp1d, PchipInterpolator
BGKEYS=('omega_b','omega_cdm','A_s','n_s','tau_reio','N_ur','N_ncdm','m_ncdm','ivac_alpha','ivac_gamma','ivac_omega_ref','ivac_clock')
def closure(a, tol=1e-7):
    c=Class(); corr=0.69; nrun=[0]
    def run(h,corr):
        nrun[0]+=1
        c.struct_cleanup(); c.set(dict(a,h=h,Omega_ivac_corr=corr)); c.compute(level=['background'])
        bg=c.get_background()
        need=(bg['(.)rho_cdm'][-1]+bg['(.)rho_ivac'][-1])/bg['(.)rho_crit'][-1]-a['omega_cdm']/h/h
        return c.Omega_Lambda(),need,bg
    def F(h):
        nonlocal corr
        for _ in range(40):
            lam,need,bg=run(h,corr)
            if abs(lam)<1e-10: break
            corr+=lam
        return need-corr,bg
    h0,h1=0.68,0.675; f0,_=F(h0)
    for it in range(50):
        f1,bg=F(h1)
        if abs(f1)<tol: break
        h0,h1,f0=h1,h1-f1*(h1-h0)/(f1-f0),f1
        if not 0.3<h1<1.2: raise RuntimeError('H0 out of range')
    else: raise RuntimeError('closure no conv')
    return h1,corr,nrun[0]
def write_clock(path,lna,F,dF):
    np.savetxt(path,np.column_stack([lna,F,dF]),fmt='%.10e')

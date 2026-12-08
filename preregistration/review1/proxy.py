"""Proxy likelihood: DESI DR2 BAO + Pantheon+ (analytic offset marginalisation) + theta_* and omega_cdm Gaussian
(compressed CMB-like), background-level only. Used to measure how much unfixed clock choices move min chi2."""
import sys; sys.path.insert(0,'/tmp/referee')
from model import *
from scipy.optimize import minimize
D='/home/claude/packages/data/'
# DESI
rows=[l.split() for l in open(D+'bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt') if not l.startswith('#')]
BZ=np.array([float(r[0]) for r in rows]); BV=np.array([float(r[1]) for r in rows]); BQ=[r[2] for r in rows]
BIC=np.linalg.inv(np.loadtxt(D+'bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt'))
# Pantheon+
lines=open(D+'sn_data/PantheonPlus/Pantheon+SH0ES.dat').readlines(); hd=lines[0].split()
arr=[l.split() for l in lines[1:]]
iz,ih,im=hd.index('zHD'),hd.index('zHEL'),hd.index('m_b_corr')
zc=np.array([float(a[iz]) for a in arr]); zh=np.array([float(a[ih]) for a in arr]); mag=np.array([float(a[im]) for a in arr])
cv=np.loadtxt(D+'sn_data/PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov'); n=int(cv[0]); C=cv[1:].reshape(n,n)
m=zc>0.01; zc,zh,mag=zc[m],zh[m],mag[m]; C=C[np.ix_(m,m)]
IC=np.linalg.inv(C); d=np.ones((len(mag),1)); dp=IC@d; IC=IC-dp@np.linalg.solve(d.T@dp,dp.T)
EARLY=dict(omega_b=0.02218,A_s=2.1e-9,n_s=0.965,tau_reio=0.055,N_ur=2.0328,N_ncdm=1,m_ncdm=0.06)
TH_OBS=None; TH_SIG=0.0003; WC_OBS,WC_SIG=0.1198,0.0012
def chi2_from(c, wc):
    rd=c.rs_drag(); th=c.theta_star_100() if hasattr(c,'theta_star_100') else 100*c.theta_s_100()/100
    th=c.get_current_derived_parameters(['100*theta_star'])['100*theta_star']
    v=[]
    for z,q in zip(BZ,BQ):
        DM=c.angular_distance(z)*(1+z); DH=1/c.Hubble(z)
        v.append(DM/rd if q=='DM_over_rs' else DH/rd if q=='DH_over_rs' else (z*DM*DM*DH)**(1/3)/rd)
    r=np.array(v)-BV; cb=float(r@BIC@r)
    DA=np.array([c.angular_distance(z) for z in zc])
    mu=5*np.log10((1+zh)*(1+zc)*DA); rs=mag-mu; csn=float(rs@IC@rs)
    ccmb=((th-TH_OBS)/TH_SIG)**2 + ((wc-WC_OBS)/WC_SIG)**2
    return cb+csn+ccmb, (cb,csn,ccmb)
_c=Class()
def lcdm(p):
    wc,h=p
    try:
        _c.struct_cleanup(); _c.set(dict(EARLY,omega_cdm=wc,h=h)); _c.compute(level=['thermodynamics'])
        return chi2_from(_c,wc)[0]
    except Exception: return 1e9
def model(p, clock):
    wc,la,lg=p
    a=dict(EARLY,omega_cdm=wc,ivac_alpha=math.exp(la),ivac_gamma=math.exp(lg),ivac_clock=clock)
    a['ivac_omega_ref']=EARLY['omega_b']+wc+0.06/93.14
    try:
        h,corr,nr=closure(a)
        _c.struct_cleanup(); _c.set(dict(a,h=h,Omega_ivac_corr=corr-1e-8)); _c.compute(level=['thermodynamics'])
        return chi2_from(_c,wc)[0]
    except Exception: return 1e9
def set_theta_obs():
    global TH_OBS
    _c.struct_cleanup(); _c.set(dict(EARLY,omega_cdm=0.1198,h=0.6736)); _c.compute(level=['thermodynamics'])
    TH_OBS=_c.get_current_derived_parameters(['100*theta_star'])['100*theta_star']
set_theta_obs()

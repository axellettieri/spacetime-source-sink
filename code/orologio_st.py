"""Emergent event clock from halo theory, with the minimum halo mass as a free parameter.
Event = matter entering, for the first time, a halo more massive than M_min. The clock is the collapsed fraction F(z):
  Sheth-Tormen (default) or Press-Schechter mass function, sigma(M) from the Eisenstein-Hu (1998) no-wiggle transfer
  function, primordial amplitude A_s and tilt n_s, and the growth of structure computed IN THE MODEL itself
  (iterated: growth -> clock -> expansion -> growth), not taken from LCDM.
Used by mcmc_st.py; on its own it runs a quick test: python orologio_st.py"""
import math, numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.special import erfc
from scipy.integrate import quad
import cmb_orologio as co

DC=1.686; RHO=2.775e11          # collapse threshold; critical density / h^2 in M_sun / Mpc^3
SIG_CAL=0.977                    # brings this sigma8 to CAMB's for Planck LCDM (0.811): neutrinos and the fit's ~2% accuracy
LK=np.linspace(math.log(1e-4),math.log(50.0),700); K=np.exp(LK)

def transfer(k,wm,wb,T=2.7255):
    th=T/2.7; fb=wb/wm; s=44.5*math.log(9.83/wm)/math.sqrt(1+10*wb**0.75)
    ag=1-0.328*math.log(431*wm)*fb+0.38*math.log(22.3*wm)*fb**2
    q=k*th**2/(wm*(ag+(1-ag)/(1+(0.43*k*s)**4)))
    L=np.log(2*math.e+1.8*q); C=14.2+731/(1+62.5*q); return L/(L+C*q*q)

def sigma2_today_unit(wm,wb,logA,ns,R):
    """sigma^2(R) for growth D1=1 (D1 normalized as a in matter domination); R in Mpc"""
    d2=math.exp(logA)*1e-10*(K/0.05)**(ns-1)*(0.4*(2997.92458*K)**2*transfer(K,wm,wb)/wm)**2
    x=K*R; W=3*(np.sin(x)-x*np.cos(x))/x**3
    return float(np.trapezoid(d2*W*W,LK))*SIG_CAL**2

def frac_collapsed(nu_min,kind='st'):
    if kind=='ps': return float(erfc(nu_min/math.sqrt(2)))
    A,a,p=0.3222,0.707,0.3
    f=lambda nu: A*math.sqrt(2*a/math.pi)*(1+(a*nu*nu)**(-p))*math.exp(-a*nu*nu/2)
    return float(quad(f,nu_min,np.inf,limit=200)[0])

def clock(wm,wb,logA,ns,log10M,D1u,kind='st'):
    """D1u: growth (normalized as a early) on the grid co.U. Returns the clock F(u) as an interpolator."""
    R=(10**log10M/(4/3*math.pi*RHO*wm))**(1/3); s0=math.sqrt(sigma2_today_unit(wm,wb,logA,ns,R))
    F=np.array([frac_collapsed(DC/(s0*d),kind) if d>0 else 0.0 for d in D1u])
    u=co.U; i=np.argsort(u); F=np.maximum(F,1e-300); return PchipInterpolator(u[i],F[i])

def lcdm_growth(wm):
    e=np.sqrt(wm*(1+co.ZU)**3+co.OR*(1+co.ZU)**4+(0.674**2-wm)); return co._grow(e,wm*(1+co.ZU)**3,0*e)(co.NLN)[0]

def solve(wm,wb,logA,ns,log10M,al,ga,kind='st',iters=2):
    """self-consistent model: returns (e_u, o, Q, Fs)"""
    D=lcdm_growth(wm); Fs=clock(wm,wb,logA,ns,log10M,D,kind)
    for _ in range(iters):
        e,o,Q=co.passato(wm,al,ga,Fs); m=o[:,0]; D=co._grow(e,m,-Q/m)(co.NLN)[0]; Fs=clock(wm,wb,logA,ns,log10M,D,kind)
    e,o,Q=co.passato(wm,al,ga,Fs); return e,o,Q,Fs

if __name__=='__main__':
    import time
    from scipy.optimize import minimize
    wm,wb,logA,ns,h=0.1424,0.02237,3.044,0.965,0.674
    D=lcdm_growth(wm); s8=math.sqrt(sigma2_today_unit(wm,wb,logA,ns,8/h))*D[-1]
    print('check: sigma8 of Planck LCDM with this method = %.3f (CAMB gives about 0.81)'%s8)
    L3=co.json.load(open(co.os.path.join(co.HERE,'results3.json')))['LCDM']['chi2']
    print('quick fit (SN + DESI + compressed Planck), LCDM chi2 = %.2f'%L3)
    print(' mass function | log10 M_min | chi2 vs LCDM | collapsed at z=3 | collapsed today')
    for kind in ('st','ps'):
        best=None
        for lm in (8.0,9.0,10.0,10.5,11.0,11.5,12.0,13.0):
            def f(v):
                try:
                    if not(0.10<v[0]<0.20 and 0.018<v[1]<0.027): return 1e9
                    e,o,Q,Fs=solve(v[0],v[1],logA,ns,lm,math.exp(v[2]),math.exp(v[3]),kind,iters=1); return sum(co.observables(e,v[0],v[1])[:3])
                except Exception: return 1e9
            r=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1500,xatol=1e-5,fatol=1e-4)) for x0 in ([0.142,0.0224,-2.0,0.3],[0.142,0.0224,-1.0,1.0])),key=lambda r:r.fun)
            e,o,Q,Fs=solve(r.x[0],r.x[1],logA,ns,lm,math.exp(r.x[2]),math.exp(r.x[3]),kind,iters=1)
            print('   %-12s |    %5.1f    |   %+7.2f    |      %.3f       |     %.3f'%('Sheth-Tormen' if kind=='st' else 'Press-Schechter',lm,r.fun-L3,float(Fs(math.log(4))),float(Fs(0.0))),flush=True)

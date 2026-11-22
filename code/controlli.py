"""Referee checks for the source-sink model with the emergent clock:
  (1) CMB lensing power spectrum C_L^phiphi relative to the best-fit LCDM model (same data), for comparison with
      the joint ACT+SPT+Planck lensing amplitude;
  (2) amplitude of the ISW-galaxy cross-correlation relative to LCDM, for galaxy samples like unWISE (z ~ 0.6, 1.1, 1.5);
  (3) energy returned to matter by the sink, compared with the cosmic mass density of black holes.
Usage: python controlli.py <chain .npy> <clock .json> <threshold> [samples] [processes]"""
import sys, json, math, time
import numpy as np
from multiprocessing import Pool
_arg=sys.argv[:]; sys.argv=sys.argv[:1]
import cmb_orologio as co
sys.argv=_arg
import camb
from scipy.interpolate import CubicSpline

LB=np.arange(40,401)                      # lensing multipoles (signal-dominated range of the joint lensing bandpowers)
ZG=[(0.6,0.3),(1.1,0.35),(1.5,0.4)]       # galaxy samples: (mean z, width), roughly unWISE blue / green / red

def clpp(e_u,wm,wb,logA,ns,tau):
    hh=float(e_u[-1]); p=camb.CAMBparams(); a,w=co.w_table(e_u,wm); de=co.DarkEnergyPPF(); de.set_w_a_table(a,w); p.DarkEnergy=de
    p.set_cosmology(H0=100*hh,ombh2=wb,omch2=wm-wb-co.WNU,mnu=0.06,omk=0,tau=tau)
    p.InitPower.set_params(As=math.exp(logA)*1e-10,ns=ns); p.set_for_lmax(500,lens_potential_accuracy=1)
    p.WantTensors=False; r=camb.get_results(p); return r.get_lens_potential_cls(lmax=450)[:,0]

def isw_amp(e_u,m,g,wm,lcdm):
    """ISW-galaxy signal ~ integral of n(z) * dPhi/dlna * (galaxy contrast); Phi ~ comoving matter x contrast / a"""
    N=co.NLN; dM=co._grow(e_u,m,g)
    lna=np.linspace(-math.log(1+4.0),0,600); Mc=CubicSpline(N,m*(1+co.ZU)**-3)(lna); d=dM(lna)[0]
    Phi=Mc*d/np.exp(lna); dP=np.gradient(Phi,lna); z=np.expm1(-lna)
    out=[]
    for zm,s in ZG:
        n=np.exp(-0.5*((z-zm)/s)**2); out.append(float(np.trapezoid(n*(-dP)*d,lna)))
    return out

def one(p,Fs=None,lcdm=False):
    wm,wb=p[0],p[1]; logA,ns,tau=p[-3],p[-2],p[-1]
    if lcdm: e=co.e_fluid(wm,p[2]); m=wm*(1+co.ZU)**3; g=0*m; al=1.0; ret=0.0
    else:
        a_,g_=math.exp(p[2]),math.exp(p[3]); e,o,Q=co.passato(wm,a_,g_,Fs); m=o[:,0]; g=-Q/m; al=co.alens_orol(wm,e,o,Q)
        U=co.U; a=1/(1+np.expm1(U)); sink=g_*wm*Fs(U)/e*a**3; ret=float(np.trapezoid(sink[::-1],U[::-1]))/float(e[-1])**2
    pp=clpp(e,wm,wb,logA,ns,tau)*al            # the CAMB effective fluid times the correction for the diffuse exchange
    return dict(pp=pp[LB].tolist(),isw=isw_amp(e,m,g,wm,lcdm),ret=ret)

def worker(a):
    p,f,s=a
    try: return one(p,co.carica_orologio(f,s))
    except Exception: return None

if __name__=='__main__':
    fc,f,s=sys.argv[1],sys.argv[2],float(sys.argv[3]); n=int(sys.argv[4]) if len(sys.argv)>4 else 100; npr=int(sys.argv[5]) if len(sys.argv)>5 else 2
    C=np.load(fc); X=C[C.shape[0]//3:,:,:7].reshape(-1,7); X=X[np.random.default_rng(11).choice(len(X),n,replace=False)]
    L=json.load(open('cmb2_LCDM_U.json'))['p']; t0=time.time(); ref=one(L,lcdm=True)
    with Pool(npr) as P: R=[r for r in P.map(worker,[(x,f,s) for x in X]) if r is not None]
    pr=np.array(ref['pp']); A=np.array([np.sum(np.array(r['pp'])*pr)/np.sum(pr*pr) for r in R])
    I=np.array([[r['isw'][k]/ref['isw'][k] for k in range(3)] for r in R]); RET=np.array([r['ret'] for r in R])
    q=lambda v: tuple(np.percentile(v,[50,16,84]))
    print('samples %d, time %.0f s'%(len(R),time.time()-t0))
    print('(1) CMB lensing amplitude, model / best-fit LCDM, L=40-400: %.3f [%.3f-%.3f]'%q(A))
    for k,(zm,_) in enumerate(ZG): print('(2) ISW-galaxy amplitude, model / LCDM, galaxies at z~%.1f: %.3f [%.3f-%.3f]'%((zm,)+q(I[:,k])))
    print('(3) energy returned to matter by the sink (Omega today): %.4f [%.4f-%.4f]'%q(RET))
    json.dump(dict(lens=list(q(A)),isw=[list(q(I[:,k])) for k in range(3)],ret=list(q(RET))),open('controlli_fine_L250_s1_%g.json'%s,'w'),indent=1)

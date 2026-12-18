
"""Quick comparison (adapted from the repository's code/fit3.py: same data, same equations, same compressed Planck priors),
extended with (a) several supernova samples in one process, (b) a sink diluted like matter ('cumdil': gamma*M*(1+z)^3),
(c) variants where created space takes no energy from matter ('free'), (d) evaluation of the Pantheon+ optimum on the other samples."""
import numpy as np, math, json, sys, os, time
from scipy.optimize import minimize
from scipy.interpolate import interp1d
from scipy.integrate import solve_ivp, quad
from multiprocessing import Pool
D=sys.argv[1].rstrip('/')+'/'; OUT=sys.argv[2]
CK=2997.92458; TU=9.7779
def load_sn(name):
    S=D+'sn/'
    if name=='pantheon':
        rows=[l.split() for l in open(D+'pp.dat')]; h_=rows[0]; rows=rows[1:]
        col=lambda n: np.array([float(r[h_.index(n)]) for r in rows])
        zhd=col('zHD'); mb=col('m_b_corr'); zhel=col('zHEL')
        cov=np.loadtxt(D+'pp.cov',skiprows=1).reshape(1701,1701); msk=(zhd>0.01)
        return zhd[msk],zhel[msk],mb[msk],np.linalg.inv(cov[np.ix_(msk,msk)])
    if name=='union3':
        d=np.loadtxt(S+'Union3/lcparam_full.txt',usecols=(1,2,4)); c=np.loadtxt(S+'Union3/mag_covmat.txt',skiprows=1).reshape(22,22)
        return d[:,0],d[:,1],d[:,2],np.linalg.inv(c)
    if name=='desy5':
        d=np.genfromtxt(S+'DESY5/DES-SN5YR_HD.csv',delimiter=',',names=True)
        c=np.loadtxt(S+'DESY5/covsys_000.txt',skiprows=1).reshape(len(d),len(d))+np.diag(d['MUERR_FINAL']**2)
        return d['zHD'],d['zHEL'],d['MU'],np.linalg.inv(c)
    if name=='dovekie':
        d=np.genfromtxt(S+'DES-Dovekie/DES-Dovekie_HD.csv',delimiter=',',names=True); n=len(d)
        p=np.load(S+'DES-Dovekie/covtot_inv_000.npz')['cov']; ci=np.zeros((n,n)); ci[np.triu_indices(n)]=p; ci=ci+ci.T-np.diag(np.diag(ci))
        return d['zHD'],d['zHEL'],d['MU'],ci
    raise ValueError(name)
SNNAMES=['pantheon','union3','dovekie','desy5']; SND={}
for nme in SNNAMES:
    zs,zsh,mbs,Ci=load_sn(nme); one=np.ones(len(zs)); Ci1=Ci@one; SND[nme]=(zs,zsh,mbs,Ci,Ci1,float(one@Ci1))
bz=[];bv=[];bt=[]
for l in open(D+'desi_mean.txt'):
    if l[0]=='#':continue
    a=l.split(); bz.append(float(a[0]));bv.append(float(a[1]));bt.append(a[2])
bz=np.array(bz);bv=np.array(bv);bCi=np.linalg.inv(np.loadtxt(D+'desi_cov.txt'))
cm=np.array([1.7502,301.471,0.02236]); cs_=np.array([0.0046,0.090,0.00015])
cc=np.array([[1,0.46,-0.66],[0.46,1,-0.33],[-0.66,-0.33,1]]); cCi=np.linalg.inv(cc*np.outer(cs_,cs_))
OR=4.184e-5; ZMAX=30.0; NU=300
U=np.linspace(math.log(1+ZMAX),0,NU+1); UL=U.tolist()
def psi(z): return (1+z)**2.7/(1+((1+z)/2.9)**5.6)
PS0=psi(0.0)
def past(wm,al,ga,n,kind,exchange=True):
    m=wm*(1+ZMAX)**3; x=0.0; M=0.0; out=[(m,x,M)]
    def rhs(u,m,x,M):
        z=math.expm1(u); o=1+z; E2=m+OR*o**4+x
        if E2<=0 or m<=0: raise ValueError
        E=math.sqrt(E2); ps=o**CLK[0]/(1+(o/CLK[1])**CLK[2])
        if kind=='prop': sink=ga*x
        elif kind=='cum': sink=ga*M
        elif kind=='cumdil': sink=ga*M*o**3
        else: sink=ga
        Q=al*ps*o**n-sink
        return (3*m+Q/E if exchange else 3*m), -Q/E, -ps/E
    for i in range(NU):
        hh=UL[i+1]-UL[i]; u=UL[i]
        a1,b1,c1=rhs(u,m,x,M); a2,b2,c2=rhs(u+hh/2,m+hh*a1/2,x+hh*b1/2,M+hh*c1/2)
        a3,b3,c3=rhs(u+hh/2,m+hh*a2/2,x+hh*b2/2,M+hh*c2/2); a4,b4,c4=rhs(u+hh,m+hh*a3,x+hh*b3,M+hh*c3)
        m+=hh*(a1+2*a2+2*a3+a4)/6; x+=hh*(b1+2*b2+2*b3+b4)/6; M+=hh*(c1+2*c2+2*c3+c4)/6; out.append((m,x,M))
    o=np.array(out); z=np.expm1(U)
    return np.sqrt(o[:,0]+OR*(1+z)**4+o[:,1]), o
def ie_at(eu,z): return 1/float(eu(math.log1p(z)))
def observables(e_u,wm,wb,sn):
    zs,zsh,mbs,Ci,Ci1,s11=SND[sn]
    eu=interp1d(U[::-1],e_u[::-1],kind='cubic'); hh=float(e_u[-1])
    zg=np.concatenate([[0],np.expm1(np.linspace(math.log(1.0005),math.log(1+ZMAX),900))])
    ie=1/eu(np.log1p(zg)); I=np.concatenate([[0],np.cumsum(np.diff(zg)*(ie[1:]+ie[:-1])/2)])
    DM=interp1d(zg,I,kind='cubic')
    g1=0.0783*wb**-0.238/(1+39.5*wb**0.763); g2=0.560/(1+21.1*wb**1.81)
    zst=1048*(1+0.00124*wb**-0.738)*(1+g1*wm**g2)
    eh=lambda z: math.sqrt(wm*(1+z)**3+OR*(1+z)**4)
    Ist=I[-1]+quad(lambda z:1/eh(z),ZMAX,zst)[0]
    Rb=lambda z: 31500*wb*(2.7255/2.7)**-4/(1+z)
    rs=quad(lambda a: 1/(a*a*eh(1/a-1)*math.sqrt(3*(1+Rb(1/a-1)))),0,1/(1+zst),epsabs=1e-12)[0]
    cmb=np.array([math.sqrt(wm)*Ist, math.pi*Ist/rs, wb])
    rd=147.05*(wb/0.02236)**-0.13*(wm/0.1432)**-0.23
    q=CK/rd
    th=np.array([q*DM(z) if t.startswith('DM') else q*ie_at(eu,z) if t.startswith('DH') else q*(z*DM(z)**2*ie_at(eu,z))**(1/3) for z,t in zip(bz,bt)])
    r=bv-th; cb=float(r@bCi@r)
    d=mbs-5*np.log10((1+zsh)*DM(zs)); csn=float(d@Ci@d-(d@Ci1)**2/s11)
    rc=cmb-cm; ccm=float(rc@cCi@rc)
    return cb,csn,ccm,hh
def e_fluid(wm,wx,w0=-1.0,wa=0.0):
    z=np.expm1(U); return np.sqrt(wm*(1+z)**3+OR*(1+z)**4+wx*(1+z)**(3*(1+w0+wa))*np.exp(-3*wa*z/(1+z)))
def M_lcdm(p): return e_fluid(p[0],p[2]),p[0],p[1],None
def M_w0wa(p): return e_fluid(p[0],p[2],p[3],p[4]),p[0],p[1],None
def M_int(n,kind,exchange=True):
    def f(p):
        e,o=past(p[0],math.exp(p[2]),math.exp(p[3]) if len(p)>3 else 0.0,n,kind,exchange); return e,p[0],p[1],o
    return f
L=math.log; B=[0.143,0.02236]
MODELS={
 'LCDM':(M_lcdm,[B+[0.32]]),
 'w0wa':(M_w0wa,[B+[0.32,-0.85,-0.5],B+[0.32,-0.7,-1.0]]),
 'solo':(M_int(3,'cum'),[B+[L(0.002)]]),
 'cum':(M_int(3,'cum'),[B+[L(0.0023),L(0.0107)],B+[L(0.003),L(0.03)]]),
 'prop':(M_int(3,'prop'),[B+[L(0.0023),L(0.17)],B+[L(0.004),L(0.5)]]),
 'const':(M_int(3,'const'),[B+[L(0.0023),L(0.055)],B+[L(0.003),L(0.15)]]),
 'cumdil':(M_int(3,'cumdil'),[B+[L(0.0023),L(0.0107)],B+[L(0.003),L(0.03)],B+[L(0.004),L(0.003)],B+[L(0.006),L(0.06)]]),
 'cum_free':(M_int(3,'cum',False),[B+[L(0.0023),L(0.0107)],B+[L(0.003),L(0.03)],B+[L(0.0015),L(0.005)]]),
 'cumdil_free':(M_int(3,'cumdil',False),[B+[L(0.0023),L(0.0107)],B+[L(0.003),L(0.03)],B+[L(0.004),L(0.003)]]),
}
def total(mk,p,sn,parts=False):
    try:
        e,wm,wb,o=mk(p)
        if not np.all(np.isfinite(e)) or wm<=0.05 or wm>0.3 or wb<0.015 or wb>0.03: return 1e9
        cb,csn,ccm,hh=observables(e,wm,wb,sn)
    except (ValueError,FloatingPointError,OverflowError): return 1e9
    return (cb,csn,ccm,hh,o) if parts else cb+csn+ccm
def fitmodel(mk,starts,sn):
    best=None
    for s in starts:
        F=lambda v: total(mk,v,sn)
        r=minimize(F,list(s),method='Nelder-Mead',options=dict(xatol=1e-5,fatol=1e-3,maxiter=5000,adaptive=True))
        r=minimize(F,r.x,method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-4,maxiter=5000,adaptive=True))
        if best is None or r.fun<best.fun: best=r
    return best
def future(p,n,kind,o,hh,tmax=250):
    al=math.exp(p[2]); ga=math.exp(p[3]); m0,x0,M0=o[-1]; k=2.7*hh
    def f(t,y):
        a,v,m,x,M=y; ps=PS0*math.exp(-k*t)
        sink=ga*x if kind=='prop' else ga*M if kind=='cum' else ga*M*a**-3 if kind=='cumdil' else ga
        Q=al*ps*a**-n-sink
        return [v, a*(-m/2-OR/a**4+x), -3*(v/a)*m-Q, Q, ps]
    turn=lambda t,y:y[1]; turn.direction=-1
    crunch=lambda t,y:y[0]-0.02; crunch.terminal=True; crunch.direction=-1
    xz=lambda t,y:y[3]; xz.direction=-1
    s=solve_ivp(f,[0,tmax/TU],[1.0,hh,m0,x0,M0],events=[turn,crunch,xz],rtol=1e-9,atol=1e-12,max_step=0.05)
    g=lambda e: float(e[0])*TU if len(e) else None
    return dict(t_turn_Gyr=g(s.t_events[0]),t_crunch_Gyr=g(s.t_events[1]),t_x_zero_Gyr=g(s.t_events[2]),a_end=float(s.y[0,-1]),t_end_Gyr=float(s.t[-1]*TU))
def run(task):
    sn,name=task; mk,starts=MODELS[name]; t0=time.time()
    b=fitmodel(mk,starts,sn); cb,csn,ccm,hh,o=total(mk,b.x,sn,True)
    R=dict(sn=sn,model=name,p=[float(a) for a in b.x],chi2=float(b.fun),bao=cb,snchi=csn,cmb=ccm,h=hh,npar=len(b.x),sec=round(time.time()-t0,1))
    if o is not None:
        z=np.expm1(U); R.update(Om0=float(o[-1,0]/hh**2),Ox0=float(o[-1,1]/hh**2),z_xmax=float(z[int(np.argmax(o[:,1]))]),
                 m_ratio=float(o[-1,0]/b.x[0]))
        xi=interp1d(U[::-1],o[::-1,1]); R['x_ratio']=[round(float(xi(math.log1p(zz))/o[-1,1]),3) for zz in (0,0.25,0.5,1,1.5,2,3,5)]
        if len(b.x)>3 and name in ('cum','cumdil','prop','const'):
            try: R['future']=future(b.x,3,name,o,hh)
            except Exception as ex: R['future']=dict(err=str(ex)[:80])
    return R

CLK=[2.7,2.9,5.6]
def run_clock(task):
    sn,pb,kind=task; CLK[0],CLK[1],CLK[2]=2.7,pb,5.6
    mk=M_int(3,kind)
    # coarse grid in (ln alpha, ln gamma) to find starting points for any clock
    G=[]
    for la in np.linspace(math.log(1e-6),math.log(0.05),16):
        for lg in np.linspace(math.log(1e-4),math.log(2.0),12):
            G.append((total(mk,[0.143,0.02236,la,lg],sn),la,lg))
    G.sort(); starts=[[0.143,0.02236,g[1],g[2]] for g in G[:3]]
    b=fitmodel(mk,starts,sn); cb,csn,ccm,hh,o=total(mk,b.x,sn,True)
    z=np.expm1(U); zz=np.linspace(0,12,2401); w=zz**0; ps=(1+zz)**2.7/(1+((1+zz)/pb)**5.6)
    return dict(sn=sn,pb=pb,kind=kind,chi2=float(b.fun),p=[float(a) for a in b.x],h=hh,Om0=float(o[-1,0]/hh**2),
                z_peak_comoving=float(zz[int(np.argmax(ps))]),z_xmax=float(z[int(np.argmax(o[:,1]))]))
if __name__=='__main__':
    tasks=[(sn,pb,'cum') for sn in ('pantheon','union3','dovekie') for pb in (1.3,1.6,2.0,2.4,2.9,3.2,3.6,4.2,5.0,6.5,9.0,14.0)]
    with Pool(4) as pool: res=pool.map(run_clock,tasks,chunksize=1)
    json.dump(res,open(OUT,'w'),indent=1); print('done',len(res))

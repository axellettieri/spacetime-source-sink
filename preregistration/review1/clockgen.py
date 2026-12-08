import sys; sys.path.insert(0,'/tmp/referee')
from model import *
# fine nu-table for the ST and PS cumulative fractions
_NU=np.linspace(0.0,12.0,6001)
def _cum(kind):
    if kind=='st':
        f=np.array([fST(n) if n>0 else 0.0 for n in _NU]); f[0]=f[1]*0  # integrable singularity at 0 handled by quad below
        out=np.array([fST_int(n) if n>1e-6 else 1.0 for n in _NU])
    else:
        out=np.array([fPS_int(n) for n in _NU])
    return out
_CUM={'st':_cum('st'),'ps':_cum('ps')}
def Fnu(nu,kind='st'): return np.interp(nu,_NU,_CUM[kind])
def fnu(nu,kind='st'):
    if kind=='st': return np.array([fST(n) for n in np.atleast_1d(nu)])
    return np.sqrt(2/np.pi)*np.exp(-np.atleast_1d(nu)**2/2)

def clock_from_class(c, zmaxpk, kmax, mfac=1.0, kind='st', rho_choice='z', Mform='H', Dsource='pk', zgrid=None, verbose=False):
    """Compute F(z), dF/dlna for a computed CLASS instance c (ivac or LCDM).
    rho_choice: 'z' -> comoving rho_cb at the epoch; 'today' -> rho_cb(z=0) comoving; 'early' -> omega_b+omega_cdm(early)
    Mform: 'H' exact virial with H(z); 'BLtoday' B-L formula with Omega_m today of the model
    Dsource: 'pk' sigma(M,z) directly from P_cb(k,z); 'bgD' sigma(M,z=zref)*D_bg(z)/D_bg(zref) using CLASS background D"""
    h=c.h(); bg=c.get_background()
    zb=bg['z'][::-1]; Hb=bg['H [1/Mpc]'][::-1]*299792.458
    rcb=(bg['(.)rho_cdm']+bg['(.)rho_b'])[::-1]; rcrit=bg['(.)rho_crit'][::-1]
    Omz=interp1d(zb,rcb/rcrit); Hz=interp1d(zb,Hb); rcb_com=interp1d(zb,rcb*(1+zb)**-3)
    Dbg=interp1d(zb,bg['gr.fac. D'][::-1])
    # conversion: CLASS rho (Mpc^-2) -> M_sun/Mpc^3 : rho_crit0 = 2.775e11 h^2 M_sun/Mpc^3 corresponds to H0^2
    H0c=bg['H [1/Mpc]'][-1]; conv=2.775e11*h*h/H0c**2
    if zgrid is None: zgrid=np.concatenate([np.geomspace(zmaxpk,0.05,60)-0.0,[0.03,0.0]])
    k=np.geomspace(1e-4,kmax,2500)
    nus=[]
    for z in zgrid:
        om=float(Omz(z))
        if Mform=='H': M=Mcool_H(z,float(Hz(z)),om)*mfac
        else:
            Om0=float(Omz(0.)); M=Mcool_BL(z,Om0,om,h)*mfac
        if rho_choice=='z': rho=float(rcb_com(z))*conv
        elif rho_choice=='today': rho=float(rcb_com(0.))*conv
        else: rho=2.775e11*(c.pars['omega_b']+c.pars['omega_cdm']) if 'omega_cdm' in c.pars else float(rcb_com(zgrid[0]))*conv
        R=(3*M/(4*math.pi*rho))**(1/3)
        if Dsource=='pk':
            P=np.array([c.pk_cb_lin(kk,z) for kk in k]); s=sigma_of_R(k,P,R)
        else:
            P=np.array([c.pk_cb_lin(kk,zgrid[0]) for kk in k]); s=sigma_of_R(k,P,R)*float(Dbg(z))/float(Dbg(zgrid[0]))
        nus.append(DC/s)
    nus=np.array(nus); lna=-np.log1p(zgrid)
    sp=PchipInterpolator(lna,np.log(nus))
    return lna,nus,sp

def table_from_nu(sp, lna_lo, kind='st', n=4000, lna_hi=0.05):
    lna=np.linspace(lna_lo,lna_hi,n)
    lnu=sp(np.minimum(lna,sp.x[-1])) if False else sp(lna, extrapolate=True)
    nu=np.exp(lnu); dlnu=sp.derivative()(lna, extrapolate=True)
    F=Fnu(nu,kind); dF=-fnu(nu,kind)*nu*dlnu
    F[0]=0.0; dF[0]=0.0   # exact zeros before the table start (patch holds the first row constant)
    return lna,F,dF

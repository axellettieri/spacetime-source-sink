import numpy as np, math, time
from scipy.integrate import quad
from scipy.special import erfc
from classy import Class

A_ST,a_ST,p_ST=0.3222,0.707,0.3
DC=1.686
def fST_int(numin):
    f=lambda nu: A_ST*math.sqrt(2*a_ST/math.pi)*(1+(a_ST*nu*nu)**(-p_ST))*math.exp(-a_ST*nu*nu/2)
    return quad(f,numin,np.inf,limit=200)[0]
def fST(nu): return A_ST*math.sqrt(2*a_ST/math.pi)*(1+(a_ST*nu*nu)**(-p_ST))*math.exp(-a_ST*nu*nu/2)
def fPS_int(numin): return float(erfc(numin/math.sqrt(2)))

def Mcool_BL(z,Om0,Omz,h,T=1e4,mu=1.22):
    d=Omz-1; Dc=18*math.pi**2+82*d-39*d*d
    return 1e8/h*(mu/0.6)**-1.5*(Om0*Dc/(Omz*18*math.pi**2))**-0.5*(T/1.98e4)**1.5*((1+z)/10)**-1.5  # M_sun (h^-1 M_sun * 1/h -> M_sun)
def Mcool_H(z,Hz_kms,Omz,T=1e4,mu=1.22):
    # exact virial form: M = 1e8 * 10^1.5 * (100/H(z)) * (mu/.6)^-1.5 (Dc/18pi^2)^-.5 (T/1.98e4)^1.5  [M_sun]
    d=Omz-1; Dc=18*math.pi**2+82*d-39*d*d
    return 1e8*10**1.5*(100.0/Hz_kms)*(mu/0.6)**-1.5*(Dc/(18*math.pi**2))**-0.5*(T/1.98e4)**1.5

def sigma_of_R(kh,Pk,R):  # kh in 1/Mpc, Pk in Mpc^3, R in Mpc
    x=kh*R; W=3*(np.sin(x)-x*np.cos(x))/x**3
    lk=np.log(kh); return math.sqrt(np.trapezoid(kh**3*Pk/(2*math.pi**2)*W*W,lk))

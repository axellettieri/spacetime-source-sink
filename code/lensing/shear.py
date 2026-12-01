"""Cosmic-shear prediction for the source-sink model and its 'LCDM-equivalent' S8.
For a survey (DES Y6-like, KiDS-Legacy-like) we compute tomographic shear spectra C_l^{ij} (Limber) with CLASS
(non-linear HMcode). Then we look for the LCDM model (varying A_s and omega_cdm) whose spectra best match ours,
with a Gaussian covariance (cosmic variance + shape noise): its S8 is what a LCDM analysis of that survey would
measure if the universe followed our model. That number can be compared directly with the published S8."""
import math, numpy as np
from classy import Class
from scipy.optimize import minimize
CLOCK = '/home/claude/spacetime-source-sink/code/cobaya/clock_fine.dat'
SURVEYS = {   # approximate tomographic bins (Gaussian n(z)), galaxy density per arcmin^2, area
  'DES Y6':      dict(zm=[0.32, 0.52, 0.74, 0.95], sz=[0.11, 0.12, 0.13, 0.17], ngal=8.3, area=4400., lmax=1200),
  'KiDS-Legacy': dict(zm=[0.26, 0.40, 0.56, 0.79, 0.98, 1.21], sz=[0.10, 0.11, 0.12, 0.13, 0.15, 0.20], ngal=8.8, area=1347., lmax=1500)}
ELL = np.unique(np.geomspace(30, 1500, 24).astype(int))
COMMON = dict(N_ur=2.0328, N_ncdm=1, m_ncdm=0.06, output='mPk', non_linear='hmcode', z_max_pk=3.5, **{'P_k_max_1/Mpc': 15.})

def spectra(c, surveys):
    bg = c.get_background(); z = bg['z'][::-1]; chi = bg['comov. dist.'][::-1]
    rhom = (bg['(.)rho_b'] + bg['(.)rho_cdm'] + bg.get('(.)rho_ncdm[0]', 0*bg['z']))[::-1]
    zz = np.linspace(0.005, 3.0, 300); cz = np.interp(zz, z, chi); rz = np.interp(zz, z, rhom); a = 1 / (1 + zz)
    dchi = np.gradient(cz)
    out = {}
    for name, s in surveys.items():
        W = []
        for zm, sz in zip(s['zm'], s['sz']):
            n = np.exp(-0.5 * ((zz - zm) / sz) ** 2); n /= np.trapezoid(n, cz)            # n(chi)
            g = np.array([np.trapezoid((n * (cz - x) / cz)[cz > x], cz[cz > x]) if x < cz[-1] else 0 for x in cz])
            W.append(1.5 * rz * a * a * cz * g)
        W = np.array(W); nb = len(W)
        P = np.array([[c.pk((l + 0.5) / x, zv) if (l + 0.5) / x < 14 else 0. for x, zv in zip(cz, zz)] for l in ELL])
        C = np.zeros((len(ELL), nb, nb))
        for i in range(nb):
            for j in range(i, nb):
                C[:, i, j] = C[:, j, i] = np.trapezoid(W[i] * W[j] / cz ** 2 * P, cz, axis=1)
        out[name] = C
    return out

def s8_of(c):
    bg = c.get_background()
    Om = (bg['(.)rho_b'][-1] + bg['(.)rho_cdm'][-1] + bg.get('(.)rho_ncdm[0]', [0])[-1]) / bg['(.)rho_crit'][-1]
    return c.sigma8() * math.sqrt(Om / 0.3), Om

def cov_inv(C, s):
    nb = C.shape[1]; fsky = s['area'] / 41253.; nbar = s['ngal'] / nb * (60 * 180 / math.pi) ** 2; N = 0.26 ** 2 / nbar
    Ct = C + N * np.eye(nb)[None]; dl = np.gradient(ELL.astype(float)); ok = ELL <= s['lmax']
    iu = np.triu_indices(nb); inv = []
    for k in range(len(ELL)):
        pairs = list(zip(*iu)); M = np.zeros((len(pairs), len(pairs)))
        for p, (i, j) in enumerate(pairs):
            for q, (m, n) in enumerate(pairs):
                M[p, q] = (Ct[k, i, m] * Ct[k, j, n] + Ct[k, i, n] * Ct[k, j, m]) / ((2 * ELL[k] + 1) * dl[k] * fsky)
        inv.append(np.linalg.inv(M) if ok[k] else np.zeros_like(M))
    return inv, iu

def chi2(Ca, Cb, inv, iu):
    return sum(float((Ca[k][iu] - Cb[k][iu]) @ inv[k] @ (Ca[k][iu] - Cb[k][iu])) for k in range(len(ELL)))

def run(pars):
    c = Class(); c.set(dict(COMMON, **pars)); c.compute(); return c

def lcdm(logA, wc, base):
    return run(dict(omega_b=base['omega_b'], omega_cdm=wc, h=base['h'], n_s=base['n_s'], A_s=1e-10 * math.exp(logA), tau_reio=base['tau_reio']))

def equivalent_s8(target, base):
    """fit LCDM (logA, omega_cdm) to the target spectra for each survey; return equivalent S8 and Omega_m"""
    res = {}
    for name, s in SURVEYS.items():
        inv, iu = cov_inv(target[name], s)
        def f(x):
            c = lcdm(x[0], x[1], base); v = chi2(spectra(c, {name: s})[name], target[name], inv, iu); c.struct_cleanup(); return v
        r = minimize(f, [base['logA'], base['omega_cdm']], method='Nelder-Mead', options=dict(xatol=1e-4, fatol=1e-3, maxiter=80))
        c = lcdm(r.x[0], r.x[1], base); S8, Om = s8_of(c); c.struct_cleanup()
        res[name] = dict(S8=S8, Om=Om, chi2=r.fun)
    return res

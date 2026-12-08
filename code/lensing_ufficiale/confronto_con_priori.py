"""Like-for-like model comparison at the minima: chi2 of the likelihoods PLUS the chi2 of the Gaussian nuisance
priors (Planck calibrations, KiDS n(z)/IA, DES shear calibration/n(z)/IA, identical for all models), minus only the
normalisation constants of the uniform priors on the model-specific parameters (which differ between models).
2*minuslogpost = chi2 + chi2_gauss + 2*sum(ln range_uniform) + common constants.
Usage: python confronto_con_priori.py   (reads minimi/*.minimum.txt)"""
import math
import numpy as np
from scipy.stats import chi2 as C, norm

U = {'lcdm': 2 * math.log(30), 'ivac': 2 * math.log(7 * 6), 'w0wa': 2 * math.log(30 * 2 * 5)}  # H0; ln a, ln g; H0, w0, wa
SETS = {'no lensing (v1.2)': ('lcdm', 'w0wa', 'ivac'),
        'lensing, Pantheon+': ('lcdm_mincat', 'w0wa_giro3', 'ivac_mincat'),
        'lensing, Pantheon+ (earlier minima)': ('lcdm_giro3', 'w0wa_giro3', 'ivac_nbk2'),
        'lensing, Union3': ('lcdm_sn_union3', 'w0wa_sn_union3', 'ivac_sn_union3'),
        'lensing, DES-Dovekie': ('lcdm_sn_desdovekie', 'w0wa_sn_desdovekie', 'ivac_sn_desdovekie'),
        'lensing, DESY5 (original calibration)': ('lcdm_sn_desy5', 'w0wa_sn_desy5', 'ivac_sn_desy5')}


def rd(name):
    f = f'minimi/{name}.minimum.txt'
    h = open(f).readline().lstrip('#').split()
    return dict(zip(h, np.loadtxt(f, ndmin=2)[0]))


def sig(d, k):
    return norm.isf(C.sf(-d, k) / 2) if d < 0 else 0.


print('%-38s %22s %22s %30s' % ('', 'chi2 only (w0wa, model)', 'with priors: w0wa (2p)', 'model (1p / 2p incl. threshold)'))
for name, (l, w, i) in SETS.items():
    R = {k: rd(k) for k in (l, w, i)}
    eff = {k: 2 * R[k]['minuslogpost'] - U[m] for k, m in ((l, 'lcdm'), (w, 'w0wa'), (i, 'ivac'))}
    dW, dI = eff[w] - eff[l], eff[i] - eff[l]
    print('%-38s %10.2f %10.2f %12.2f (%.1fs) %12.2f (%.1fs / %.1fs)' % (
        name, R[w]['chi2'] - R[l]['chi2'], R[i]['chi2'] - R[l]['chi2'], dW, sig(dW, 2), dI, sig(dI, 1), sig(dI, 2)))

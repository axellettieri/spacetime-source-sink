"""Quick look: chi^2 of the weak-lensing data at the best fit of each model found WITHOUT lensing (code/finali).
Cosmology fixed at that best fit; only the lensing nuisance parameters (and log10 T_AGN) are optimised, with
their official priors. This is NOT the final comparison (the cosmology would shift to accommodate lensing), but
it shows immediately whether a model is in trouble with the lensing data.
Usage: python profilo_rapido.py <model: lcdm|w0wa|ivac> <kids|des|both>"""
import sys, numpy as np
from scipy.optimize import minimize
from cobaya.model import get_model

model, which = sys.argv[1], sys.argv[2]
MIN = '../finali/catene/%s.minimum' % model
vals = {}
for line in open(MIN):
    p = line.split()
    if len(p) >= 3 and p[0].isdigit():
        vals[p[2]] = float(p[1])

extra = {'N_ur': 2.0328, 'N_ncdm': 1, 'm_ncdm': 0.06, 'non_linear': 'hmcode',
         'hmcode_version': '2020_baryonic_feedback', 'nonlinear_min_k_max': 60.}
cosmo = {k: vals[k] for k in ('n_s', 'omega_b', 'omega_cdm', 'tau_reio')}
cosmo['A_s'] = 1e-10 * np.exp(vals['logA'])
if model == 'ivac':
    theory = {'ivac_theory.ivac_classy': {'python_path': '../cobaya', 'clock_file': '../cobaya/clock_fine.dat',
                                          'extra_args': extra}}
    cosmo.update(ivac_alpha=np.exp(vals['logalpha']), ivac_gamma=np.exp(vals['loggamma']))
else:
    theory = {'ivac_theory.classy_bg': {'python_path': '../cobaya', 'extra_args': dict(extra)}}
    cosmo['H0'] = vals['H0']
    if model == 'w0wa':
        theory['ivac_theory.classy_bg']['extra_args'].update(Omega_Lambda=0, use_ppf='yes')
        cosmo.update(w0_fld=vals['w0_fld'], wa_fld=vals['wa_fld'])

like, nuis = {}, {}
if which in ('kids', 'both'):
    like['shear_like.KiDSLegacy'] = {'python_path': '.', 'data_file': 'dati/kids_legacy_cosebis.npz'}
    d = np.load('dati/kids_legacy_cosebis.npz')
    for i, mu in enumerate(d['dz_uncorr_mean']):
        nuis['kids_dz%d_u' % (i + 1)] = mu
    for i, mu in enumerate(d['ia_uncorr_mean']):
        nuis['kids_ia%d_u' % (i + 1)] = mu
if which in ('des', 'both'):
    like['shear_like.DESY6Shear'] = {'python_path': '.', 'data_file': 'dati/des_y6_shear.npz'}
    for i in range(1, 5):
        nuis['des_m%d_u' % i] = 0.
    for i in range(7):
        nuis['des_u%d_u' % i] = 0.
    nuis['des_a1'] = 0.3
    nuis['des_alpha1'] = 0.

params = dict(cosmo)
params['log10T_heat_hmcode'] = {'prior': {'min': 7.3, 'max': 8.3}}
for k, mu in nuis.items():
    if k in ('des_a1',):
        params[k] = {'prior': {'min': -1., 'max': 3.}}
    elif k == 'des_alpha1':
        params[k] = {'prior': {'dist': 'norm', 'loc': 0., 'scale': 3.}}
    else:
        params[k] = {'prior': {'dist': 'norm', 'loc': mu, 'scale': 1.}}
m = get_model({'theory': theory, 'likelihood': like, 'params': params})
names = list(m.parameterization.sampled_params())

def chi2_like(x):
    lp = m.logposterior(dict(zip(names, x)), make_finite=True)
    return -2 * sum(lp.loglikes), -2 * lp.logpost

best = None
for T in (7.4, 7.8, 8.2):
    x0 = np.array([T if n == 'log10T_heat_hmcode' else nuis[n] for n in names])
    r = minimize(lambda x: chi2_like(x)[1], x0, method='Powell', options=dict(maxfev=6000, xtol=1e-3, ftol=1e-4))
    if best is None or r.fun < best.fun:
        best = r
cl, cp = chi2_like(best.x)
like_parts = m.logposterior(dict(zip(names, best.x))).loglikes
print('%s @ best fit without lensing: chi2(lensing) = %.2f   [%s]   (-2 ln posterior incl. nuisance priors %.2f)'
      % (model, cl, ', '.join('%s %.2f' % (k.split('.')[-1], -2 * v) for k, v in zip(like, like_parts)), cp))
print('  log10 T_AGN = %.2f' % dict(zip(names, best.x))['log10T_heat_hmcode'])

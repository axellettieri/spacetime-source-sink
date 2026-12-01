"""Build <model>_<surveys>.yaml from the final-analysis input <model>.yaml: same data plus weak lensing of
KiDS-Legacy (COSEBIs) and/or DES Y6 (xi+/-), HMcode 2020 with baryonic feedback (log10 T_AGN free) and the
lensing nuisance parameters with their official priors. The sampler is the minimizer, started from the best fit
without lensing (catene/<model>.minimum).
Usage (in the run folder on ai-one): python prepara_yaml.py <kids|des|both> lcdm w0wa ivac
Results in catene/<model>_<kids|des|both>.*"""
import sys, os, yaml, numpy as np

which = sys.argv[1]
for model in sys.argv[2:]:
    info = yaml.safe_load(open(f'{model}.yaml'))
    th = info['theory']
    if 'classy' in th:                                  # LCDM, w0wa: classy plus the rho_m(z) product
        th['ivac_theory.classy_bg'] = dict(th.pop('classy'), python_path='.')
    tname = next(iter(th))
    th[tname]['extra_args'].update(hmcode_version='2020_baryonic_feedback', nonlinear_min_k_max=60.)
    best = {}
    for line in open(f'catene/{model}.minimum'):
        p = line.split()
        if len(p) >= 3 and p[0].isdigit():
            best[p[2]] = float(p[1])
    P = info['params']
    for k, v in P.items():                              # start from the best fit without lensing
        if isinstance(v, dict) and 'prior' in v and k in best:
            v['ref'] = {'dist': 'norm', 'loc': best[k], 'scale': abs(v.get('proposal', 0.01)) * 0.1}
    P['log10T_heat_hmcode'] = {'prior': {'min': 7.3, 'max': 8.3}, 'ref': 7.8, 'proposal': 0.1,
                               'latex': r'\log_{10} T_\mathrm{AGN}'}
    use_kids, use_des = which in ('kids', 'both'), which in ('des', 'both')
    if use_kids:
        k = np.load('dati_lente/kids_legacy_cosebis.npz')
        for i, mu in enumerate(k['dz_uncorr_mean']):
            P['kids_dz%d_u' % (i + 1)] = {'prior': {'dist': 'norm', 'loc': float(mu), 'scale': 1.}, 'ref': float(mu),
                                          'proposal': 0.5}
        for i, mu in enumerate(k['ia_uncorr_mean']):
            P['kids_ia%d_u' % (i + 1)] = {'prior': {'dist': 'norm', 'loc': float(mu), 'scale': 1.}, 'ref': float(mu),
                                          'proposal': 0.5}
        info['likelihood']['shear_like.KiDSLegacy'] = {'python_path': '.',
                                                       'data_file': 'dati_lente/kids_legacy_cosebis.npz'}
    if use_des:
        for i in range(1, 5):
            P['des_m%d_u' % i] = {'prior': {'dist': 'norm', 'loc': 0., 'scale': 1.}, 'ref': 0., 'proposal': 0.5}
        for i in range(7):
            P['des_u%d_u' % i] = {'prior': {'dist': 'norm', 'loc': 0., 'scale': 1.}, 'ref': 0., 'proposal': 0.5}
        P['des_a1'] = {'prior': {'min': -1., 'max': 3.}, 'ref': 0.3, 'proposal': 0.2}
        P['des_alpha1'] = {'prior': {'dist': 'norm', 'loc': 0., 'scale': 3.}, 'ref': 0., 'proposal': 0.5}
        info['likelihood']['shear_like.DESY6Shear'] = {'python_path': '.', 'data_file': 'dati_lente/des_y6_shear.npz'}
    # scales for the minimizer: the proposal covariance learned by the chains without lensing (lensing nuisance
    # parameters not in it take their 'proposal' width)
    cov = next((c for c in (f'catene/{model}.covmat', f'{model}.covmat') if os.path.exists(c)), None)
    info['sampler'] = {'minimize': dict({'method': 'bobyqa', 'best_of': 1}, **({'covmat': cov} if cov else {}))}
    info['output'] = f'catene/{model}_{which}'
    yaml.safe_dump(info, open(f'{model}_{which}.yaml', 'w'), sort_keys=False)
    print('written', f'{model}_{which}.yaml')

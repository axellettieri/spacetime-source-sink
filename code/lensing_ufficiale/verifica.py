"""Check of the shear likelihoods against the official KiDS-Legacy chain: at the best-fit point of the published
LCDM COSEBIs chain we compute chi^2 with our code (CLASS + HMcode 2020) and compare with the chain's own value.
Usage: python verifica.py <KiDS chain file>"""
import sys, os, numpy as np
TH = '.' if os.path.exists('ivac_theory.py') else '../cobaya'
DATA = 'dati_lente' if os.path.isdir('dati_lente') else 'dati'
from cobaya.model import get_model

ch = np.loadtxt(sys.argv[1])
names = open(sys.argv[1]).readline()[1:].split()
col = {n: i for i, n in enumerate(names)}
loglike = ch[:, col['post']] - ch[:, col['prior']]
b = ch[np.argmax(ch[:, col['post']])]
chi2_official = -2 * loglike[np.argmax(ch[:, col['post']])]
g = lambda n: b[col[n]]
h = g('cosmological_parameters--h0')
info = {
    'theory': {'ivac_theory.classy_bg': {'python_path': TH, 'extra_args': {
        'N_ur': 2.0328, 'N_ncdm': 1, 'm_ncdm': 0.06, 'non_linear': 'hmcode', 'hmcode_version': '2020_baryonic_feedback',
        'tau_reio': 0.055, 'nonlinear_min_k_max': 60.}}},
    'likelihood': {'shear_like.KiDSLegacy': {'python_path': '.', 'data_file': DATA + '/kids_legacy_cosebis.npz'}},
    'params': dict({'omega_b': g('cosmological_parameters--ombh2'), 'omega_cdm': g('cosmological_parameters--omch2'),
                    'h': h, 'n_s': g('cosmological_parameters--n_s'), 'A_s': 1e-10 * np.exp(g('COSMOLOGICAL_PARAMETERS--A_S')),
                    'log10T_heat_hmcode': g('halo_model_parameters--log_t_agn')},
                   **{'kids_dz%d_u' % i: g('nofz_shifts--uncorr_bias_%d' % i) for i in range(1, 7)},
                   **{'kids_ia%d_u' % (i + 1): g('intrinsic_alignment_parameters--' + n) for i, n in enumerate(
                       ['uncorr_a', 'uncorr_beta'] + ['uncorr_log10_m_mean_%d' % k for k in range(1, 7)])}),
}
m = get_model(info)
ll = m.loglikes({})[0][0]
print('S8 official %.4f, sigma8 %.4f, Om %.4f' % (g('cosmological_parameters--s_8_input'), g('COSMOLOGICAL_PARAMETERS--SIGMA_8'),
                                                   g('COSMOLOGICAL_PARAMETERS--OMEGA_M')))
print('chi2 at the official best fit: official %.2f, ours %.2f  (126 data points)' % (chi2_official, -2 * ll))
if not np.isfinite(ll):
    L = m.likelihood['shear_like.KiDSLegacy']
    pv = {p: info['params'][p] for p in info['params'] if p.startswith('kids')}
    t = L.theory(pv); print('theory', t[:8], np.isnan(t).sum()); print('data', L.d['data'][:8])
    c = L._cosmo(); print({k: (np.isnan(v).sum() if hasattr(v, 'shape') else v) for k, v in c.items()}); print(c['D'][:5], c['rho'][:3])

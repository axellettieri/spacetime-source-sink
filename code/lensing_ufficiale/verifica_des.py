"""Check of the DES Y6 shear likelihood against the official DES Y6 cosmic-shear chain with NLA intrinsic
alignments (shear_nla_wolensbin2_lcdm_DV0723_R0723.txt, DES chain release): chi^2 of the data vector at several
points of the chain, ours vs the chain's DATA_VECTOR--2PT_CHI2.
Usage: python verifica_des.py <DES chain file> [n_points]"""
import sys, os, numpy as np
from cobaya.model import get_model
TH = '.' if os.path.exists('ivac_theory.py') else '../cobaya'
DATA = 'dati_lente' if os.path.isdir('dati_lente') else 'dati'
f = sys.argv[1]; npt = int(sys.argv[2]) if len(sys.argv) > 2 else 5
names = open(f).readline()[1:].split()
ch = np.loadtxt(f); col = {n: i for i, n in enumerate(names)}
order = np.argsort(-ch[:, col['post']])
# our analysis fixes m_nu = 0.06 eV: check at points of the chain with light neutrinos (m_nu < 0.12 eV)
light = [r for r in order[:6000] if ch[r, col['cosmological_parameters--mnu']] < 0.12]
rows = [light[i] for i in np.linspace(0, len(light) - 1, npt).astype(int)]
m = None
for r in rows:
    g = lambda n: ch[r, col[n]]
    h = g('cosmological_parameters--h0'); Om = g('cosmological_parameters--omega_m'); Ob = g('cosmological_parameters--omega_b')
    mnu = g('cosmological_parameters--mnu'); onu = mnu / 93.14 / h ** 2
    params = {'omega_b': Ob * h * h, 'omega_cdm': (Om - Ob - onu) * h * h, 'h': h, 'n_s': g('cosmological_parameters--n_s'),
              'A_s': 1e-9 * g('cosmological_parameters--a_s_1e9'), 'm_ncdm': mnu / 3, 'log10T_heat_hmcode': 7.7,
              'des_a1': g('intrinsic_alignment_parameters--a1'), 'des_alpha1': g('intrinsic_alignment_parameters--alpha1')}
    for i in range(1, 5):
        params['des_m%d_u' % i] = g('shear_calibration_parameters--m%d_uncorr' % i)
    for i in range(7):
        params['des_u%d_u' % i] = g('source_photoz_u--u_%d_uncorr' % i)
    if m is None:
        info = {'theory': {'ivac_theory.classy_bg': {'python_path': TH, 'extra_args': {
                    'N_ur': 0.00641, 'N_ncdm': 1, 'deg_ncdm': 3, 'non_linear': 'hmcode',
                    'hmcode_version': '2020_baryonic_feedback', 'tau_reio': 0.054, 'YHe': 0.245341, 'nonlinear_min_k_max': 60.}}},
                'likelihood': {'shear_like.DESY6Shear': {'python_path': '.', 'data_file': DATA + '/des_y6_shear.npz'}},
                'params': {k: {'prior': {'min': -100, 'max': 100}} for k in params}}
        m = get_model(info)
    ll = m.loglikes(params)[0][0]
    print('mnu %.3f  S8 %.3f  Om %.3f  a1 %+.2f   chi2 official %.2f   ours %.2f' % (mnu, g('COSMOLOGICAL_PARAMETERS--S_8'), Om,
          params['des_a1'], g('DATA_VECTOR--2PT_CHI2'), -2 * ll))

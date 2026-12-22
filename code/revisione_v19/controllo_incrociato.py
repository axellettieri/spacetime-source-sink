"""Review of v1.9, check 2: are the stored minima the lowest values known? (cross-sample check)

The runs with different supernova samples differ only in the supernova likelihood. So the posterior of a model for
sample S can be evaluated, without the Planck and lensing likelihoods, at every best point found for that model
with ANY sample:   value(x; S) = [2 x (-log posterior) - chi2_SN,own](x), as stored,  +  chi2_SN,S(x), computed here.
chi2_SN needs only the expansion history (modified CLASS and the closure, a second per point). If a point found with
another sample gives a lower value than the minimum stored for S, that search had not reached its minimum.
The script first checks itself: the supernova and BAO chi2 of every stored point, recomputed here, must equal the
stored ones.

Needs: the modified CLASS, cobaya with the supernova data (COBAYA_PACKAGES_PATH), a few minutes on one core.
Usage: python controllo_incrociato.py [folder of the results, default ../lensing_ufficiale/risultati_stellare]
Output: controllo_incrociato.md and controllo_incrociato.json next to this script."""
import os, sys, glob, json, math
import numpy as np
import yaml
from scipy.stats import chi2 as C, norm

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lensing_ufficiale', 'risultati_stellare')) + '/'
os.chdir(os.path.join(HERE, '..', 'cobaya'))        # ivac_theory.py and the clock tables
sys.path.insert(0, os.getcwd())
from cobaya.model import get_model                 # noqa: E402

SN = ['pantheonplus', 'union3', 'desdovekie', 'desy5']
NAME = dict(pantheonplus='Pantheon+', union3='Union3', desdovekie='DES-Dovekie', desy5='DESY5')
COSMO = ('logA', 'n_s', 'omega_b', 'omega_cdm', 'tau_reio', 'H0', 'w0_fld', 'wa_fld', 'logalpha', 'loggamma')
U = {'lcdm': 2 * math.log(30), 'w0wa': 2 * math.log(300), 'ivac': 2 * math.log(42), 'ivacst': 2 * math.log(42)}
K = dict(w0wa=2, ivac=2, ivacst=1)
sig = lambda d, k: norm.isf(C.sf(-d, k) / 2) if d < 0 else 0.


def tab(run):
    p = R + 'catene/%s.best.txt' % run
    h = open(p).readline().lstrip('#').split()
    return dict(zip(h, np.loadtxt(p, ndmin=2)[0]))


_models = {}
def model_for(run):
    """the theory and the cosmological parameters of the run, with BAO and the four supernova samples only"""
    m = run.split('_')[0]
    if m not in _models:
        info = yaml.safe_load(open(R + run + '.yaml'))
        name = next(iter(info['theory'])); t = info['theory'][name]
        for k in ('input_params', 'output_params', 'path', 'version'):
            t.pop(k, None)
        t['extra_args'] = {k: v for k, v in t['extra_args'].items() if k in ('N_ur', 'N_ncdm', 'm_ncdm', 'Omega_Lambda', 'use_ppf')}
        if 'python_path' in t:
            t['python_path'] = os.getcwd()
        P = {}
        for k, v in info['params'].items():
            if k in COSMO and isinstance(v, dict) and 'prior' in v:
                P[k] = {kk: v[kk] for kk in ('prior', 'ref', 'drop') if kk in v}
                P[k]['proposal'] = v.get('proposal', 0.01)
            elif k in ('A_s', 'ivac_alpha', 'ivac_gamma'):
                P[k] = v
        P['rdrag'] = {'derived': True}
        if m not in ('lcdm', 'w0wa'):
            P['H0'] = {'derived': True}; P['sigma8'] = {'derived': True}      # the wrapper of the model needs sigma8
        new = dict(theory={name: t}, likelihood={'bao.desi_dr2.desi_bao_all': None, **{'sn.' + s: None for s in SN}}, params=P)
        if 'prior' in info:
            new['prior'] = info['prior']
        _models[m] = get_model(new)
    return _models[m]


D, worst = {}, 0.
for run in sorted(os.path.basename(f)[:-9] for f in glob.glob(R + 'catene/*.best.txt')):
    t, M = tab(run), model_for(run)
    lp = M.logposterior({k: float(t[k]) for k in M.parameterization.sampled_params()})
    chi = {k.split('.')[-1]: -2 * float(v) for k, v in zip(M.likelihood, lp.loglikes)}
    own = [k for k in t if k.startswith('chi2__sn.')][0]
    s_own = own.split('.')[-1]
    err = max(abs(chi[s_own] - t[own]), abs(chi['desi_bao_all'] - t['chi2__bao.desi_dr2.desi_bao_all']))
    worst = max(worst, err)
    D[run] = dict(mlp=float(t['minuslogpost']), sn_own=s_own, sn_stored=float(t[own]), chi2_sn=chi, H0=float(t['H0']))
    print('%-20s supernova and BAO chi2 recomputed: largest difference from the stored values %.4f' % (run, err), flush=True)
assert worst < 0.01, 'the stored supernova or BAO chi2 are not reproduced here'

res = {}
for m in U:
    pts = [r for r in D if r.split('_')[0] == m and not r.endswith('_nl')]            # points found with weak lensing
    for S in SN:
        stored = min(2 * D[r]['mlp'] for r in pts if D[r]['sn_own'] == S)
        vals = {r: 2 * D[r]['mlp'] - D[r]['sn_stored'] + D[r]['chi2_sn'][S] for r in pts}
        at = min(vals, key=vals.get)
        res[m, S] = dict(stored=stored, cross=vals[at], at=at, values=vals)

L = ['# Cross-sample check of the minima of 21 December 2026', '',
     'Made by `controllo_incrociato.py` (review of v1.9). Supernova and BAO chi2 of all the 33 stored best points '
     'recomputed here: largest difference from the stored values %.4f.' % worst, '',
     '## Lowest value of 2 x (-log posterior) for each model and sample', '',
     '"Stored": the lower of the two starts (the value used in `risultati_stellare.md`). "Cross": the lowest value '
     'among the best points found for the same model with any sample.', '',
     '| Sample | Model | Stored | Cross | Difference | Lowest at the point of |', '|---|---|---|---|---|---|']
for S in SN:
    for m in U:
        r = res[m, S]
        L.append('| %s | %s | %.3f | %.3f | %+.3f | %s |' % (NAME[S], m, r['stored'], r['cross'], r['cross'] - r['stored'],
                                                           r['at'] if r['cross'] < r['stored'] - 5e-4 else 'its own search'))
L += ['', '## The comparison table with the cross-sample minima', '',
      'Delta against LCDM and Gaussian equivalent for 2, 2 and 1 extra parameters: as published, and with the lowest '
      'value known for every model, LCDM included.', '',
      '| Data (with weak lensing) | w0wa | Emergent clock | Stellar clock | w0wa, cross | Emergent, cross | Stellar, cross |',
      '|---|---|---|---|---|---|---|']
for S in SN:
    a, b = [], []
    for m in K:
        for key, cells in (('stored', a), ('cross', b)):
            d = (res[m, S][key] - U[m]) - (res['lcdm', S][key] - U['lcdm'])
            cells.append('%+.2f (%.1fσ)' % (d, sig(d, K[m])))
    L.append('| %s | %s |' % (NAME[S], ' | '.join(a + b)))
L += ['', '## Pantheon+ (reference row): 2 x (-log posterior) at every point', '']
for m in U:
    L.append('- %s: ' % m + ', '.join('%s %.2f' % (r.split('_', 1)[1], v) for r, v in sorted(res[m, 'pantheonplus']['values'].items(), key=lambda t: t[1])))
text = '\n'.join(L) + '\n'
open(os.path.join(HERE, 'controllo_incrociato.md'), 'w').write(text)
json.dump({'%s|%s' % k: v for k, v in res.items()}, open(os.path.join(HERE, 'controllo_incrociato.json'), 'w'), indent=1)
print('\n' + text)

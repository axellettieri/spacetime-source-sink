"""Minimizer restarted from the best point of the full chains with weak lensing.
Input (in ~/calcoli_finali): catene/<model>_lente.updated.yaml, catene/<model>_lente.[1-4].txt and the proposal
covariance learned by the chains, catene/<model>_lente.covmat.
Output: <model>_mincat.yaml (output catene/<model>_mincat).
Usage: python prepara_min_catene.py lcdm ivac"""
import sys, glob, yaml
import numpy as np

for model in sys.argv[1:]:
    info = yaml.safe_load(open(sorted(glob.glob(f'catene/{model}_lente*updated.yaml'))[0]))
    best, chi2 = None, np.inf
    for f in sorted(glob.glob(f'catene/{model}_lente.[0-9].txt')):
        head = open(f).readline().lstrip('#').split()
        d = np.loadtxt(f)
        i = int(np.argmin(d[:, 1]))          # column 1 = minuslogpost
        if d[i, 1] < chi2:
            chi2, best = d[i, 1], dict(zip(head, d[i]))
    n = 0
    for k, v in info['params'].items():
        if isinstance(v, dict) and 'prior' in v and k in best:
            v['ref'] = float(best[k])
            n += 1
    info['sampler'] = {'minimize': {'method': 'bobyqa', 'covmat': f'catene/{model}_lente.covmat',
                                    'max_evals': '1e4d', 'confidence_for_unbounded': 0.9999995}}
    info['output'] = f'catene/{model}_mincat'
    for k in ('resume', 'force', 'debug'):
        info.pop(k, None)
    yaml.safe_dump(info, open(f'{model}_mincat.yaml', 'w'), sort_keys=False)
    print(f'{model}_mincat.yaml: {n} parameters start at the best chain point '
          f'(-log posterior {chi2:.2f}, chi2 {best.get("chi2", float("nan")):.2f})')

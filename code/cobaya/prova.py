"""Quick test: one full evaluation of each model (all likelihoods), with time per evaluation. Usage: python prova.py"""
import time, yaml, sys
from cobaya.model import get_model
for m in sys.argv[1:] or ['ivac', 'lcdm', 'w0wa']:
    info = yaml.safe_load(open(m + '.yaml')); info.pop('sampler'); info.pop('output')
    mod = get_model(info)
    p = dict(zip(mod.parameterization.sampled_params(), mod.prior.reference()))
    t = time.time(); ll = mod.loglikes(p, return_derived=True)
    print('%s: log-likelihood %.1f, %.1f s per evaluation' % (m, sum(ll[0]), time.time() - t), flush=True)
    if not sum(ll[0]) > -1e20: sys.exit(m + ': evaluation FAILED')

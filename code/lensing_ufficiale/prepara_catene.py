"""Full MCMC chains with weak lensing, starting at the latest minimum of each model.
Input: catene/<model>_<src>.minimize.updated.yaml, catene/<model>_<src>.minimum and, for the proposal of the
cosmological and Planck parameters, catene/<model>_prova.covmat (one-hour test, includes the lensing
nuisance parameters) or else catene/<model>.covmat (chains without lensing).
Output: <model>_<dst>.yaml (output catene/<model>_<dst>).
Usage (in ~/calcoli_finali): python prepara_catene.py <dst> <model>:<src> [<model>:<src> ...] [--R 0.02]
e.g. python prepara_catene.py prova lcdm:giro3 ivac:nbk2"""
import os, sys, glob, yaml
argv = sys.argv[1:]
R = 0.02
if '--R' in argv:
    i = argv.index('--R'); R = float(argv[i + 1]); del argv[i:i + 2]
DST, runs = argv[0], argv[1:]

def minimum(model, src):
    best = {}
    for line in open(f'catene/{model}_{src}.minimum'):
        p = line.split()
        if len(p) >= 3 and p[0].isdigit():
            best[p[2]] = float(p[1])
    return best

for run in runs:
    model, src = run.split(':')
    info = yaml.safe_load(open(sorted(glob.glob(f'catene/{model}_{src}*updated.yaml'))[0]))
    start = minimum(model, src)
    n = 0
    for k, v in info['params'].items():
        if isinstance(v, dict) and 'prior' in v and k in start:
            pr = v['prior']
            if not v.get('proposal'):        # nuisance parameters: half the width of their Gaussian prior
                v['proposal'] = 0.5 * pr['scale'] if 'scale' in pr else 0.05 * (pr['max'] - pr['min'])
            prop = abs(v['proposal'])
            v['ref'] = {'dist': 'norm', 'loc': start[k], 'scale': prop * 0.1}
            n += 1
    cov = next((c for c in (f'catene/{model}_prova.covmat', f'catene/{model}.covmat') if os.path.exists(c)), None)
    # the timing test's covariance already includes the weak-lensing nuisance parameters
    info['sampler'] = {'mcmc': dict({'Rminus1_stop': R, 'Rminus1_cl_stop': 0.2, 'drag': True,
                                     'oversample_power': 0.4, 'proposal_scale': 1.9, 'max_tries': 10000,
                                     'output_every': '60s', 'learn_proposal': True},
                                    **({'covmat': cov} if cov else {}))}
    info['output'] = f'catene/{model}_{DST}'
    for k in ('resume', 'force', 'debug'):
        info.pop(k, None)
    yaml.safe_dump(info, open(f'{model}_{DST}.yaml', 'w'), sort_keys=False)
    print(f'{model}_{DST}.yaml: {n} parameters start at the {src} minimum; covmat {cov}; R-1 stop {R}')

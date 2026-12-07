"""Supernova-sample check: the final analysis with weak lensing, with Pantheon+ replaced by Union3, DES-SN5YR
(DESY5, original calibration) or DES-Dovekie (DES-SN5YR recalibrated, arXiv:2511.07517).
Starts from the latest minimum of each model (LCDM and w0wa: giro3; source-sink model: nbk2, with the N-body
correction) and writes <model>_sn_<sample>.yaml (output catene/<model>_sn_<sample>).
Usage (in ~/calcoli_finali): python prepara_sn.py [samples...]   (default: union3 desdovekie desy5)"""
import os, sys, glob, yaml

RUNS = {'lcdm': 'giro3', 'w0wa': 'giro3', 'ivac': 'nbk2'}
samples = sys.argv[1:] or ['union3', 'desdovekie', 'desy5']


def minimum(model, src):
    best = {}
    for line in open(f'catene/{model}_{src}.minimum'):
        p = line.split()
        if len(p) >= 3 and p[0].isdigit():
            best[p[2]] = float(p[1])
    return best


for model, src in RUNS.items():
    base = yaml.safe_load(open(sorted(glob.glob(f'catene/{model}_{src}*updated.yaml'))[0]))
    start = minimum(model, src)
    sn_old = [k for k in base['likelihood'] if k.startswith('sn.')]
    assert sn_old == ['sn.pantheonplus'], sn_old
    cov = next((c for c in (f'catene/{model}_lente.covmat', f'catene/{model}.covmat') if os.path.exists(c)), None)
    for s in samples:
        info = yaml.safe_load(yaml.safe_dump(base))
        del info['likelihood']['sn.pantheonplus']
        info['likelihood'][f'sn.{s}'] = None
        n = 0
        for k, v in info['params'].items():
            if isinstance(v, dict) and 'prior' in v and k in start:
                v['ref'] = start[k]
                n += 1
        info['sampler'] = {'minimize': dict({'method': 'bobyqa', 'max_evals': '1e4d',
                                             'confidence_for_unbounded': 0.9999995},
                                            **({'covmat': cov} if cov else {}))}
        info['output'] = f'catene/{model}_sn_{s}'
        for k in ('resume', 'force', 'debug'):
            info.pop(k, None)
        yaml.safe_dump(info, open(f'{model}_sn_{s}.yaml', 'w'), sort_keys=False)
        print(f'{model}_sn_{s}.yaml: {n} parameters from {model}_{src}; covmat {cov}')

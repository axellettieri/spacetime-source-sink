"""Second round of best-fit searches with weak lensing: every model restarts from the minimum found in the first
round (all sampled parameters, nuisance included), and w0wa also starts from the LCDM minimum with w0 = -1,
wa = 0, so that it cannot end worse than LCDM (w0wa contains LCDM).
Input: catene/<model>_both.updated.yaml and catene/<model>_both.minimum. Output: <run>_giro2.yaml.
Usage (in ~/calcoli_finali): python prepara_giro2.py"""
import os, yaml

def minimum(model):
    best = {}
    for line in open(f'catene/{model}_both.minimum'):
        p = line.split()
        if len(p) >= 3 and p[0].isdigit():
            best[p[2]] = float(p[1])
    return best

def write(run, model, start):
    info = yaml.safe_load(open(f'catene/{model}_both.updated.yaml'))
    n = 0
    for k, v in info['params'].items():
        if isinstance(v, dict) and 'prior' in v and k in start:
            prop = v.get('proposal') or 0.01
            v['ref'] = {'dist': 'norm', 'loc': start[k], 'scale': abs(prop) * 0.02}
            n += 1
    cov = next((c for c in (f'catene/{model}.covmat', f'{model}.covmat') if os.path.exists(c)), None)
    info['sampler'] = {'minimize': dict({'method': 'bobyqa', 'best_of': 1}, **({'covmat': cov} if cov else {}))}
    info['output'] = f'catene/{run}_giro2'
    for k in ('resume', 'force', 'debug'):
        info.pop(k, None)
    yaml.safe_dump(info, open(f'{run}_giro2.yaml', 'w'), sort_keys=False)
    print(f'{run}_giro2.yaml: {n} parameters start from the previous minimum')

for m in ('lcdm', 'w0wa', 'ivac'):
    write(m, m, minimum(m))
start = minimum('lcdm')
start.update(w0_fld=-1.0, wa_fld=0.0)
write('w0wa_da_lcdm', 'w0wa', start)

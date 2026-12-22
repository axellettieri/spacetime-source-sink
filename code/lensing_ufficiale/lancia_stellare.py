"""Final analysis with the stellar clock, and true minima for every supernova sample (protocol: protocollo_stellare.md).

All runs use cerca_minimo.py (probes along axes taken from the posterior covariance of the earlier chains, then
BOBYQA on the cosmological axes), with the same settings for every model.
Models:  lcdm, w0wa, ivac (emergent clock, clock_fine.dat), ivacst (stellar clock, clock_stellare.dat),
         ivacsth (stellar clock, HMcode only: without the N-body correction of the non-linear spectrum)
Stages:  nl   without weak lensing, Pantheon+                       lcdm, w0wa, ivac, ivacst
         pp   with weak lensing, Pantheon+                          lcdm, w0wa, ivac, ivacst, ivacsth
         sn   with weak lensing, Union3 / DES-Dovekie / DESY5       lcdm, w0wa, ivac, ivacst
         nb   (only when asked) stellar clock with its own N-body correction; rf (only when asked) third starts, see RF
Starting points. Stages nl and pp: the published minima (the lower of the minimizer's and the chain's); the stellar
clock starts from the quick fit of 19 December 2026. Stage sn: every model is started twice, from its own Pantheon+
result of stage pp and (runs ending in _b) from that point moved by the shift that the quick fit finds between
Pantheon+ and the new sample (QUICK below): the degeneracies are curved, and the optimum moves along them when the
supernova sample changes. The lower of the two results is used and their difference is reported.
A finished run is not repeated: launching again resumes from the first unfinished one (from its best point so far,
if it has one). A search that ends without converging is continued from its best point, up to two more times.

Usage (in the run folder, ~/calcoli_finali on the analysis machine):
  python lancia_stellare.py prova       checks (a few minutes): closure, stored minima reproduced, time per evaluation
  python lancia_stellare.py run         runs all stages (hours); use lancia_stellare.sh to start it in background
  python lancia_stellare.py stato       progress
  python lancia_stellare.py riassunto   comparison tables (also written to risultati_stellare.md)
Environment: STELLARE_MAX_RUNS=n limits the runs started at the same time (default 3 with lensing, 4 without);
             STELLARE_STAGES=nl,pp runs only those stages;
             STELLARE_PARALLEL=6x4 sets the runs at a time and the threads per run (per stage: nl=4x4,pp=5x5,sn=12x2)."""
import os, re, sys, glob, json, time, math, shutil, tarfile, subprocess
import numpy as np
import yaml

SAMPLES = ('union3', 'desdovekie', 'desy5')
COSMO = ('logA', 'n_s', 'omega_b', 'omega_cdm', 'tau_reio', 'logalpha', 'loggamma', 'A_planck', 'amp_143', 'amp_217',
         'amp_143x217', 'n_143', 'n_217', 'n_143x217', 'calTE', 'calEE')
# starting point of the stellar clock: Pantheon+ optimum of the quick fit of 19 December 2026 with the calibrated
# acoustic scale (controllo_rapido_stellare.py): omega_m 0.14255, omega_b 0.02240, ln alpha -2.3824, ln gamma 0.1087
STELLAR_START = dict(omega_b=0.022403, omega_cdm=0.119504, logalpha=-2.3824, loggamma=0.1087)
NBODY = dict(IVAC_NBODY_CORR=os.path.abspath('nbody/correzione_nbody.npz'), IVAC_NBODY_KMAX='2')
# the stellar clock with its own N-body correction (nbody_st/, from the paired simulations of the stellar clock):
# stage nb, run only when asked (STELLARE_STAGES=nb), after nbody_stellare.sh has written the correction
NBODY_ST = dict(IVAC_NBODY_CORR=os.path.abspath('nbody_st/correzione_nbody.npz'), IVAC_NBODY_KMAX='2')
PARALLEL = dict(nl=(4, 4), pp=(3, 5), sn=(3, 5), nb=(4, 6), rf=(5, 5))     # runs at a time, threads per run
# Stage rf (refinement, added after the review of 22 December 2026; run only when asked: STELLARE_STAGES=rf). The runs
# with different supernova samples differ only in the supernova likelihood, so the posterior of a model for one
# sample can be evaluated at the best points found for it with the other samples (../revisione_v19/
# controllo_incrociato.py, background only). In five cases such a point is lower than the minimum of the row's own
# searches (by 0.14 to 0.88 in 2 x -log posterior): those searches are started a third time (_c) from that point.
RF = {'lcdm_pp_c': 'lcdm_desy5', 'ivacst_pp_c': 'ivacst_desdovekie_b', 'lcdm_desdovekie_c': 'lcdm_desy5',
      'ivac_union3_c': 'ivac_desy5_b', 'ivacst_union3_c': 'ivacst_desy5_b'}
if os.environ.get('STELLARE_PARALLEL'):  # 6x4: six runs at a time, four threads each; or per stage: nl=4x4,pp=5x5,sn=12x2
    for _item in os.environ['STELLARE_PARALLEL'].lower().split(','):
        _st, _, _v = _item.rpartition('=')
        _n, _t = (int(x) for x in _v.split('x'))
        for k in ([_st] if _st else list(PARALLEL)):
            PARALLEL[k] = (min(_n, 4) if k == 'nl' else _n, _t)                  # stage nl has 4 runs
# Optima of the quick fits of 19 December 2026 (BAO, supernovae, compressed Planck with the calibrated acoustic scale):
# LCDM and w0wa from revisione_v18/quick_calibrato.py, the clocks from controllo_rapido_stellare.py (expansion from
# the modified CLASS). Only the differences between a sample and Pantheon+ are used, as shifts of the starting point.
QUICK = {
    'lcdm': {
        'pantheonplus': dict(omega_b=0.022528, omega_cdm=0.11776, H0=68.378),
        'union3': dict(omega_b=0.02253, omega_cdm=0.117731, H0=68.3911),
        'desdovekie': dict(omega_b=0.022521, omega_cdm=0.117847, H0=68.3386),
        'desy5': dict(omega_b=0.022507, omega_cdm=0.118013, H0=68.2634),
    },
    'w0wa': {
        'pantheonplus': dict(omega_b=0.022449, omega_cdm=0.118885, H0=67.6014, w0_fld=-0.8508, wa_fld=-0.5323),
        'union3': dict(omega_b=0.022414, omega_cdm=0.119366, H0=66.0411, w0_fld=-0.6822, wa_fld=-1.0082),
        'desdovekie': dict(omega_b=0.02243, omega_cdm=0.119139, H0=67.4288, w0_fld=-0.8181, wa_fld=-0.6536),
        'desy5': dict(omega_b=0.022425, omega_cdm=0.11921, H0=66.8347, w0_fld=-0.7637, wa_fld=-0.7892),
    },
    'ivac': {
        'pantheonplus': dict(omega_b=0.022415, omega_cdm=0.119368, logalpha=-2.167, loggamma=0.4262),
        'union3': dict(omega_b=0.022443, omega_cdm=0.118991, logalpha=-2.1038, loggamma=0.8793),
        'desdovekie': dict(omega_b=0.022421, omega_cdm=0.119289, logalpha=-2.1573, loggamma=0.502),
        'desy5': dict(omega_b=0.022433, omega_cdm=0.119121, logalpha=-2.1264, loggamma=0.7347),
    },
    'ivacst': {
        'pantheonplus': dict(omega_b=0.022403, omega_cdm=0.119504, logalpha=-2.3824, loggamma=0.1087),
        'union3': dict(omega_b=0.022434, omega_cdm=0.119105, logalpha=-2.3192, loggamma=0.5526),
        'desdovekie': dict(omega_b=0.022411, omega_cdm=0.119422, logalpha=-2.3728, loggamma=0.1826),
        'desy5': dict(omega_b=0.022422, omega_cdm=0.119265, logalpha=-2.3451, loggamma=0.3896),
    },
}
MAX_ROUNDS = 3                                     # a search that does not converge is continued up to twice


def table(path):
    head = open(path).readline().lstrip('#').split()
    return dict(zip(head, (float(v) for v in np.loadtxt(path, ndmin=2)[0])))


def lowest(*paths):
    """the stored minimum with the lowest -log posterior among those that exist"""
    tabs = [(table(p), p) for p in paths if os.path.exists(p)]
    if not tabs:
        raise SystemExit('none of these files exists: ' + ', '.join(paths))
    return min(tabs, key=lambda t: t[0]['minuslogpost'])


def spec(run):
    """base input, starting values, supernova sample, clock, covariance files and environment of a run"""
    model, data = run.split('_')[0], run.split('_')[1]
    shifted = run.endswith('_b')                   # second start of stage sn, moved by the shift of the quick fit
    base_model = {'ivacst': 'ivac', 'ivacsth': 'ivac', 'ivacstn': 'ivac'}.get(model, model)
    stellar = model in ('ivacst', 'ivacsth', 'ivacstn')
    s = dict(run=run, model=model, sn='pantheonplus' if data in ('nl', 'pp') else data,
             clock='clock_stellare.dat' if stellar else None, env={}, start={}, origin=[],
             cobaya=False)                          # True: cobaya's own minimizer is also started from the result
    if data == 'nl':
        s['base'] = 'catene/%s.updated.yaml' % base_model
        s['cov'] = ['catene/%s.covmat' % base_model]
        t, p = lowest('catene/%s.minimum.txt' % base_model)
        s['start'].update(t); s['origin'].append(p)
        if stellar:
            s['start'].update(STELLAR_START); s['origin'].append('quick fit of 19 December 2026')
        return s
    src = {'lcdm': 'giro3', 'w0wa': 'giro3', 'ivac': 'nbk2'}[base_model]
    s['base'] = 'catene/%s_%s*updated.yaml' % (base_model, src)
    s['cov'] = {'lcdm': ['catene/lcdm_lente.covmat'], 'w0wa': ['catene/w0wa.covmat', 'catene/lcdm_lente.covmat'],
                'ivac': ['catene/ivac_lente.covmat']}[base_model]
    if base_model == 'ivac' and model != 'ivacsth':
        s['env'] = dict(NBODY_ST if model == 'ivacstn' else NBODY)
    if model == 'ivacstn':                         # from the best fit of the stellar clock with the borrowed correction
        if not best_of('ivacst', data):
            raise SystemExit('%s: the search ivacst_%s has not been run (stage %s first)' % (run, data, 'pp' if data == 'pp' else 'sn'))
        p = 'catene/%s.best.txt' % best_of('ivacst', data)
        s['start'].update(table(p)); s['origin'].append(p)
        return s
    if data == 'pp':
        t, p = lowest('catene/%s_%s.minimum.txt' % (base_model, src), 'catene/%s_mincat.minimum.txt' % base_model)
        s['start'].update(t); s['origin'].append(p)
        if stellar:                                # cosmology from the stellar run without lensing
            t = table('catene/ivacst_nl.best.txt')
            s['start'].update({k: t[k] for k in COSMO if k in t}); s['origin'].append('catene/ivacst_nl.best.txt')
    else:                                          # other supernova samples: from the same model with Pantheon+
        p = 'catene/%s_pp.best.txt' % model
        s['start'].update(table(p)); s['origin'].append(p)
        if shifted:
            q, q0 = QUICK[model][data], QUICK[model]['pantheonplus']
            for k in q:
                s['start'][k] += q[k] - q0[k]
            s['origin'].append('moved by ' + ', '.join('%s %+.4g' % (k, q[k] - q0[k]) for k in q))
    if run in RF:                                  # third start: the best point of the same model with another sample
        p = 'catene/%s.best.txt' % RF[run]
        s['start'].update(table(p)); s['origin'] = [p]
    return s


STAGES = [('nl', ['lcdm_nl', 'w0wa_nl', 'ivac_nl', 'ivacst_nl']),
          ('pp', ['lcdm_pp', 'w0wa_pp', 'ivac_pp', 'ivacst_pp', 'ivacsth_pp']),
          ('sn', ['%s_%s%s' % (m, s, b) for s in SAMPLES for m in ('lcdm', 'w0wa', 'ivac', 'ivacst') for b in ('', '_b')]),
          ('nb', ['ivacstn_pp'] + ['ivacstn_%s' % s for s in SAMPLES]),
          ('rf', list(RF))]
STAGES_ALL = STAGES
STAGES = [st for st in STAGES if st[0] in os.environ.get('STELLARE_STAGES', 'nl,pp,sn').split(',')]


def best_of(model, data):
    """the finished run with the lowest -log posterior among the starts of this model and data; None if none"""
    runs = [r for r in ('%s_%s' % (model, data), '%s_%s_b' % (model, data), '%s_%s_c' % (model, data)) if done(r)]
    return min(runs, key=lambda r: table('catene/%s.best.txt' % r)['minuslogpost']) if runs else None


def write_yaml(s):
    files = sorted(glob.glob(s['base']))
    if not files:
        raise SystemExit('%s: base input %s not found' % (s['run'], s['base']))
    info = yaml.safe_load(open(files[0]))
    if s['sn'] != 'pantheonplus':
        assert [k for k in info['likelihood'] if k.startswith('sn.')] == ['sn.pantheonplus']
        del info['likelihood']['sn.pantheonplus']
        info['likelihood']['sn.' + s['sn']] = None
    if s['clock']:
        info['theory']['ivac_theory.ivac_classy']['clock_file'] = s['clock']
    missing = []
    for k, v in info['params'].items():
        if isinstance(v, dict) and 'prior' in v:
            if k in s['start']:
                v['ref'] = float(s['start'][k])
            else:
                missing.append(k)
    if missing:
        raise SystemExit('%s: no starting value for %s' % (s['run'], missing))
    info['sampler'] = {'minimize': {'method': 'bobyqa', 'best_of': 1, 'covmat': s['cov'][0], 'max_evals': '1e4d',
                                    'confidence_for_unbounded': 0.9999995}}
    info['output'] = 'catene/' + s['run']
    for k in ('resume', 'force', 'debug', 'minimize'):
        info.pop(k, None)
    yaml.safe_dump(info, open(s['run'] + '.yaml', 'w'), sort_keys=False)
    for c in s['cov']:
        if not os.path.exists(c):
            raise SystemExit('%s: covariance file %s not found' % (s['run'], c))


def done(run):
    f = 'catene/%s.ricerca.json' % run
    return os.path.exists('catene/%s.best.txt' % run) and os.path.exists(f) and 'converged' in json.load(open(f))


def command(s, extra=()):
    return [sys.executable, 'cerca_minimo.py', s['run'] + '.yaml', '--covmat', ','.join(s['cov'])] \
        + (['--cobaya-bobyqa'] if s['cobaya'] else []) + list(extra)


def launch(r, threads, logf_mode='w'):
    """starts one search; continues from the best point of an unfinished or non-converged search of the same run"""
    s = spec(r); write_yaml(s)
    best = 'catene/%s.best.txt' % r
    extra = ['--start', best] if os.path.exists(best) else []
    env = dict(os.environ, OMP_NUM_THREADS=str(threads), **s['env'])
    if not s['env']:
        for k in NBODY:
            env.pop(k, None)
    proc = subprocess.Popen(command(s, extra), env=env, stdout=open('log/%s.ricerca.log' % r, logf_mode),
                            stderr=subprocess.STDOUT)
    return proc, ('its best point so far' if extra else '; '.join(s['origin']))


def converged(run):
    return done(run) and bool(json.load(open('catene/%s.ricerca.json' % run))['converged'])


def run_all():
    os.makedirs('log', exist_ok=True); os.makedirs('catene', exist_ok=True)
    logf = open('log/stellare.log', 'a')

    def say(msg):
        logf.write('%s  %s\n' % (time.strftime('%d/%m %H:%M'), msg)); logf.flush()

    say('started')
    cap = int(os.environ.get('STELLARE_MAX_RUNS', 0))
    for stage, runs in STAGES:
        npar, threads = PARALLEL[stage]
        npar = min(npar, cap) if cap else npar
        todo = [r for r in runs if not done(r)]
        say('stage %s: %d runs to do, %d already done' % (stage, len(todo), len(runs) - len(todo)))
        active, rounds = {}, {}
        while todo or active:
            while todo and len(active) < npar:
                r = todo.pop(0)
                rounds[r] = rounds.get(r, 0) + 1
                active[r], origin = launch(r, threads, 'w' if rounds[r] == 1 else 'a')
                say('%s started (from %s)' % (r, origin))
            time.sleep(20)
            for r, p in list(active.items()):
                if p.poll() is None:
                    continue
                del active[r]
                if not done(r):
                    say('%s FAILED (see log/%s.ricerca.log)' % (r, r))
                elif converged(r) or rounds[r] >= MAX_ROUNDS:
                    say('%s finished%s' % (r, '' if converged(r) else ' WITHOUT converging after %d rounds' % rounds[r]))
                else:                              # keep the record of this round and continue from its best point
                    shutil.move('catene/%s.ricerca.json' % r, 'catene/%s.ricerca.%d.json' % (r, rounds[r]))
                    todo.insert(0, r)
                    say('%s not converged: continuing from its best point (round %d)' % (r, rounds[r] + 1))
        failed = [r for r in runs if not done(r)]
        if failed:
            say('stage %s stopped: %s not finished' % (stage, ', '.join(failed)))
            return 1
    say('ALL DONE')
    summary()
    pack()
    return 0


def pack():
    """everything needed to read and check the results, in one file"""
    runs = sorted(os.path.basename(f)[:-9] for f in glob.glob('catene/*.best.txt'))
    files = ['risultati_stellare.md', 'log/stellare.log'] + [f for r in runs for f in
             ['%s.yaml' % r, 'log/%s.ricerca.log' % r, 'catene/%s.best.txt' % r] + sorted(glob.glob('catene/%s.ricerca*.json' % r))] \
        + sorted(f for f in glob.glob('nbody_st/*.txt') + glob.glob('nbody_st/*.npz') if 'llama' not in f)
    with tarfile.open('risultati_stellare.tgz', 'w:gz') as t:
        for f in files:
            if os.path.exists(f):
                t.add(f)
    print('risultati_stellare.tgz written')


def status():
    for stage, runs in STAGES_ALL:
        if stage not in [st for st, _ in STAGES] and not any(os.path.exists('log/%s.ricerca.log' % r) for r in runs):
            continue
        print('== stage', stage)
        for r in runs:
            f, lg = 'catene/%s.ricerca.json' % r, 'log/%s.ricerca.log' % r
            if done(r):
                j = json.load(open(f))
                print('  %-22s done      -log post %.2f -> %.2f   chi2 %.2f   %s   %d evaluations, %.0f min'
                      % (r, j['start']['minuslogpost'], j['best']['minuslogpost'], sum(j['best']['chi2'].values()),
                         'converged' if j['converged'] else 'NOT converged', j['evaluations'], j['seconds'] / 60))
            elif os.path.exists(lg):
                last = [line.strip() for line in open(lg, errors='replace') if line.strip() and not line.startswith('[')]
                nr = len(glob.glob('catene/%s.ricerca.*.json' % r))
                print('  %-22s %s   %s' % (r, 'running' if not nr else 'round %d ' % (nr + 1), last[-1][:110] if last else ''))
            else:
                print('  %-22s waiting' % r)
    if os.path.exists('log/stellare.log'):
        print('-- ' + open('log/stellare.log').read().strip().split('\n')[-1])
    n = subprocess.run(['pgrep', '-fc', 'cerca_minimo.py'], capture_output=True, text=True).stdout.strip()
    print('-- processes running: %s' % n)


def check():
    """quick checks before the long run"""
    ok = True
    for f in ['cerca_minimo.py', 'prova_stellare.py', 'clock_stellare.dat', 'clock_fine.dat', 'ivac_theory.py',
              'shear_like.py', NBODY['IVAC_NBODY_CORR']]:
        if not os.path.exists(f):
            print('MISSING: %s' % f); ok = False
    if not ok:
        return 1
    # 1. background: the closure reproduces the stored minimum, the stellar table is the registered one and closes
    r = subprocess.run([sys.executable, 'prova_stellare.py', 'catene/ivac.minimum', str(STELLAR_START['logalpha']),
                        str(STELLAR_START['loggamma'])])
    ok &= r.returncode == 0
    # 2. full likelihood at the starting points: the stored minima must be reproduced; time per evaluation
    times, post = {}, {}
    # A stored minimum is reproduced only to about 0.4 in -log posterior, and only in the high-l Planck term: CLASS
    # returns the CMB spectra in one of two numerical states, which the last digits of a parameter can switch (the
    # stored files have 8 digits; prova_rumore.py). Seen on 21 December 2026: at the stored points of ivac (no
    # lensing), lcdm (lensing) and w0wa (no lensing) that term is 0.72, 0.47 and 0.22 higher in chi2, at the other
    # three it is the same to 0.001. (The first case was at first put down to the HMcode fixes of class_ivac.patch;
    # the other two, which that code does not touch, were not among the points checked.) So the total must agree
    # within TOL and every other term of the chi2 within TOL_TERM.
    for run, stored in (('lcdm_nl', 'catene/lcdm.minimum.txt'), ('w0wa_nl', 'catene/w0wa.minimum.txt'),
                        ('ivac_nl', 'catene/ivac.minimum.txt'), ('ivacst_nl', None),
                        ('lcdm_pp', ''), ('ivac_pp', ''), ('w0wa_pp', '')):
        s = spec(run); write_yaml(s)
        stored = s['origin'][0] if stored == '' else stored
        env = dict(os.environ, OMP_NUM_THREADS=str(PARALLEL['pp'][1]), **s['env'])
        if not s['env']:
            for k in NBODY:
                env.pop(k, None)
        p = subprocess.run(command(s, ['--prova'] + (['--start', stored] if stored else [])), env=env,
                           capture_output=True, text=True)
        out = [line for line in p.stdout.split('\n') if line and not line.startswith('[')]
        print('\n'.join(out[-4:]) if out else (p.stdout[-600:] + p.stderr[-600:]), flush=True)
        ok &= p.returncode == 0
        for line in out:
            if line.startswith('axes:'):               # number of axes and seconds per evaluation of each group
                g = [(int(n), float(t)) for n, t in re.findall(r'(\d+) \S+, ([\d.]+) s per evaluation', line)]
                full, k = g[0][1], min(g[0][0], 10)     # sweep: two probes per axis and about 15 full evaluations;
                times[run] = (sum(2 * n * t for n, t in g) + 15 * full,     # BOBYQA step on k cosmological axes:
                              0.7 * (12 * k + 40) * full, 0)                # at most 12 k + 40 evaluations
            if line.startswith('start: -log posterior'):
                post[run] = float(line.split()[3].rstrip(','))
                start_line = line
            if 'difference' in line:
                good, msg = reproduced(start_line, float(line.split('difference')[1].strip(' )')), stored)
                print('  ' + msg); ok &= good
        if stored and not any('difference' in line for line in out):
            print('  FAILED: no comparison with the stored minimum for %s' % run); ok = False
    if 'ivacst_nl' in post and 'ivac_nl' in post:
        d = post['ivacst_nl'] - post['ivac_nl']
        print('stellar clock at its starting point: -log posterior %+.1f relative to the emergent clock at its minimum' % d)
        if d > 150:
            print('  FAILED: the starting point of the stellar clock is too far (more than 150)'); ok = False
    if 'lcdm_nl' in times and ('ivac_pp' in times or 'w0wa_pp' in times):
        (sn, bn, cn), (sl, bl, cl) = times['lcdm_nl'], max(times.get('ivac_pp', (0, 0, 0)), times.get('w0wa_pp', (0, 0, 0)))
        # a search: about 2 sweeps and 1.5 BOBYQA steps; the searches of a stage go in batches of PARALLEL[stage][0]
        nb = {st: -(-len(runs) // PARALLEL[st][0]) for st, runs in STAGES}
        hours = 1.3 * (nb.get('nl', 0) * (2 * sn + 1.5 * bn)
                       + (nb.get('pp', 0) + nb.get('sn', 0)) * (2 * sl + 1.5 * bl)) / 3600
        print('\nexpected duration of the stages to run: about %.0f hours (with lensing: one sweep %.0f min, one BOBYQA '
              'step %.0f min; measured here with %d threads, searches running together assumed 30%% slower)'
              % (hours, sl / 60, bl / 60, PARALLEL['pp'][1]))
    print('\nchecks %s' % ('passed' if ok else 'FAILED'))
    return 0 if ok else 1


TOL, TOL_TERM = 0.5, 0.05                         # see check(): -log posterior; chi2 of a term other than high-l Planck


def reproduced(start_line, diff, stored):
    """compares the evaluation printed by cerca_minimo.py ('start: ... [name chi2, ...]') with a stored minimum"""
    now = {a: float(b) for a, b in re.findall(r'(\S+) (-?[\d.]+)[,\]]', start_line.split('[', 1)[1])}
    old = {k[6:].split('.')[-1]: v for k, v in table(stored).items() if k.startswith('chi2__') and '.' in k}
    bad = ['%s %+.2f' % (k, now[k] - old[k]) for k in now if k in old and 'TTTEEE' not in k and abs(now[k] - old[k]) > TOL_TERM]
    if abs(diff) > TOL or bad:
        return False, 'FAILED: the stored minimum is not reproduced (-log posterior %+.3f, allowed %.1f%s)' % (
            diff, TOL, '; chi2 terms that differ: ' + ', '.join(bad) if bad else '')
    hi = sum(now[k] - old[k] for k in now if k in old and 'TTTEEE' in k)
    return True, 'ok: the stored minimum is reproduced%s' % (
        '' if abs(diff) < 0.02 else ' (-log posterior %+.3f, high-l Planck chi2 %+.2f: the other numerical state)' % (diff, hi))


def sig(d, k):
    from scipy.stats import chi2 as C, norm
    return norm.isf(C.sf(-d, k) / 2) if d < 0 else 0.


def summary():
    U = {'lcdm': 2 * math.log(30), 'w0wa': 2 * math.log(30 * 2 * 5), 'ivac': 2 * math.log(7 * 6)}   # uniform priors
    U['ivacst'] = U['ivacsth'] = U['ivacstn'] = U['ivac']
    rows = [('without weak lensing, Pantheon+', 'nl'), ('with weak lensing, Pantheon+', 'pp')] + \
           [('with weak lensing, %s' % s, s) for s in SAMPLES]
    out = ['# Stellar clock and true minima: comparison at the best fits', '',
           'Delta relative to LCDM of chi2 plus the Gaussian nuisance priors (2 x -log posterior minus the constants '
           'of the uniform priors), from `catene/<run>.best.txt`; where a model was started more than once, the lowest '
           'result (_b: second start of stage sn; _c: third start of stage rf, from the best point of another sample). '
           'Sigma for the number of extra parameters in brackets: w0wa 2; emergent clock 2 (the tuned threshold is '
           'counted); stellar clock 1.', '',
           '| Data | w0wa | Emergent clock | Stellar clock | Stellar clock, HMcode only | Stellar clock, own N-body correction |',
           '|---|---|---|---|---|---|']
    detail = ['', '## Every search', '',
              '| Run | Used | chi2 | -log posterior | H0 | A_planck | w0 or alpha | wa or gamma | Converged |',
              '|---|---|---|---|---|---|---|---|---|']
    twice = ['', '## Searches started twice (stage sn)', '',
             'Second start (_b) minus first start, in -log posterior. The search tolerance is 0.25.', '',
             '| Model | ' + ' | '.join(SAMPLES) + ' |', '|---|' + '---|' * len(SAMPLES)]
    for name, d in rows:
        ref = best_of('lcdm', d)
        if not ref:
            continue
        L = table('catene/%s.best.txt' % ref)
        cells = []
        for m, k in (('w0wa', 2), ('ivac', 2), ('ivacst', 1), ('ivacsth', 1), ('ivacstn', 1)):
            r = best_of(m, d)
            if not r:
                cells.append(''); continue
            t = table('catene/%s.best.txt' % r)
            dd = (2 * t['minuslogpost'] - U[m]) - (2 * L['minuslogpost'] - U['lcdm'])
            cells.append('%+.2f (%.1fσ)' % (dd, sig(dd, k)))
        out.append('| %s | %s |' % (name, ' | '.join(cells)))
        for m in ('lcdm', 'w0wa', 'ivac', 'ivacst', 'ivacsth', 'ivacstn'):
            for r in ('%s_%s' % (m, d), '%s_%s_b' % (m, d), '%s_%s_c' % (m, d)):
                if not done(r):
                    continue
                t = table('catene/%s.best.txt' % r); j = json.load(open('catene/%s.ricerca.json' % r))
                a, b = (t.get('w0_fld'), t.get('wa_fld')) if m == 'w0wa' else (t.get('ivac_alpha'), t.get('ivac_gamma'))
                detail.append('| %s | %s | %.2f | %.2f | %.2f | %.4f | %s | %s | %s |' % (
                    r, 'yes' if r == best_of(m, d) else '', t['chi2'], t['minuslogpost'], t['H0'],
                    t.get('A_planck', float('nan')), '' if a is None else '%.4f' % a,
                    '' if b is None else '%.3f' % b, 'yes' if j['converged'] else 'NO'))
    for m in ('lcdm', 'w0wa', 'ivac', 'ivacst'):
        cells = []
        for d in SAMPLES:
            ra, rb = '%s_%s' % (m, d), '%s_%s_b' % (m, d)
            cells.append('%+.2f' % (table('catene/%s.best.txt' % rb)['minuslogpost']
                                    - table('catene/%s.best.txt' % ra)['minuslogpost']) if done(ra) and done(rb) else '')
        twice.append('| %s | %s |' % (m, ' | '.join(cells)))
    text = '\n'.join(out + detail + twice) + '\n'
    open('risultati_stellare.md', 'w').write(text)
    print(text)


if __name__ == '__main__':
    sys.path.insert(0, os.getcwd())
    what = sys.argv[1] if len(sys.argv) > 1 else 'stato'
    sys.exit({'prova': check, 'run': run_all, 'stato': status, 'riassunto': summary}[what]() or 0)

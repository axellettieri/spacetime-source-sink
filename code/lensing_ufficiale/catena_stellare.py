"""Monte Carlo chains for the stellar clock with weak lensing and Pantheon+ (the reference row of the run of
21 December 2026), to get credible intervals on alpha, gamma, H0, S8 and the other parameters.

Setup. The input is the one of the best-fit search of stage pp (<run>.yaml written by lancia_stellare.py: same
theory, likelihoods, priors and clock table), with the same environment (N-body correction, k_max 2); only the
sampler changes. The chains start around the best fit of that search (catene/<run>.best.txt) and the proposal is
the covariance of the earlier chains with weak lensing (catene/ivac_lente.covmat), kept fixed.

Several independent chains, no MPI. mpi4py is not installed on the machine of the run (no MPI library, no sudo),
so every chain is its own cobaya process with its own output (catene/<run minus _pp>_catena_<i>.1.txt), and the
convergence across chains is computed here (intervalli_catena.py). Consequences: a chain that fails does not stop
the others; the proposal cannot be learned from all the chains together, so it is not learned at all (a covariance
estimated from one short chain of 44 parameters would be worse than the one we have); every chain can be resumed
on its own.
Starting points: each chain starts from a different point drawn from the Gaussian of the proposal covariance around
the best fit (fixed seeds), clipped into the priors: the chains start dispersed like the posterior, so the
Gelman-Rubin statistic is not artificially small at the beginning and little burn-in is needed.
Sampler: cobaya's Metropolis with the parameters in blocks by speed (theory; KiDS; DES; Planck calibration;
Planck foregrounds); the blocks that need no run of CLASS are visited 2 and 4 times as often (what they cost is
measured by 'prova'). Proposal scale 1.9 as in the chains of v1.4; no dragging (v1.4 used it): plain oversampling
is the simpler scheme and the one that could be tested where this script was written.
Stopping: when every parameter of interest has R-1 below CATENA_R (default 0.02, the level of the chains of v1.4),
both with the first 30% and with the first half of every chain discarded, in two checks in a row; or after
CATENA_HOURS hours (default 10). Starting again resumes every chain from its last
point and adds to it: the nights add up.

What one night gives. One step that moves the cosmology costs one run of CLASS (20 to 35 s with 2 to 5 threads on
nexus): 8 chains of 3 threads make about 10,000 such steps in 10 hours, 1,300 per chain. The chains of v1.4 (4 MPI
chains with a learned proposal, R-1 < 0.02 on every cosmological parameter) stopped at about 135,000 accepted points
per model: many times as much. The posterior is a curved valley in alpha-gamma, narrower than the proposal
covariance by a factor 2 along two axes (probes of the search of 21 December), and toy chains with that shape give
an autocorrelation time of 50 to 300 steps (../revisione_v19/efficienza_proposta.py): 4 to 25 independent points
per chain. So expect, after one night, R-1 between 0.04 and 0.25 on the parameters of the valley (alpha, gamma, H0):
means good to 0.1-0.2 sigma and widths to 5-15%. These are preliminary intervals, to be confirmed by more nights.
'stato' and the final table say what was reached; nothing is called converged if it is not.

Usage (in the run folder; on the machine of the run through ivac.sh, which sets the environment):
  python catena_stellare.py prova      checks (a few minutes): files, covariance, best fit reproduced, time and memory
  python catena_stellare.py run        starts or resumes the chains and watches them (ivac.sh puts it in background)
  python catena_stellare.py stato      progress and convergence
  python catena_stellare.py ferma      stops the chains (they resume with 'run')
  python catena_stellare.py analisi    intervals table (risultati_catena.md), also written when the chains stop
Environment: CATENA_PARALLEL=8x3   chains x threads per chain (default 8x3; the number of chains is fixed at the first start)
             CATENA_HOURS=10       hours after which this run stops by itself
             CATENA_R=0.02         R-1 at which it stops earlier
             CATENA_RUN=ivacst_pp  search whose input and best fit are used"""
import os, sys, glob, json, time, signal, tarfile, subprocess

N_CHAINS, THREADS = (int(v) for v in os.environ.get('CATENA_PARALLEL', '8x3').lower().split('x'))
os.environ['OMP_NUM_THREADS'] = os.environ['OPENBLAS_NUM_THREADS'] = str(THREADS)   # before numpy and CLASS are loaded
import numpy as np                                 # noqa: E402
import yaml                                        # noqa: E402

sys.path.insert(0, os.getcwd())                    # the run folder holds the other scripts
import intervalli_catena as ic                     # noqa: E402

RUN = os.environ.get('CATENA_RUN', 'ivacst_pp')
NAME = RUN.rsplit('_', 1)[0] + '_catena'           # ivacst_catena
PREFIX = 'catene/' + NAME
STATE, PIDFILE, LOG = PREFIX + '.stato.json', 'log/catena.pid', 'log/catena.log'
HOURS = float(os.environ.get('CATENA_HOURS', 10))
R_STOP = float(os.environ.get('CATENA_R', ic.R_TARGET))
SCALE = 1.9                                        # proposal scale, as in the chains of v1.4
OVERSAMPLE = {1: 2, 2: 2}                          # visits of a fast block per visit of the slow one: 2 for the two
OVERSAMPLE_REST = 4                                # lensing likelihoods (blocks 1 and 2), 4 for the Planck nuisances
CHECK_EVERY, POLL = 600, 20                        # seconds between convergence checks; between looks at the processes
MIN_ROWS_STOP = 300                                # rows per chain (after burn-in) before 'converged' can stop the run
SEED = 20261222


def say(msg, also_print=True):
    os.makedirs('log', exist_ok=True)
    with open(LOG, 'a') as f:
        f.write('%s  %s\n' % (time.strftime('%d/%m %H:%M'), msg))
    if also_print:
        print(msg, flush=True)


def table(path):
    head = open(path).readline().lstrip('#').split()
    return dict(zip(head, (float(v) for v in np.loadtxt(path, ndmin=2)[0])))


def spec():
    """input, best fit, covariance files and environment of the search RUN (from lancia_stellare.py: the same)"""
    import lancia_stellare as L
    s = L.spec(RUN)
    return dict(yaml=RUN + '.yaml', best='catene/%s.best.txt' % RUN, record='catene/%s.ricerca.json' % RUN,
                cov=s['cov'], env=dict(s['env']), clock=s['clock'])


def sampled(info):
    """names of the sampled parameters, in cobaya's order, and their prior bounds (None where unbounded)"""
    names, lo, hi = [], [], []
    for k, v in info['params'].items():
        if isinstance(v, dict) and 'prior' in v:
            pr = v['prior']
            names.append(k)
            flat = 'min' in pr
            lo.append(pr['min'] if flat else None); hi.append(pr['max'] if flat else None)
    return names, lo, hi


def covariance(info, files):
    """covariance of the sampled parameters from the files (cerca_minimo.load_cov: first file that has a parameter;
    the proposal width for a parameter that is in no file)"""
    import cerca_minimo as cm
    names, lo, hi = sampled(info)
    P = info['params']
    b = np.array([[P[k]['prior']['min'], P[k]['prior']['max']] if lo[i] is not None else
                  [P[k]['prior']['loc'] - 5 * P[k]['prior']['scale'], P[k]['prior']['loc'] + 5 * P[k]['prior']['scale']]
                  for i, k in enumerate(names)], dtype=float)
    C, src = cm.load_cov(files, names, P, b)
    return names, C, src, b


def best_point(s, names):
    """the best fit of the search: the exact point of its record if there (the .best.txt has 10 digits)"""
    t = table(s['best'])
    if os.path.exists(s['record']):
        j = json.load(open(s['record']))
        if 'best' in j and j['names'] == names:
            return np.array(j['best']['x'], dtype=float), float(j['best']['minuslogpost']), s['record']
    return np.array([t[k] for k in names]), t['minuslogpost'], s['best']


def stored_chi2(origin):
    """chi2 of every likelihood at the best fit of the search, by its short name (from the record or from .best.txt)"""
    if origin.endswith('.json'):
        c = json.load(open(origin))['best'].get('chi2', {})
    else:
        c = {k[6:]: v for k, v in table(origin).items() if k.startswith('chi2__') and '.' in k}
    return {k.split('.')[-1]: float(v) for k, v in c.items()}


def reproduced(f, f0, now, old, exact):
    """is the best fit of the search reproduced? CLASS returns the CMB spectra in one of two numerical states, which
    the last digits of a parameter can switch (prova_rumore.py): up to 0.4 in -log posterior, all of it in the
    high-l Planck chi2. So: every other term of the chi2 within 0.05 (a wrong input, N-body correction or clock
    table moves them), and the total within 0.02, or within 0.6 if only the high-l Planck term differs."""
    now = {k.split('.')[-1]: v for k, v in now.items()}
    terms = {k: now[k] - old[k] for k in now if k in old}
    bad = ['%s %+.2f' % (k, v) for k, v in terms.items() if 'TTTEEE' not in k and abs(v) > 0.05]
    if bad:
        return False, 'FAILED: the best fit is not reproduced; chi2 terms that differ: ' + ', '.join(bad)
    if abs(f - f0) <= 0.02:
        return True, 'ok: the best fit of the search is reproduced'
    if abs(f - f0) <= 0.6 and (terms or not exact):
        return True, 'ok: the best fit is reproduced up to the numerical state of CLASS (high-l Planck chi2 %+.2f%s)' % (
            sum(v for k, v in terms.items() if 'TTTEEE' in k), '' if exact else '; rounded point')
    return False, 'FAILED: the best fit is not reproduced (-log posterior %+.3f)' % (f - f0)


def blocks_from_model(model, names):
    """parameter blocks by speed, from cobaya's own dependencies: theory first, then one block per set of likelihoods"""
    from cobaya.likelihood import Likelihood
    dep = model.sampled_dependence
    slow, fast = [], {}
    for p in names:
        if any(not isinstance(c, Likelihood) for c in dep[p]):
            slow.append(p)
        else:
            fast.setdefault(tuple(sorted(c.get_name() for c in dep[p])), []).append(p)
    return [slow] + list(fast.values()), ['theory'] + ['+'.join(n.split('.')[-1] for n in k) for k in fast]


def chain_yaml(i):
    return '%s_%d.yaml' % (NAME, i)


def prepare(state):
    """writes the input of the chains that do not have one yet (an existing input is never rewritten: the chain
    resumes with it); returns the state with the starting points"""
    s = spec()
    info = yaml.safe_load(open(s['yaml']))
    names, C, src, b = covariance(info, s['cov'])
    x0, f0, origin = best_point(s, names)
    covfile = PREFIX + '.proposta.covmat'
    if not os.path.exists(covfile):
        np.savetxt(covfile, C, header=' '.join(names), comments='# ')
    L = np.linalg.cholesky(C)
    eps = 1e-3 * (b[:, 1] - b[:, 0])
    blocking = [[1 if n == 0 else OVERSAMPLE.get(n, OVERSAMPLE_REST), blk] for n, blk in enumerate(state['blocks'])]
    state.setdefault('start', {})
    for i in range(1, state['chains'] + 1):
        if os.path.exists(chain_yaml(i)):
            continue
        z = np.random.default_rng(SEED + i).standard_normal(len(names))
        x = np.clip(x0 + L @ z, b[:, 0] + eps, b[:, 1] - eps)     # a draw of the Gaussian of the proposal covariance
        ci = yaml.safe_load(open(s['yaml']))
        for k, v, sig in zip(names, x, np.sqrt(np.diag(C))):       # narrow 'ref': cobaya draws again nearby if the
            ci['params'][k]['ref'] = {'dist': 'norm', 'loc': float(v), 'scale': float(0.02 * sig)}   # point fails
        mc = {'covmat': covfile, 'proposal_scale': SCALE, 'learn_proposal': False, 'measure_speeds': False,
              'drag': False, 'max_tries': 10000, 'output_every': '60s',
              'Rminus1_stop': 1e-5, 'Rminus1_cl_stop': 1e-5}        # the chains are stopped from here, never by themselves
        if len(blocking) > 1:
            mc['blocking'] = blocking
        ci['sampler'] = {'mcmc': mc}
        ci['output'] = '%s_%d' % (PREFIX, i)
        for k in ('resume', 'force', 'debug', 'minimize'):
            ci.pop(k, None)
        yaml.safe_dump(ci, open(chain_yaml(i), 'w'), sort_keys=False)
        state['start'][str(i)] = [float(v) for v in x]
    state.update(run=RUN, names=names, best=s['best'], best_minuslogpost=f0, best_origin=origin, covmat=s['cov'],
                 covmat_source=src, env=s['env'])
    json.dump(state, open(STATE, 'w'), indent=1)
    return state


# ---------------- checks before the start ----------------
def check():
    ok = True
    s = spec()
    need = [s['yaml'], s['best'], 'cerca_minimo.py', 'intervalli_catena.py', 'lancia_stellare.py', 'ivac_theory.py',
            'shear_like.py'] + s['cov'] + ([s['clock']] if s['clock'] else []) \
        + ([s['env']['IVAC_NBODY_CORR']] if 'IVAC_NBODY_CORR' in s['env'] else [])
    for f in need:
        if not os.path.exists(f):
            print('MISSING: %s' % f); ok = False
    if not ok:
        print('\nchecks FAILED (stage pp of lancia_stellare.py must have been run in this folder)')
        return 1
    info = yaml.safe_load(open(s['yaml']))
    if s['clock'] and next(iter(info['theory'].values())).get('clock_file') != s['clock']:
        print('FAILED: %s does not use %s' % (s['yaml'], s['clock'])); ok = False
    names, C, src, b = covariance(info, s['cov'])
    missing = [k for k in names if src[k] == 'proposal']
    print('%d sampled parameters; covariance from %s%s' % (len(names), ', '.join(s['cov']),
          '; NOT in the covariance (proposal width used): %s' % missing if missing else ''))
    try:
        np.linalg.cholesky(C)
    except np.linalg.LinAlgError:
        print('FAILED: the covariance is not positive definite'); ok = False
    x0, f0, origin = best_point(s, names)
    if np.any(x0 <= b[:, 0]) or np.any(x0 >= b[:, 1]):
        print('FAILED: the best fit is outside the prior for %s' % [k for k, v, r in zip(names, x0, b) if not r[0] < v < r[1]])
        ok = False
    # the posterior at the best fit, with the input and the environment of the chains and their number of threads
    env0 = dict(os.environ)
    os.environ.update(s['env'])
    import cerca_minimo as cm
    t0 = time.time()
    T = cm.CobayaTarget(info)
    if T.names != names:
        print('FAILED: the sampled parameters of the model are not those of the input: %s' % T.names); return 1
    t1 = time.time(); f = T.f(x0); dt = time.time() - t1
    d = T.detail(x0)
    print('model ready in %.0f s; one evaluation %.1f s with %d threads' % (t1 - t0, dt, THREADS))
    print('chi2 at the best fit: ' + ', '.join('%s %.2f' % (k.split('.')[-1], v) for k, v in d['chi2'].items()))
    print('best fit of the search (%s): -log posterior %.3f here, %.3f stored (difference %+.3f)' % (origin, f, f0, f - f0))
    good, msg = reproduced(f, f0, d['chi2'], stored_chi2(origin), origin.endswith('.json'))
    print('  ' + msg); ok &= good
    blocks, bnames = blocks_from_model(T.model, names)
    x1 = x0.copy(); fast_time = []
    for blk, nm in zip(blocks[1:], bnames[1:]):    # time of a step of each fast block (CLASS is not run again)
        k = names.index(blk[0]); x1[k] = x0[k] + 0.01 * C[k, k] ** 0.5
        t1 = time.time(); T.f(x1); fast_time.append(time.time() - t1); x1[k] = x0[k]
    print('blocks: ' + '; '.join('%d %s%s' % (len(blk), nm, '' if n == 0 else ' (%.2f s)' % fast_time[n - 1])
                                 for n, (blk, nm) in enumerate(zip(blocks, bnames))))
    over = [1 if n == 0 else OVERSAMPLE.get(n, OVERSAMPLE_REST) for n in range(len(blocks))]
    cycle = len(blocks[0]) * dt + sum(o * len(blk) * (tm + 0.1) for o, blk, tm in zip(over[1:], blocks[1:], fast_time))
    slow = HOURS * 3600 / cycle * len(blocks[0]) / 1.3      # chains running together: assumed 30% slower
    print('one cycle (%d steps that run CLASS, %d that do not): about %.0f s; in %g hours about %.0f runs of CLASS '
          'per chain, %.0f in all with %d chains' % (len(blocks[0]), sum(o * len(blk) for o, blk in zip(over[1:], blocks[1:])),
                                                     cycle, HOURS, slow, slow * N_CHAINS, N_CHAINS))
    print('  with an autocorrelation time of 50 to 300 such steps (toy estimates): %.0f to %.0f independent points per '
          'chain, R-1 of about %.2f to %.2f on the slowest parameters after this run' % (slow / 300, slow / 50, 50 / slow, 300 / slow))
    # memory and processors
    import resource
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6            # GB (Linux: kB)
    avail = next((float(line.split()[1]) / 1e6 for line in open('/proc/meminfo') if line.startswith('MemAvailable')), 0.)
    cores, load = os.cpu_count() or 1, os.getloadavg()[0]
    print('memory: %.1f GB per chain, %.0f GB for %d chains; available now %.0f GB' % (rss, rss * N_CHAINS, N_CHAINS, avail))
    if rss * N_CHAINS * 1.15 > avail:
        print('  FAILED: not enough free memory for %d chains (CATENA_PARALLEL=<fewer>x%d)' % (N_CHAINS, THREADS)); ok = False
    print('processors: %d threads asked of %d logical (load now %.1f)' % (N_CHAINS * THREADS, cores, load))
    if N_CHAINS * THREADS > cores:
        print('  FAILED: more threads than processors'); ok = False
    if load > 0.25 * cores:
        print('  WARNING: the machine is busy now; the chains will be slower than estimated')
    os.environ.clear(); os.environ.update(env0)
    if ok:
        old = json.load(open(STATE)) if os.path.exists(STATE) else {}
        st = dict(old, blocks=old.get('blocks', blocks), block_names=bnames, seconds_per_evaluation=dt,
                  gb_per_chain=rss, checked=time.strftime('%Y-%m-%d %H:%M'))
        if old.get('blocks', blocks) != blocks:
            print('FAILED: the blocks differ from those of the chains already started'); ok = False
        else:
            json.dump(st, open(STATE, 'w'), indent=1)
            open('log/catena_prova.ok', 'w').write(st['checked'] + '\n')
    print('\nchecks %s' % ('passed' if ok else 'FAILED'))
    return 0 if ok else 1


# ---------------- running ----------------
def alive(pid):
    try:
        os.kill(pid, 0)
    except (OSError, TypeError, ValueError):
        return False
    try:                                           # a finished child that was not collected yet does not count
        return open('/proc/%d/stat' % pid).read().rsplit(')', 1)[1].split()[0] != 'Z'
    except OSError:
        return True


def is_ours(pid, word):
    """True if the process exists and its command line contains word (a pid can be reused after a restart)"""
    try:
        return alive(pid) and word in open('/proc/%d/cmdline' % pid, 'rb').read().decode(errors='replace').replace('\0', ' ')
    except OSError:
        return False


def supervisor():
    try:
        pid = int(open(PIDFILE).read().split()[0])
    except (OSError, ValueError, IndexError):
        return None
    return pid if is_ours(pid, 'catena_stellare.py') else None


def repair(path):
    """removes a last line cut while the chain was being stopped (cobaya could not resume from it)"""
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return
    with open(path, 'rb+') as f:
        data = f.read()
        lines = data.split(b'\n')
        n = len(lines[0].split()) - (1 if lines[0].startswith(b'# ') else 0)    # columns of the header ('#weight' or '# weight')
        keep = data if data.endswith(b'\n') else data[:data.rfind(b'\n') + 1]
        body = keep.rstrip(b'\n').split(b'\n')
        while len(body) > 1 and len(body[-1].split()) != n:
            body.pop()
        new = b'\n'.join(body) + b'\n'
        if new != data:
            f.seek(0); f.write(new); f.truncate()
            say('%s: removed an unfinished last line' % path, False)


def start_chain(i, state):
    prefix = '%s_%d' % (PREFIX, i)
    repair(prefix + '.1.txt')
    for f in glob.glob(prefix + '.*.locked') + glob.glob(prefix + '.*.lock_err'):      # left by a killed process
        os.remove(f)
    resume = os.path.exists(prefix + '.updated.yaml')
    cmd = [sys.executable, '-m', 'cobaya', 'run', chain_yaml(i), '--no-mpi'] + (['-r'] if resume else [])
    env = dict(os.environ, OMP_NUM_THREADS=str(THREADS), OPENBLAS_NUM_THREADS=str(THREADS), MKL_NUM_THREADS=str(THREADS),
               **state['env'])
    if 'IVAC_NBODY_CORR' not in state['env']:
        for k in ('IVAC_NBODY_CORR', 'IVAC_NBODY_KMAX'):
            env.pop(k, None)
    log = open('log/%s_%d.log' % (NAME, i), 'a')
    log.write('\n==== %s %s\n' % (time.strftime('%d/%m %H:%M'), 'resumed' if resume else 'started')); log.flush()
    return subprocess.Popen(cmd, env=env, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL), resume


def stop_chains(procs):
    for p in procs.values():
        if p.poll() is None:
            p.terminate()
    t0 = time.time()
    while any(p.poll() is None for p in procs.values()) and time.time() - t0 < 30:
        time.sleep(0.5)
    for p in procs.values():
        if p.poll() is None:
            p.kill(); p.wait()
    for i in procs:
        repair('%s_%d.1.txt' % (PREFIX, i))


def run_all():
    os.makedirs('log', exist_ok=True); os.makedirs('catene', exist_ok=True)
    if supervisor() not in (None, os.getpid()):
        print('already running (pid %d): python catena_stellare.py stato' % supervisor()); return 1
    if not os.path.exists(STATE) or 'blocks' not in json.load(open(STATE)):
        print('the checks have not been passed yet: python catena_stellare.py prova'); return 1
    state = json.load(open(STATE))
    existing = len(glob.glob(NAME + '_*.yaml'))
    if N_CHAINS < existing:                        # chains are added, never dropped: all of them enter the table
        say('note: %d chains exist; CATENA_PARALLEL asks for %d: all the existing ones are resumed' % (existing, N_CHAINS))
    state['chains'] = max(existing, N_CHAINS)
    state = prepare(state)
    open(PIDFILE, 'w').write('%d\n' % os.getpid())
    t_end = time.time() + HOURS * 3600
    say('started: %d chains, %d threads each; stops at R-1 < %g or at %s' % (state['chains'], THREADS, R_STOP,
        time.strftime('%d/%m %H:%M', time.localtime(t_end))))
    procs, tries, born, reason = {}, {}, {}, []

    def on_signal(sig, frame):
        reason.append('stopped by hand')
    signal.signal(signal.SIGTERM, on_signal); signal.signal(signal.SIGINT, on_signal)

    def save():
        state.update(pids={str(i): p.pid for i, p in procs.items() if p.poll() is None}, supervisor=os.getpid(),
                     stops_at=t_end, threads=THREADS, r_stop=R_STOP)
        json.dump(state, open(STATE, 'w'), indent=1)

    for i in range(1, state['chains'] + 1):
        procs[i], res = start_chain(i, state); tries[i], born[i] = 1, time.time()
        say('chain %d %s' % (i, 'resumed' if res else 'started'), False)
    save()
    last_check, below = time.time(), 0
    while not reason:
        time.sleep(POLL)
        for i, p in list(procs.items()):
            if p.poll() is None or tries[i] < 0:
                continue
            if p.returncode == 0:
                say('chain %d ended by itself' % i); tries[i] = -1
            elif tries[i] >= 3 or time.time() - born[i] < 120:      # three times, or again at once: given up
                say('chain %d FAILED (exit %s; see log/%s_%d.log): not restarted' % (i, p.returncode, NAME, i)); tries[i] = -1
            else:
                say('chain %d stopped (exit %s): resumed' % (i, p.returncode))
                procs[i], _ = start_chain(i, state); tries[i] += 1; born[i] = time.time(); save()
        if all(p.poll() is not None for p in procs.values()):
            reason.append('no chain left running')
        elif time.time() > t_end:
            reason.append('time limit of %g hours reached' % HOURS)
        elif time.time() - last_check > CHECK_EVERY:
            last_check = time.time()
            c = ic.convergence(PREFIX, sampled=state['names'])
            rows = [int(n * (1 - ic.BURN)) for n in c['rows']]
            say('R-1: worst %.3f (%s), joint %.3f; rows per chain %s' % (c['worst'], c['worst_name'], c['joint'],
                                                                         ' '.join(str(n) for n in c['rows'])), False)
            good = c['chains'] == state['chains'] >= ic.MIN_CHAINS and min(rows or [0]) >= MIN_ROWS_STOP \
                and c['worst'] < R_STOP and ic.convergence(PREFIX, 0.5, state['names'])['worst'] < R_STOP
            below = below + 1 if good else 0
            if below >= 2:
                reason.append('converged: every parameter below R-1 = %g in two checks' % R_STOP)
    say('stopping the chains: %s' % reason[0])
    stop_chains(procs)
    state['pids'] = {}; state['last_stop'] = '%s  %s' % (time.strftime('%Y-%m-%d %H:%M'), reason[0])
    json.dump(state, open(STATE, 'w'), indent=1)
    try:
        os.remove(PIDFILE)
    except OSError:
        pass
    no_table = summary()
    say('stopped (%s). To go on: run again%s' % (reason[0], '' if no_table else '; table: risultati_catena.md'))
    return 0


def stop():
    pid = supervisor()
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    if pid:
        os.kill(pid, signal.SIGTERM)               # the supervisor stops its chains and writes the table
        t0 = time.time()
        while alive(pid) and time.time() - t0 < 120:
            time.sleep(1)
        if alive(pid):
            os.kill(pid, signal.SIGKILL)
    left = [int(p) for i, p in (state.get('pids') or {}).items() if is_ours(int(p), '%s_%s.yaml' % (NAME, i))]
    for p in left:                                 # chains left without a supervisor
        os.kill(p, signal.SIGTERM)
    time.sleep(3 if left else 0)
    for p in left:
        if alive(p):
            os.kill(p, signal.SIGKILL)
    for f in ic.chain_files(PREFIX):
        repair(f)
    print('stopped' if pid or left else 'not running')
    return 0


def status():
    pid = supervisor()
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    if pid:
        print('RUNNING (pid %d); stops by itself at %s or at R-1 < %g' % (
            pid, time.strftime('%d/%m %H:%M', time.localtime(state.get('stops_at', 0))), state.get('r_stop', R_STOP)))
    else:
        print('NOT RUNNING%s' % ('  (last stop: %s)' % state['last_stop'] if state.get('last_stop') else ''))
    files = ic.chain_files(PREFIX)
    if not files:
        print('no chain yet'); return 0
    print('chain   rows    steps  accepted  last output  process')
    for f in files:
        i = f[len(PREFIX) + 1:-6]
        head, d = ic.read_chain(f)
        w = d[:, 0].sum() if len(d) else 0
        p = (state.get('pids') or {}).get(i)
        print('%5s %6d %8d   %6s    %s        %s' % (i, len(d), w, '%.2f' % (len(d) / w) if w else '',
              time.strftime('%d/%m %H:%M', time.localtime(os.path.getmtime(f))),
              'running' if p and is_ours(int(p), '%s_%s.yaml' % (NAME, i)) else 'stopped'))
    worst = []
    for burn in (ic.BURN, 0.5):
        c = ic.convergence(PREFIX, burn, state.get('names', ()))
        if not c['r']:
            print('R-1: not enough rows yet (at least %d in every chain after the first %.0f%%)' % (ic.MIN_ROWS, 100 * burn)); break
        print('R-1 across %d chains, first %.0f%% discarded: worst %.3f (%s), joint on the sampled cosmological parameters %.3f'
              % (c['chains'], 100 * burn, c['worst'], c['worst_name'], c['joint']))
        print('   ' + '  '.join('%s %.3f' % kv for kv in c['r'].items()))
        worst.append(c['worst'])
        if len(worst) == 2:                        # judged on the worse of the two
            print('-> %s' % ic.verdict(max(worst), c['chains'], [int(n * 0.5) for n in c['rows']]))
    if os.path.exists(LOG):
        print('-- ' + open(LOG).read().strip().split('\n')[-1])
    return 0


def summary():
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    r = ic.summary(PREFIX, ic.BURN, state.get('best'), state.get('names', ()))
    files = ['risultati_catena.md', 'risultati_catena.json', STATE, LOG, PREFIX + '.proposta.covmat', PREFIX + '.campioni.txt'] \
        + sorted(glob.glob(NAME + '_*.yaml') + glob.glob('log/%s_*.log' % NAME) + glob.glob(PREFIX + '_*.1.txt')
                 + glob.glob(PREFIX + '_*.updated.yaml') + glob.glob(PREFIX + '_*.progress'))
    with tarfile.open('risultati_catena.tgz', 'w:gz') as t:    # everything needed to read and check the chains
        for f in files:
            if os.path.exists(f):
                t.add(f)
    print('risultati_catena.tgz written')
    return r


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'stato'
    if what in ('stato', 'analisi'):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)          # 'stato | head' ends quietly
    sys.exit({'prova': check, 'run': run_all, 'stato': status, 'ferma': stop, 'analisi': summary}[what]() or 0)

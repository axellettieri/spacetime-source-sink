"""Intervals and convergence of the Monte Carlo chains started by catena_stellare.py (independent chains, no MPI).

Reads the chain files <prefix>_<i>.1.txt written by cobaya (one process per chain), discards the first part of each
chain, and gives for every parameter of interest: mean, standard deviation, median, 68% and 95% intervals
(equal-tailed, as in analisi_catene.py), and the Gelman-Rubin statistic across the chains.

Convergence. R-1 of a parameter = variance of the chain means / mean of the chain variances (the definition of
analisi_catene.py, used for the chains of v1.4, where every cosmological parameter was below 0.02). With m chains the
standard error of the pooled mean is about sqrt((R-1) / m) posterior standard deviations: 0.05 sigma for R-1 = 0.02 and
8 chains, 0.11 sigma for R-1 = 0.1. The joint value is cobaya's own criterion (largest eigenvalue of the covariance
of the means in units of the mean covariance) restricted to the cosmological parameters that are sampled.
The chains start from points drawn around the best fit with the proposal covariance, not from one point, so that
R-1 is not artificially small at the beginning; the first BURN (30%) of every chain is discarded anyway.

Output: risultati_catena.md (table), risultati_catena.json (the same numbers), <prefix>.campioni.txt (equal-weight
sample of the chains, for the predictions).

Usage (in the run folder):  python intervalli_catena.py [prefix, default catene/ivacst_catena] [--burn 0.3]"""
import os, re, sys, glob, json, time
import numpy as np

KEYS = ['logA', 'n_s', 'omega_b', 'omega_cdm', 'tau_reio', 'H0', 'logalpha', 'loggamma', 'w0_fld', 'wa_fld',
        'ivac_alpha', 'ivac_gamma', 'Omega_m_today', 'Omega_m', 'Omega_ivac', 'sigma8', 'S8_today', 'rdrag',
        'log10T_heat_hmcode']
NOT_PARAMS = ('weight', 'minuslogpost', 'minuslogprior', 'chi2')
BURN, MIN_ROWS = 0.3, 40                          # fraction discarded; chains with fewer rows after it are left out
R_TARGET, R_USABLE = 0.02, 0.1                    # per-parameter R-1: converged (as in v1.4); usable as preliminary
MIN_CHAINS, MIN_ROWS_VERDICT = 4, 200             # below these no judgement on convergence is given
N_SAMPLES = 400                                   # rows of the equal-weight sample


def chain_files(prefix):
    files = glob.glob(prefix + '_*.1.txt')
    num = lambda f: int(re.search(r'_(\d+)\.1\.txt$', f).group(1)) if re.search(r'_(\d+)\.1\.txt$', f) else -1
    return sorted((f for f in files if num(f) > 0), key=num)


def read_chain(path):
    """column names and rows of a cobaya chain file; a last line cut while it was being written is ignored"""
    text = open(path).read()
    lines = text.split('\n')
    if text and not text.endswith('\n'):
        lines = lines[:-1]
    head = lines[0].lstrip('#').split()
    rows = [p for p in (line.split() for line in lines[1:]) if len(p) == len(head)]
    return head, (np.array(rows, dtype=float) if rows else np.zeros((0, len(head))))


def load(prefix, burn=BURN, min_rows=MIN_ROWS):
    """list of (name, columns, rows after burn-in, rows in the file) for the chains that are long enough"""
    out = []
    for f in chain_files(prefix):
        head, d = read_chain(f)
        kept = d[int(burn * len(d)):]
        if len(kept) >= min_rows:
            out.append((os.path.basename(f)[:-6], head, kept, len(d)))
    return out


def moments(x, w):
    m = np.average(x, weights=w)
    return m, np.average((x - m) ** 2, weights=w)


def quantile(x, w, q):
    o = np.argsort(x)
    c = np.cumsum(w[o]) / w.sum()
    return [float(x[o][min(np.searchsorted(c, v), len(x) - 1)]) for v in q]


def rminus1(chains, col):
    """variance of the chain means over the mean of the chain variances, for one column"""
    mv = [moments(d[:, col], d[:, 0]) for _, _, d, _ in chains]
    within = np.mean([v for _, v in mv])
    return float(np.var([m for m, _ in mv], ddof=1) / within) if within > 0 and len(mv) > 1 else float('nan')


def rminus1_joint(chains, cols):
    """cobaya's criterion on a set of columns: largest eigenvalue of cov(means) in units of the mean covariance"""
    if len(chains) < 2 or not cols:
        return float('nan')
    means, covs = [], []
    for _, _, d, _ in chains:
        w, x = d[:, 0], d[:, cols]
        m = np.average(x, weights=w, axis=0)
        means.append(m); covs.append(np.cov((x - m).T, aweights=w, ddof=0).reshape(len(cols), len(cols)))
    W, B = np.mean(covs, axis=0), np.atleast_2d(np.cov(np.array(means).T))
    s = np.sqrt(np.diag(W))
    if not np.all(s > 0):
        return float('nan')
    try:
        Linv = np.linalg.inv(np.linalg.cholesky(W / np.outer(s, s)))
        return float(np.max(np.abs(np.linalg.eigvalsh(Linv @ (B / np.outer(s, s)) @ Linv.T))))
    except np.linalg.LinAlgError:
        return float('nan')


def convergence(prefix, burn=BURN, sampled=()):
    """per-parameter R-1 of the parameters of interest, their worst value, and the joint value on the sampled ones"""
    chains = load(prefix, burn)
    if len(chains) < 2:
        return dict(chains=len(chains), rows=[n for *_, n in chains], worst=float('nan'), worst_name='', joint=float('nan'), r={})
    if len(chains) < len(chain_files(prefix)):     # a chain still too short: the others are not judged without it
        return dict(chains=len(chains), rows=[n for *_, n in chains], worst=float('nan'), worst_name='(a chain is too short)',
                    joint=float('nan'), r={})
    head = chains[0][1]
    r = {k: rminus1(chains, head.index(k)) for k in KEYS if k in head}
    r = {k: v for k, v in r.items() if np.isfinite(v)}
    worst = max(r, key=r.get) if r else ''
    cols = [head.index(k) for k in sampled if k in head and k in KEYS]
    return dict(chains=len(chains), rows=[n for *_, n in chains], worst=r.get(worst, float('nan')), worst_name=worst,
                joint=rminus1_joint(chains, cols), r=r)


def verdict(worst, m, rows=None):
    """worst: the larger of the worst R-1 with the first 30% and with the first half discarded; m: chains"""
    if not np.isfinite(worst) or m < MIN_CHAINS or (rows is not None and min(rows) < MIN_ROWS_VERDICT):
        return ('too little to judge (at least %d chains with %d rows each after the burn-in are needed; R-1 from '
                'fewer is not reliable)' % (MIN_CHAINS, MIN_ROWS_VERDICT))
    err = (worst / m) ** 0.5
    if worst < R_TARGET:
        return 'converged (every parameter below %.2f, as the chains of v1.4)' % R_TARGET
    if worst < R_USABLE:
        return ('usable as PRELIMINARY (worst R-1 %.3f: means known to about %.2f sigma); not converged to %.2f'
                % (worst, err, R_TARGET))
    return 'NOT converged (worst R-1 %.2f: means uncertain by about %.2f sigma)' % (worst, err)


def summary(prefix, burn=BURN, best_file=None, sampled=(), out_md='risultati_catena.md'):
    chains = load(prefix, burn)
    if not chains:
        print('no chain with at least %d rows after the first %.0f%% under %s_*.1.txt' % (MIN_ROWS, 100 * burn, prefix))
        return 1
    head = chains[0][1]
    D = np.concatenate([d for _, _, d, _ in chains]); w = D[:, 0]
    best = {}
    if best_file and os.path.exists(best_file):
        bh = open(best_file).readline().lstrip('#').split()
        best = dict(zip(bh, np.loadtxt(best_file, ndmin=2)[0]))
    conv, conv50 = convergence(prefix, burn, sampled), convergence(prefix, 0.5, sampled)
    m = len(chains)
    worst = max(conv['worst'], conv50['worst']) if np.isfinite(conv50['worst']) else conv['worst']
    steps = [float(d[:, 0].sum()) for _, _, d, _ in chains]
    res = dict(prefix=prefix, burn=burn, chains=m, rows_after_burn=[len(d) for _, _, d, _ in chains],
               rows_in_files=[n for *_, n in chains], steps_after_burn=steps, written=time.strftime('%Y-%m-%d %H:%M'),
               acceptance=float(len(D) / w.sum()), worst=conv['worst'], worst_name=conv['worst_name'],
               worst_half=conv50['worst'], worst_name_half=conv50['worst_name'], joint=conv['joint'],
               verdict=verdict(worst, m, [len(d) for _, _, d, _ in chains]), parameters={})
    lines = ['# Monte Carlo chains: intervals (%s)' % os.path.basename(prefix), '',
             '%d independent chains, %d rows after discarding the first %.0f%% of each (rows per chain: %s); '
             'acceptance %.2f. Written %s.' % (m, len(D), 100 * burn, ', '.join(str(len(d)) for _, _, d, _ in chains),
                                              res['acceptance'], res['written']), '',
             '**Convergence: %s.** Worst parameter: %s, R-1 = %.3f; discarding the first half: %s, %.3f. Cobaya\'s '
             'joint criterion on the sampled cosmological parameters: %.3f. R-1 = variance of the chain means / mean '
             'variance; the standard error of a mean is about sqrt((R-1) / %d) sigma; with %d chains R-1 itself is '
             'known to about %.0f%%.'
             % (res['verdict'], conv['worst_name'], conv['worst'], conv50['worst_name'], conv50['worst'], conv['joint'],
                m, m, 100 * (2 / max(m - 1, 1)) ** 0.5), '',
             '| Parameter | Mean | Sigma | Median | 68% interval | 95% interval | R-1 | R-1 (half) | Best fit (search) |',
             '|---|---|---|---|---|---|---|---|---|']
    names = [k for k in KEYS if k in head] + [k for k in head if k not in KEYS and k not in NOT_PARAMS
                                              and not k.startswith(('chi2__', 'minuslogprior__'))]
    for k in names:
        x = D[:, head.index(k)]
        mu, var = moments(x, w)
        q = quantile(x, w, (0.025, 0.16, 0.5, 0.84, 0.975))
        r30 = rminus1(chains, head.index(k)) if m > 1 else float('nan')
        r50 = conv50['r'].get(k, float('nan'))
        res['parameters'][k] = dict(mean=float(mu), sigma=float(var ** 0.5), median=q[2], lo68=q[1], hi68=q[3], lo95=q[0],
                                    hi95=q[4], rminus1=r30, rminus1_half=r50, best=float(best[k]) if k in best else None)
        if k in KEYS:
            lines.append('| %s | %.5g | %.2g | %.5g | %.5g – %.5g | %.5g – %.5g | %.3f | %s | %s |' % (
                k, mu, var ** 0.5, q[2], q[1], q[3], q[0], q[4], r30, '%.3f' % r50 if np.isfinite(r50) else '',
                '%.5g' % best[k] if k in best else ''))
    post = D[:, head.index('minuslogpost')]
    res['minuslogpost_min'], res['minuslogpost_mean'] = float(post.min()), float(np.average(post, weights=w))
    lines += ['', '-log posterior in the chains: lowest %.3f, mean %.3f%s. Mean chi2: %.2f.' % (
        post.min(), res['minuslogpost_mean'],
        ' (best fit of the search: %.3f)' % best['minuslogpost'] if 'minuslogpost' in best else '',
        np.average(D[:, head.index('chi2')], weights=w)) if 'chi2' in head else '',
        '', 'The nuisance parameters are in `risultati_catena.json`. Equal-weight sample of %d rows: `%s.campioni.txt`.'
        % (N_SAMPLES, prefix)]
    # equal-weight sample (systematic resampling by weight), for the predictions
    rng = np.random.default_rng(1)
    c = np.cumsum(w) / w.sum()
    pick = np.minimum(np.searchsorted(c, (rng.uniform() + np.arange(N_SAMPLES)) / N_SAMPLES), len(D) - 1)
    S = D[pick].copy(); S[:, 0] = 1.
    np.savetxt(prefix + '.campioni.txt', S, fmt='%.10g', header=' '.join(head), comments='#')
    text = '\n'.join(lines) + '\n'
    open(out_md, 'w').write(text)
    json.dump(res, open(out_md[:-3] + '.json', 'w'), indent=1)
    print(text)
    return 0


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('prefix', nargs='?', default='catene/ivacst_catena')
    ap.add_argument('--burn', type=float, default=BURN)
    a = ap.parse_args()
    st = json.load(open(a.prefix + '.stato.json')) if os.path.exists(a.prefix + '.stato.json') else {}
    sys.exit(summary(a.prefix, a.burn, st.get('best'), st.get('names', ())))

"""Writes previsioni_stellare.md, the frozen predictions of the stellar clock, from predizioni_stellare.csv
(predizioni_stellare.py) and the convergence line of risultati_catena.md (catena_stellare.py).

Usage: python scrivi_previsioni.py <predizioni_stellare.csv> <risultati_catena.md> [date, e.g. 24 December 2026]"""
import csv
import re
import sys

CSV, CHAINS = sys.argv[1], sys.argv[2]
DATE = sys.argv[3] if len(sys.argv) > 3 else 'DATE'
P = {r['quantity']: r for r in csv.DictReader(open(CSV))}

# DESI DR2 measured values and the predictions deposited on 17 November 2026 (emergent clock), from section 4.10
# of the article (v1.8): sample, quantity key, measured value, error, prediction of 17 November
BAO = [('BGS', 'D_V/r_d(z=0.295)', 7.942, 0.076, 7.915), ('LRG1', 'D_M/r_d(z=0.510)', 13.588, 0.168, 13.271),
       ('LRG1', 'D_H/r_d(z=0.510)', 21.863, 0.429, 22.400), ('LRG2', 'D_M/r_d(z=0.706)', 17.351, 0.180, 17.420),
       ('LRG2', 'D_H/r_d(z=0.706)', 19.455, 0.334, 19.979), ('LRG3+ELG1', 'D_M/r_d(z=0.934)', 21.576, 0.162, 21.688),
       ('LRG3+ELG1', 'D_H/r_d(z=0.934)', 17.641, 0.201, 17.514), ('ELG2', 'D_M/r_d(z=1.321)', 27.601, 0.325, 27.781),
       ('ELG2', 'D_H/r_d(z=1.321)', 14.176, 0.225, 14.130), ('QSO', 'D_M/r_d(z=1.484)', 30.512, 0.764, 29.987),
       ('QSO', 'D_H/r_d(z=1.484)', 12.817, 0.518, 12.967), ('Lya', 'D_M/r_d(z=2.330)', 38.989, 0.532, 38.980),
       ('Lya', 'D_H/r_d(z=2.330)', 8.632, 0.101, 8.709)]


def band(k, nd=3):
    r = P[k]
    f = '%%.%df' % nd
    return '%s (%s – %s)' % (f % float(r['median']), f % float(r['lo68']), f % float(r['hi68']))


def pct(k, ref):
    return '%+.2f%%' % (100 * (float(P[k]['median']) / float(P[k][ref]) - 1))


def name(k):
    q, z = k.split('(z=')
    return q.replace('_', '\\_'), z.rstrip(')')


conv = next((ln.strip('* \n') for ln in open(CHAINS) if 'Convergence' in ln), 'convergence: see risultati_catena.md')
nrows = next((re.search(r'(\d+) rows', ln).group(1) for ln in open(CHAINS) if 'independent chains' in ln), '?')

out = ['# Predictions of the source–sink model with the stellar clock for full DESI and Euclid', '',
       '**Frozen on %s**, before the cosmological results of the full five-year DESI survey and of Euclid DR1. '
       'Deposited in the repository with the date of the commit; not to be changed afterwards (any later '
       'recomputation goes in a separate file).' % DATE, '',
       '**What.** The source–sink model with the stellar clock (Madau & Dickinson 2014 star-formation history; no '
       'tuned parameter; one parameter more than ΛCDM), fitted to Planck (low-ℓ TT and EE, NPIPE CamSpec high-ℓ), '
       'ACT DR6 + Planck CMB lensing, DESI DR2 BAO, Pantheon+, KiDS-Legacy and DES Y6 cosmic shear, with the '
       'non-linear spectrum from HMcode and the N-body correction (`protocollo_stellare.md`, reference row). '
       'Medians and 68%% intervals over an equal-weight sample of the Monte Carlo chains (`catena_stellare.py`, '
       '%s rows after burn-in), each point run through the modified CLASS (`predizioni_stellare.py`). '
       'ΛCDM and w0wa: their best fits to the same data (single points; no chains were run for them).' % nrows, '',
       '**Chains.** %s' % conv, '',
       '**Relation to the predictions of 17 November 2026.** Those were made with the emergent clock and are not '
       'changed; the last column of the first table repeats them for comparison.', '',
       '## 1. BAO distances (DESI)', '',
       '| Sample | Quantity | z | Stellar clock | ΛCDM | Model − ΛCDM | w0wa | DESI DR2 measured | 17 Nov (emergent) |',
       '|---|---|---|---|---|---|---|---|---|']
for s, k, m, e, nov in BAO:
    q, z = name(k)
    out.append('| %s | %s | %s | %s | %.3f | %s | %.3f | %.3f ± %.3f | %.3f |' % (
        s, q, z, band(k), float(P[k]['lcdm_bestfit']), pct(k, 'lcdm_bestfit'), float(P[k]['w0wa_bestfit']), m, e, nov))
out += ['', '## 2. Expansion rate H(z) [km/s/Mpc]', '', '| z | Stellar clock | ΛCDM | Model − ΛCDM | w0wa |',
        '|---|---|---|---|---|']
for k in [k for k in P if k.startswith('H(z=')]:
    out.append('| %s | %s | %.2f | %s | %.2f |' % (name(k)[1], band(k, 2), float(P[k]['lcdm_bestfit']),
                                                 pct(k, 'lcdm_bestfit'), float(P[k]['w0wa_bestfit'])))
out += ['', '## 3. Growth rate fσ8 (redshift-space distortions)', '',
        'The velocity growth, which redshift-space distortions measure (code/finali/README.md).', '',
        '| z | Stellar clock | ΛCDM | Model − ΛCDM | w0wa |', '|---|---|---|---|---|']
for k in [k for k in P if k.startswith('fsigma8 velocity')]:
    out.append('| %s | %s | %.3f | %s | %.3f |' % (name(k)[1], band(k), float(P[k]['lcdm_bestfit']),
                                                 pct(k, 'lcdm_bestfit'), float(P[k]['w0wa_bestfit'])))
out += ['', '## 4. Lensing against velocities: E_G', '',
        'E_G compares the lensing signal with the galaxy velocities around the same overdensities. Lensing responds to '
        'the excess mass ρ̄δ, which the uniformly created matter does not change: the model gives nearly the same E_G '
        'as ΛCDM (within 1–2%), well below the precision of current measurements (10–15%). **E_G is not expected to '
        'distinguish the models.** (The density contrast δ itself, and with it σ8, is diluted in the model; that '
        'dilution is not seen by lensing or by redshift-space distortions separately.)', '',
        '| z | Stellar clock | ΛCDM | w0wa |', '|---|---|---|---|']
for k in [k for k in P if k.startswith('E_G')]:
    out.append('| %s | %s | %.3f | %.3f |' % (name(k)[1], band(k), float(P[k]['lcdm_bestfit']),
                                            float(P[k]['w0wa_bestfit'])))
out += ['', '## 5. Amplitudes', '', '| Quantity | Stellar clock | ΛCDM | w0wa |', '|---|---|---|---|']
for k, lab in (('sigma8*Omega_m', 'σ8·Ωm (amplitude of the weak-lensing signal)'), ('sigma8', 'σ8'),
               ('Omega_m', 'Ωm today'), ('S8', 'S8 = σ8 (Ωm/0.3)^0.5')):
    out.append('| %s | %s | %.3f | %.3f |' % (lab, band(k), float(P[k]['lcdm_bestfit']), float(P[k]['w0wa_bestfit'])))
out += ['', 'σ8, Ωm and S8 of the model are defined with today\'s matter, which has grown by about a quarter since '
        'early times; they cannot be compared directly with the S8 that surveys derive assuming ΛCDM. The fit to the '
        'weak-lensing data is in the χ² of the analysis.', '',
        '## 6. What can decide', '',
        '- **The radial BAO distance at high redshift.** The model predicts D_H/r_d larger than ΛCDM by %s at '
        'z = 1.32, %s at z = 1.48 and %s at z = 2.33 (Lyman-α forest), and by %s / %s / %s than w0wa, with a 68%% '
        'band of about ±%.1f%%. This is the sharpest prediction. The final DESI data contain DR2, already used in the '
        'fit: the independent part is the new DESI data and Euclid.' % (
            pct('D_H/r_d(z=1.321)', 'lcdm_bestfit'), pct('D_H/r_d(z=1.484)', 'lcdm_bestfit'),
            pct('D_H/r_d(z=2.330)', 'lcdm_bestfit'), pct('D_H/r_d(z=1.321)', 'w0wa_bestfit'),
            pct('D_H/r_d(z=1.484)', 'w0wa_bestfit'), pct('D_H/r_d(z=2.330)', 'w0wa_bestfit'),
            50 * (float(P['D_H/r_d(z=2.330)']['hi68']) - float(P['D_H/r_d(z=2.330)']['lo68']))
            / float(P['D_H/r_d(z=2.330)']['median'])),
        '- **Below z ≈ 1** the model predicts distances different from ΛCDM by %s to %s, close to w0wa.' % (
            min((pct(k, 'lcdm_bestfit') for _, k, *_ in BAO if float(name(k)[1]) < 1), key=lambda v: float(v[:-1])),
            max((pct(k, 'lcdm_bestfit') for _, k, *_ in BAO if float(name(k)[1]) < 1), key=lambda v: float(v[:-1]))),
        '- **Growth (fσ8, E_G)**: within 1–2% of ΛCDM and w0wa; not decisive with the expected errors.',
        '- **Criterion, fixed now:** the model is disfavoured if the full-DESI or Euclid value of D_H/r_d at z = 2.33 '
        'or z = 1.48 lies outside the 95% band of the model by more than twice its own measurement error; it is '
        'supported (not confirmed) if both values lie within the 68% band of the model plus one measurement error, '
        'while the ΛCDM best fit lies more than two measurement errors away.', '',
        '## 7. Limits', '',
        '- The intervals are those of the model given its assumptions; they do not include the numerical noise of '
        'CLASS (about ±0.4 in χ², `revisione_v19/`) or the modelling choices (uniform exchange, created matter '
        'following the local flow, N-body correction).',
        '- ΛCDM and w0wa are single best fits: their own spread is not shown.',
        '- Equal-weight sample of 400 points: medians are known to about 0.05σ, the 68% limits to about 0.1σ.']
open('previsioni_stellare.md', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))

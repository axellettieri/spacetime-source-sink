"""Extract from the official public files what the shear likelihoods need, into small .npz files.

KiDS-Legacy (Wright et al. 2025): COSEBIs E_n, n = 1..6, theta 2-300 arcmin (fiducial statistic), covariance,
n(z) of the 6 bins, covariance of the n(z) shifts, mass-dependent IA prior (CosmoPipe), W_n filter tables.
DES Y6 (DES Collaboration 2026, public data vector shipped with cosmosis-standard-library): xi+ and xi- of the
4 source bins with the official scale cuts of the DES Y6 cosmic-shear analysis with NLA intrinsic alignments
(267 points; read from the header of the official NLA chain, shear_nla_wolensbin2_lcdm_DV0723_R0723.txt), covariance block, n(z) and the n(z) mode basis, joint prior of
the shear calibration and n(z) mode amplitudes.
Usage: python prepara_dati.py <KiDS release folder> <cosmosis-standard-library folder> <CosmoPipe folder> <DES NLA chain>"""
import sys, re, numpy as np
from astropy.io import fits

kids, csl, cpipe, deschain = sys.argv[1:5]

# ---------------- KiDS-Legacy COSEBIs ----------------
h = fits.open(f'{kids}/data/KiDS_Legacy_cosebis.fits')
En = h['En'].data
keep = En['ANGBIN'] <= 6
cov = h['COVMAT'].data[:420, :420][np.ix_(keep, keep)]
nz = h['NZ_SOURCE'].data
z = np.concatenate([[0.], nz['Z_MID']])
n = np.array([np.concatenate([[0.], nz[f'BIN{i}']]) for i in range(1, 7)])
W = []
for m in range(1, 7):
    t = np.loadtxt(f'{cpipe}/config/cosebis/WnLog/WnLog{m}-2.00-300.00.table')
    W.append(t[:, 1])
lnl = t[:, 0]
np.savez_compressed('dati/kids_legacy_cosebis.npz',
                    bin1=En['BIN1'][keep], bin2=En['BIN2'][keep], mode=En['ANGBIN'][keep], data=En['VALUE'][keep],
                    cov=cov, z=z, nz=n, dz_cov=np.loadtxt(f'{kids}/data/Nz_covariance.txt'),
                    dz_uncorr_mean=np.array([2.5374, -2.44484, -1.37982, -0.494275, 1.40234, 6.26323]),
                    ia_cov=np.loadtxt(f'{cpipe}/ia_models/mass_dependent_ia/massdep_cov.txt'),
                    ia_uncorr_mean=np.array([19.77069603580704893, 30.74866003109325874, 44.30836735636641777,
                                             -32.06136674281972887, 143.9212386242852517, -137.8196728635030013,
                                             -202.8513316870826202, 419.8363708097585913]),
                    f_r=np.array([0.158, 0.198, 0.206, 0.258, 0.207, 0.026]), log10_m_piv=13.5,
                    lnl=lnl, W=np.array(W))
print('KiDS: %d data points' % keep.sum())

# ---------------- DES Y6 cosmic shear ----------------
f = f'{csl}/likelihood/des-y6/3x2pt/3x2pt_2025-07-28-20h_UNBLINDED_wmask_nob2.fits'
h = fits.open(f)
cuts = {}
for line in open(deschain):
    if not line.startswith('#'):
        break
    m = re.match(r'#*\s*angle_range_(xi[pm])_(\d)_(\d)\s*=\s*([\d.]+)\s+([\d.]+)', line)
    if m:
        cuts[(m[1], int(m[2]), int(m[3]))] = (float(m[4]), float(m[5]))
sel, rows = [], []
for k, name in enumerate(['xip', 'xim']):
    d = h[name].data
    for r in range(len(d)):
        lo, hi = cuts[(name, d['BIN1'][r], d['BIN2'][r])]
        ok = lo <= d['ANG'][r] <= hi
        if ok:
            sel.append(k * 260 + r)
            rows.append((k, d['BIN1'][r], d['BIN2'][r], d['ANGLEMIN'][r], d['ANGLEMAX'][r], d['VALUE'][r]))
rows = np.array(rows)
cov = h['COVMAT'].data[np.ix_(sel, sel)]
nz = h['nz_source'].data
U = np.load(f'{csl}/likelihood/des-y6/3x2pt/U_source_v3d1.npz')['U']
np.savez_compressed('dati/des_y6_shear.npz', pm=rows[:, 0].astype(int), bin1=rows[:, 1].astype(int),
                    bin2=rows[:, 2].astype(int), tmin=rows[:, 3], tmax=rows[:, 4], data=rows[:, 5], cov=cov,
                    z=nz['Z_MID'], nz=np.array([nz[f'BIN{i}'] for i in range(1, 5)]), U=U,
                    mu_prior=np.loadtxt(f'{csl}/likelihood/des-y6/3x2pt/mean_multigauss.asc'),
                    cov_prior=np.loadtxt(f'{csl}/likelihood/des-y6/3x2pt/covmat_multigauss.asc'))
print('DES Y6: %d data points (xi+ %d, xi- %d)' % (len(rows), (rows[:, 0] == 0).sum(), (rows[:, 0] == 1).sum()))

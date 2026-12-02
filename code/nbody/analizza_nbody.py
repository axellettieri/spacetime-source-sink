"""Ratio of non-linear boosts, source-sink model / LCDM, from paired simulations, compared with HMcode.
R(k,z) = [P_ivac / P_lcdm]_simulation / [P_ivac / P_lcdm]_linear CLASS
R_HM   = same ratio with HMcode 2020 (no baryons), true growth and constant-vacuum versions.
Large box for k < K_SPLIT, small box above; seeds averaged. Output: confronto_nbody.txt and correzione_nbody.npz
(C(k,z) = R_sim / R_HM_true, the correction to apply to HMcode with true growth).
Usage (in ~/calcoli_finali/nbody): python analizza_nbody.py"""
import glob, re, numpy as np

K_SPLIT = 0.5
TL, TI = np.load('tables_lcdm.npz'), np.load('tables_ivac.npz')
zout = [float(z) for z in TI['zout']]
runs = {}
for f in glob.glob('sim_ivac_L*_s*.npz'):
    L, s = re.findall(r'L(\d+)_s(\d+)', f)[0]
    g = f.replace('sim_ivac', 'sim_lcdm')
    try:
        runs.setdefault(int(L), []).append((np.load(f), np.load(g)))
    except FileNotFoundError:
        pass
interp = lambda T, key, k: np.exp(np.interp(np.log(k), np.log(T['k']), np.log(T[key])))
out, lines = {}, []
for z in zout:
    ks, Rs = [], []
    for L in sorted(runs, reverse=True):
        acc = []
        for I, C in runs[L]:
            k = I['k']
            shotI, shotC = float(I['shot_z%.2f' % z]), float(C['shot_z%.2f' % z])
            acc.append((I['P_z%.2f' % z] - shotI) / (C['P_z%.2f' % z] - shotC))
        k = runs[L][0][0]['k']
        R = np.mean(acc, axis=0) / (interp(TI, 'Plin_z%.2f' % z, k) / interp(TL, 'Plin_z%.2f' % z, k))
        big = L == max(runs)
        kmax_ok = 0.5 * np.pi * runs[L][0][0]['NG'] / L          # half the grid Nyquist frequency
        sel = (k < K_SPLIT) if big else ((k >= K_SPLIT) & (k < kmax_ok))
        if len(runs) == 1:
            sel = k < kmax_ok
        ks.append(k[sel]); Rs.append(R[sel])
    k = np.concatenate(ks); R = np.concatenate(Rs)
    lin = interp(TI, 'Plin_z%.2f' % z, k) / interp(TL, 'Plin_z%.2f' % z, k)
    Rt = interp(TI, 'Phm_true_z%.2f' % z, k) / interp(TL, 'Phm_true_z%.2f' % z, k) / lin
    Rc = interp(TI, 'Phm_const_z%.2f' % z, k) / interp(TL, 'Phm_true_z%.2f' % z, k) / lin
    out['k_z%.2f' % z], out['R_sim_z%.2f' % z], out['C_z%.2f' % z] = k, R, R / Rt
    lines.append('z = %.2f' % z)
    lines.append('   k [1/Mpc]   R_sim    R_HMcode(true growth)   R_HMcode(constant vacuum)')
    for kk in (0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 3.0):
        if k.min() <= kk <= k.max():
            i = np.argmin(abs(np.log(k / kk)))
            lines.append('   %6.2f     %6.3f        %6.3f                  %6.3f' % (k[i], R[i], Rt[i], Rc[i]))
np.savez('correzione_nbody.npz', zout=np.array(zout), **out)
open('confronto_nbody.txt', 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))

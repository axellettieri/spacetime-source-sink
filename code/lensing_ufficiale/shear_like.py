"""Cobaya likelihoods for galaxy weak lensing (cosmic shear) with the official public data of
KiDS-Legacy (COSEBIs, Wright et al. 2025) and DES Y6 (xi+/-, DES Collaboration 2026).

Written for this project, following the official pipelines (cosmosis-standard-library, KiDS CosmoPipe):
  - Limber projection of the non-linear matter power spectrum from the theory code (CLASS + HMcode 2020 with
    baryonic feedback, log10 T_AGN free, as in both surveys);
  - lensing kernel with the actual matter density rho_m(z) (in the source-sink model matter is not conserved,
    so the usual Omega_m0 (1+z)^3 would be wrong): k^2 Phi = 4 pi G a^2 rho_m delta;
  - intrinsic alignments: NLA (KiDS: mass-dependent NLA, official correlated prior; DES: NLA with redshift
    power law, a simplification of the TATT model used by DES);
  - n(z) uncertainties: KiDS correlated shifts (official prior); DES n(z) modes jointly with the shear
    calibration m (official joint prior);
  - Gaussian likelihood with the official covariance.
Differences from the official pipelines: CLASS instead of CAMB/CosmoPower. The xi+/- transform is the official
full-sky bin-averaged one (legendre_csl.py, from cosmosis-standard-library). DES: NLA model and NLA scale cuts
(one of the two fiducial DES Y6 cosmic-shear analyses). These are checked by reproducing the published
LCDM results (see verifica.py).

The theory must provide 'rho_m_class' (matter density in CLASS units, Mpc^-2): see classy_bg in ivac_theory.py.
"""
import os
import numpy as np
from scipy.special import j0, jv
from scipy.interpolate import interp1d
from cobaya.likelihood import Likelihood

C1_RHOCRIT = 0.0134       # C1 rho_crit0 of the NLA model (cosmosis value, dimensionless)
ARCMIN = np.pi / 180 / 60


def _nbody_correction(path, kmin_taper=(0.02, 0.05), z_taper=(2.0, 3.0), dex=0.15, kmax_trust=None):
    """C(k, z) = R_sim / R_HMcode(true growth) from analizza_nbody.py, smoothed with a running mean of +-dex/2 in
    log k at each output redshift. Outside the measured range: C -> 1 at large scales (log taper between
    kmin_taper), held at its last value at small scales (or, with kmax_trust, -> 1 between kmax_trust and
    2 kmax_trust: the simulations lose resolution there), linear in z between outputs, -> 1 between z_taper."""
    d = np.load(path)
    zs = np.array(sorted(float(z) for z in d['zout']))
    lk = np.linspace(np.log10(kmin_taper[0]), 2.7, 300)
    tab = []
    for z in zs:
        k, C = d['k_z%.2f' % z], d['C_z%.2f' % z]
        x = np.log10(k)
        Cs = np.array([C[abs(x - xi) <= dex / 2].mean() for xi in x])
        w = np.clip((lk - np.log10(kmin_taper[0])) / np.log10(kmin_taper[1] / kmin_taper[0]), 0, 1)
        if kmax_trust:
            w = w * np.clip(1 - (lk - np.log10(kmax_trust)) / np.log10(2.), 0, 1)
        tab.append(1 + w * (np.interp(lk, x, Cs) - 1))
    tab = np.array(tab)

    def C(K, Z):
        x = np.clip(np.log10(K), lk[0], lk[-1])
        i = np.clip(np.searchsorted(zs, Z) - 1, 0, len(zs) - 2)
        t = np.clip((Z - zs[i]) / (zs[i + 1] - zs[i]), 0, 1)
        out = np.empty(K.shape)
        for j in range(len(zs) - 1):
            m = i == j
            if m.any():
                a = np.interp(x[m], lk, tab[j]); b = np.interp(x[m], lk, tab[j + 1])
                out[m] = a + t[m] * (b - a)
        taper = np.clip((z_taper[1] - Z) / (z_taper[1] - z_taper[0]), 0, 1)
        return 1 + taper * (out - 1)
    return C


class _ShearBase(Likelihood):
    data_file: str = ''
    zmax: float = 4.0
    nchi: int = 1200
    lmax: float = 1e5

    nbody_correction: str = ''   # optional correzione_nbody.npz: P_nl *= C(k, z) measured with paired N-body runs

    def initialize(self):
        self.d = np.load(self.data_file)
        self._C = None
        path = self.nbody_correction or os.environ.get('IVAC_NBODY_CORR', '')
        if path:
            km = float(os.environ.get('IVAC_NBODY_KMAX', 0)) or None
            self._C = _nbody_correction(path, kmax_trust=km)
            self.log.info('N-body correction of the non-linear spectrum from %s (k_max trusted: %s)', path, km)
        self.zg = np.concatenate([[1e-4], np.geomspace(0.005, self.zmax, self.nchi - 1)])
        self.ell = np.geomspace(1., self.lmax, 140)
        self.icov = np.linalg.inv(self.d['cov'])
        self.setup()

    def get_requirements(self):
        zp = np.concatenate([[0.], np.linspace(0.02, self.zmax, 90)])
        return {'Pk_interpolator': {'z': zp, 'k_max': 100., 'nonlinear': (True, False),
                                    'vars_pairs': [('delta_tot', 'delta_tot')]},
                'comoving_radial_distance': {'z': self.zg},
                'rho_m_class': {'z': self.zg},
                'Hubble': {'z': np.concatenate([[0.], self.zg])}}

    # ---------- common Limber machinery ----------
    def _cosmo(self):
        p = self.provider
        chi = p.get_comoving_radial_distance(self.zg)
        rho = p.get_rho_m_class(self.zg)
        Hz = p.get_Hubble(np.concatenate([[0.], self.zg]), units='1/Mpc')
        H0, Hz = Hz[0], Hz[1:]
        Pnl = p.get_Pk_interpolator(('delta_tot', 'delta_tot'), nonlinear=True, extrap_kmax=500.)
        Plin = p.get_Pk_interpolator(('delta_tot', 'delta_tot'), nonlinear=False, extrap_kmax=500.)
        # growth factor normalised today (for the NLA amplitude), from the linear spectrum at large scales
        D = np.sqrt(Plin.P(self.zg, 0.01 * np.ones_like(self.zg), grid=False) / Plin.P(0., 0.01))
        Om0 = p.get_rho_m_class(np.array([0.]))[0] / H0 ** 2
        # P(k = (l+1/2)/chi, z) on the (l, chi) grid
        K = (self.ell[:, None] + 0.5) / chi[None, :]
        Z = np.broadcast_to(self.zg[None, :], K.shape)
        P = np.where(K < 500., Pnl.P(Z.ravel(), np.minimum(K, 499.).ravel(), grid=False).reshape(K.shape), 0.)
        if self._C is not None:
            P = P * self._C(K, Z)
        return dict(chi=chi, rho=rho, Hz=Hz, D=D, Om0=Om0, P=P)

    def _kernels(self, c, nz_list, zsrc):
        """n(chi) normalised and lensing efficiency q(chi) for each bin"""
        chi, dchidz = c['chi'], 1. / c['Hz']
        a = 1. / (1. + self.zg)
        N, Q = [], []
        for nz in nz_list:
            n = np.interp(self.zg, zsrc, nz, left=0., right=0.)
            n = np.clip(n, 0., None) / dchidz                     # per unit chi
            n /= np.trapezoid(n, chi)
            # g(chi) = int_chi^inf n(chi') (chi' - chi)/chi' dchi'
            cum0 = np.concatenate([[0.], np.cumsum(0.5 * (n[1:] + n[:-1]) * np.diff(chi))])
            cum1 = np.concatenate([[0.], np.cumsum(0.5 * (n[1:] / chi[1:] + n[:-1] / chi[:-1]) * np.diff(chi))])
            g = (cum0[-1] - cum0) - chi * (cum1[-1] - cum1)
            N.append(n)
            Q.append(1.5 * c['rho'] * a * a * chi * g)
        return np.array(N), np.array(Q)

    def _cls(self, c, N, Q, A_ia, Fz):
        """C_l^{ij} = GG + GI + II on self.ell; A_ia per bin, Fz(z) = NLA redshift factor"""
        nb = len(N)
        F = -C1_RHOCRIT * c['Om0'] / c['D'] * Fz
        w = c['P'] / c['chi'][None, :] ** 2
        cl = {}
        for i in range(nb):
            for j in range(i, nb):
                kern = (Q[i] * Q[j] + F * (A_ia[j] * Q[i] * N[j] + A_ia[i] * N[i] * Q[j])
                        + F * F * A_ia[i] * A_ia[j] * N[i] * N[j])
                cl[(i + 1, j + 1)] = np.trapezoid(w * kern[None, :], c['chi'], axis=1)
        return cl

    def logp(self, **params):
        t = self.theory(params)
        if t is None or not np.all(np.isfinite(t)):
            return -np.inf
        r = t - self.d['data']
        return -0.5 * float(r @ self.icov @ r)


class KiDSLegacy(_ShearBase):
    """KiDS-Legacy COSEBIs E_n, n=1..6, theta 2-300 arcmin. Nuisance: 6 n(z) shifts and 8 IA parameters,
    sampled as uncorrelated unit Gaussians (official convention) and mapped with the Cholesky factor."""
    params = dict({'kids_dz%d_u' % i: None for i in range(1, 7)},
                  **{'kids_ia%d_u' % i: None for i in range(1, 9)})

    def setup(self):
        d = self.d
        self.Ldz = np.linalg.cholesky(d['dz_cov'])
        self.Lia = np.linalg.cholesky(d['ia_cov'])
        sel = np.exp(d['lnl']) <= self.lmax
        self.lw, self.W = np.exp(d['lnl'][sel]), d['W'][:, sel]
        self.dlnl = np.gradient(d['lnl'][sel])
        self.idx = [(b1, b2, m) for b1, b2, m in zip(d['bin1'], d['bin2'], d['mode'])]

    def theory(self, p):
        d = self.d
        dz = self.Ldz @ np.array([p['kids_dz%d_u' % i] for i in range(1, 7)])
        ia = self.Lia @ np.array([p['kids_ia%d_u' % i] for i in range(1, 9)])
        a_ia, beta, logM = ia[0], ia[1], ia[2:]
        A_ia = a_ia * d['f_r'] * 10 ** (beta * (logM - d['log10_m_piv']))
        z = d['z']
        nzs = [interp1d(z, d['nz'][i], kind='cubic', bounds_error=False, fill_value=0.)(z - dz[i]) for i in range(6)]
        c = self._cosmo()
        N, Q = self._kernels(c, nzs, z)
        cl = self._cls(c, N, Q, A_ia, 1.)
        lnl = np.log(self.ell)
        En = {}
        for key, v in cl.items():
            C = np.interp(np.log(self.lw), lnl, v)
            # E_n = int dl l/(2 pi) C(l) W_n(l) = int dln l l^2/(2 pi) C W_n
            En[key] = (self.W * (self.lw ** 2 * C / (2 * np.pi) * self.dlnl)[None, :]).sum(axis=1)
        return np.array([En[(b1, b2)][m - 1] for b1, b2, m in self.idx])


class DESY6Shear(_ShearBase):
    """DES Y6 cosmic shear xi+/xi-, 4 bins, official 3x2pt LCDM scale cuts. Nuisance: 4 shear calibrations m
    and 7 n(z) mode amplitudes (joint official prior, uncorrelated unit Gaussians mapped by Cholesky), NLA IA."""
    params = dict({'des_m%d_u' % i: None for i in range(1, 5)},
                  **{'des_u%d_u' % i: None for i in range(7)}, des_a1=None, des_alpha1=None)
    z_piv: float = 0.3
    nsub: int = 12

    def setup(self):
        d = self.d
        self.L = np.linalg.cholesky(d['cov_prior'])
        # bin-averaged full-sky Legendre kernels, as in the official pipeline (cosmosis cl_to_xi_fullsky, ell_max 40000,
        # high-ell filter 0.75): xi_pm(bin) = sum_l K_pm(bin, l) C_l
        import os, sys
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from legendre_csl import get_legfactors_22_binav, apply_filter
        lmax = 40000
        self.li = np.arange(lmax + 1, dtype=float)
        cache = {}
        rows = []
        for pm, t1, t2 in zip(d['pm'], d['tmin'], d['tmax']):
            key = (round(t1, 6), round(t2, 6))
            if key not in cache:
                fp, fm = get_legfactors_22_binav(self.li.astype(int), np.array([t1, t2]) * ARCMIN)
                cache[key] = (apply_filter(lmax, 0.75, fp)[0], apply_filter(lmax, 0.75, fm)[0])
            rows.append(cache[key][pm])
        self.K = np.array(rows)

    def theory(self, p):
        d = self.d
        v = self.L @ np.array([p['des_m%d_u' % i] for i in range(1, 5)] + [p['des_u%d_u' % i] for i in range(7)]) \
            + d['mu_prior']
        m, u = v[:4], v[4:]
        dn = np.einsum('ijk,i->jk', d['U'], u)
        z = d['z']
        nzs = []
        for b in range(4):
            n = d['nz'][b].copy()
            n[1:] += dn[b]
            nzs.append(n / np.trapezoid(n, z))
        c = self._cosmo()
        N, Q = self._kernels(c, nzs, z)
        Fz = ((1 + self.zg) / (1 + self.z_piv)) ** p['des_alpha1']
        cl = self._cls(c, N, Q, p['des_a1'] * np.ones(4), Fz)
        lnl = np.log(self.ell)
        out = np.empty(len(d['data']))
        cache = {}
        for r, (pm, b1, b2) in enumerate(zip(d['pm'], d['bin1'], d['bin2'])):
            if (b1, b2) not in cache:
                cache[(b1, b2)] = np.interp(np.log(np.maximum(self.li, 1.)), lnl, cl[(b1, b2)])
            out[r] = self.K[r] @ cache[(b1, b2)] * (1 + m[b1 - 1]) * (1 + m[b2 - 1])
        return out

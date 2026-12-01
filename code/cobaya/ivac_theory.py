"""Cobaya theory for the source-sink model: the modified CLASS (code/class_ivac.patch) plus the closure condition.

In the model H0 is an OUTPUT. For each point of the chain we take the early parameters (omega_b, omega_cdm at early
times, A_s, n_s, tau, alpha, gamma) and, with a quick background-only CLASS run, we look for the H0 and the budget
correction for which no cosmological constant is left (Omega_Lambda = 0). Then the full computation (CMB spectra,
lensing, distances) is done by the normal cobaya 'classy' theory with that H0.

Use in the yaml:   theory: {ivac_theory.ivac_classy: {python_path: <this folder>, clock_file: <clock>, extra_args: {...}}}
"""
import math
import numpy as np
from cobaya.theories.classy import classy

# parameters needed by the background run; everything else (output, lensing, precision...) only goes to the full run
_BG_KEYS = ('omega_b', 'omega_cdm', 'A_s', 'ln10^{10}A_s', 'n_s', 'tau_reio', 'N_ur', 'N_ncdm', 'm_ncdm', 'deg_ncdm',
            'T_ncdm', 'T_cmb', 'YHe', 'ivac_alpha', 'ivac_gamma', 'ivac_omega_ref', 'ivac_clock')
_MINE = ('Omega_ivac_corr', 'Omega_cdm_today', 'Omega_ivac', 'Omega_m_today', 'omegam_today', 'S8_today')


class classy_bg(classy):
    """cobaya 'classy' plus one extra product, 'rho_m_class': the matter density rho_b + rho_cdm + non-relativistic
    neutrinos, in CLASS units (Mpc^-2, i.e. 8 pi G rho / 3 c^2), at the requested redshifts. Needed by the
    weak-lensing likelihoods because in the source-sink model matter is not conserved (rho_m != rho_m0 (1+z)^3)."""

    def must_provide(self, **requirements):
        if 'rho_m_class' in requirements:
            self._rho_z = np.atleast_1d(requirements.pop('rho_m_class')['z'])
        return super().must_provide(**requirements)

    def calculate(self, state, want_derived=True, **params_values_dict):
        ok = super().calculate(state, want_derived, **params_values_dict)
        if ok is False or getattr(self, '_rho_z', None) is None:
            return ok
        bg = self.classy.get_background()
        z = bg['z'][::-1]
        rho = bg['(.)rho_b'] + bg['(.)rho_cdm']
        if '(.)rho_ncdm[0]' in bg:
            rho = rho + bg['(.)rho_ncdm[0]'] - 3 * bg['(.)p_ncdm[0]']
        state['rho_m_class'] = np.interp(self._rho_z, z, rho[::-1])
        return ok

    def get_rho_m_class(self, z):
        return np.interp(np.atleast_1d(z), self._rho_z, self.current_state['rho_m_class'])


class ivac_classy(classy_bg):
    clock_file: str = 'clock_fine.dat'   # columns: ln a, F (collapsed fraction), dF/dln a
    closure_tol: float = 1e-7

    def initialize(self):
        super().initialize()
        self._bgc = self.classy_module.Class()
        self._h, self._corr = 0.677, 0.689
        self._mine = {}
        self.n_closure_runs = 0

    def get_can_support_params(self):
        return ['ivac_alpha', 'ivac_gamma', 'omega_b', 'omega_cdm']

    def get_can_provide_params(self):
        return super().get_can_provide_params() + list(_MINE)

    # ---------- closure ----------
    def _bg_run(self, a, h, corr):
        self.n_closure_runs += 1
        c = self._bgc
        c.struct_cleanup()
        c.set(dict(a, h=h, Omega_ivac_corr=corr))
        c.compute(level=['background'])
        bg = c.get_background()
        need = (bg['(.)rho_cdm'][-1] + bg['(.)rho_ivac'][-1]) / bg['(.)rho_crit'][-1] - a['omega_cdm'] / h / h
        return c.Omega_Lambda(), need, bg

    def _closure(self, a):
        # Deterministic: always the same starting point and tight tolerances, so that the result does not depend
        # on the previously computed point (needed by the minimizer, which re-evaluates its best point).
        corr = 0.69

        def F(h):
            nonlocal corr
            for _ in range(40):
                lam, need, bg = self._bg_run(a, h, corr)
                if abs(lam) < 1e-10:
                    break
                corr += lam
            return need - corr, bg

        h0, h1 = 0.68, 0.675
        f0, _ = F(h0)
        for _it in range(50):
            f1, bg = F(h1)
            if abs(f1) < self.closure_tol:
                break
            if f1 == f0:
                raise self.classy_module.CosmoComputationError('ivac closure: flat step')
            h0, h1, f0 = h1, h1 - f1 * (h1 - h0) / (f1 - f0), f1
            if not 0.3 < h1 < 1.2:
                raise self.classy_module.CosmoComputationError('ivac closure: H0 out of range')
        else:
            raise self.classy_module.CosmoComputationError('ivac closure did not converge')
        self._h, self._corr = h1, corr
        rc = bg['(.)rho_crit'][-1]
        om_nu = a.get('m_ncdm', 0.06) / 93.14
        Om = (bg['(.)rho_b'][-1] + bg['(.)rho_cdm'][-1]) / rc + om_nu / h1 / h1
        self._mine = dict(Omega_ivac_corr=corr, Omega_cdm_today=bg['(.)rho_cdm'][-1] / rc,
                          Omega_ivac=bg['(.)rho_ivac'][-1] / rc, Omega_m_today=Om, omegam_today=Om * h1 * h1)
        return h1, corr

    # ---------- cobaya hooks ----------
    def set(self, params_values_dict):
        if not self.extra_args['output']:
            for k in ['non_linear', 'hmcode_version']:
                self.extra_args.pop(k, None)
        args = {self.translate_param(p): v for p, v in params_values_dict.items()}
        args.update(self.extra_args)
        args.setdefault('ivac_clock', self.clock_file)
        if 'ivac_omega_ref' not in args:   # reference matter density: baryons + CDM + neutrinos (early values)
            args['ivac_omega_ref'] = args['omega_b'] + args['omega_cdm'] + float(args.get('m_ncdm', 0.06)) / 93.14
        for k in ('h', 'H0', '100*theta_s', 'theta_s_100'):
            args.pop(k, None)
        a_bg = {k: v for k, v in args.items() if k in _BG_KEYS}
        h, corr = self._closure(a_bg)
        args['h'] = h
        # leave a tiny positive Lambda (1e-8): CLASS's HMcode returns NaN when Omega_Lambda is negative, even by 1e-11,
        # which made about half of the proposed points fail at random (the closure residual has a random sign)
        args['Omega_ivac_corr'] = corr - 1e-8
        self.param_dict_debug('Setting parameters: %r', args)
        self.classy.set(**args)

    def calculate(self, state, want_derived=True, **params_values_dict):
        try:
            return super().calculate(state, want_derived, **params_values_dict)
        except self.classy_module.CosmoComputationError as e:   # closure failures are 'valid' failures
            if self.stop_at_error:
                raise
            self.log.debug('Computation failed: %s', e)
            return False

    def _get_derived_all(self, derived_requested=True):
        saved, saved_x = self.output_params, self.derived_extra
        self.output_params = [p for p in saved if p not in _MINE]
        self.derived_extra = [p for p in saved_x if p not in _MINE]
        try:
            d, dx = super()._get_derived_all(derived_requested)
        finally:
            self.output_params, self.derived_extra = saved, saved_x
        self._mine['S8_today'] = self.classy.sigma8() * math.sqrt(self._mine['Omega_m_today'] / 0.3)
        for p in saved:
            if p in _MINE:
                d[p] = self._mine.get(p)
        for p in saved_x:
            if p in _MINE:
                dx[p] = self._mine.get(p)
        return d, dx

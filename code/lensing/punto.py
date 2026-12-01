"""LCDM-equivalent S8 at another posterior point (lower gamma), to check that the ratio S8_eq/S8_model is stable."""
import sys, json, math
from shear import *
def closure(a):
    c = Class(); corr = 0.69
    def F(h):
        nonlocal corr
        for _ in range(40):
            c.struct_cleanup(); c.set(dict(a, h=h, Omega_ivac_corr=corr)); c.compute(level=['background'])
            lam = c.Omega_Lambda(); bg = c.get_background()
            need = (bg['(.)rho_cdm'][-1] + bg['(.)rho_ivac'][-1]) / bg['(.)rho_crit'][-1] - a['omega_cdm'] / h / h
            if abs(lam) < 1e-10: break
            corr += lam
        return need - corr
    h0, h1 = 0.68, 0.675; f0 = F(h0)
    for _ in range(50):
        f1 = F(h1)
        if abs(f1) < 1e-7: break
        h0, h1, f0 = h1, h1 - f1 * (h1 - h0) / (f1 - f0), f1
    return h1, corr
g = float(sys.argv[1])
a = dict(omega_b=0.02220862286, omega_cdm=0.1191387745, n_s=0.9628659717, A_s=2.124893430e-09, tau_reio=0.0617374501,
         ivac_alpha=0.1148718628, ivac_gamma=g, ivac_omega_ref=0.02220862286 + 0.1191387745 + 0.06 / 93.14, ivac_clock=CLOCK,
         N_ur=2.0328, N_ncdm=1, m_ncdm=0.06)
h, corr = closure(a)
IV = {k: v for k, v in a.items() if k not in ('N_ur', 'N_ncdm', 'm_ncdm')}; IV.update(h=h, Omega_ivac_corr=corr - 1e-8)
c = run(IV); tgt = spectra(c, SURVEYS); S8, Om = s8_of(c); c.struct_cleanup()
base = dict(omega_b=0.02238859301, omega_cdm=0.1178245252, h=0.6817131743, n_s=0.9692184422, logA=3.058817927, tau_reio=0.06290260267)
eq = equivalent_s8(tgt, base)
print('gamma %.3f H0 %.2f model S8 %.4f Om %.4f' % (g, 100 * h, S8, Om))
for k, v in eq.items(): print('  %-12s equivalent S8 %.4f  ratio %.4f' % (k, v['S8'], v['S8'] / S8))

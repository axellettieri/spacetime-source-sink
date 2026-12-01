import math, json
from shear import *
IV = dict(omega_b=0.02220862286, omega_cdm=0.1191387745, n_s=0.9628659717, A_s=2.124893430e-09, tau_reio=0.0617374501,
          ivac_alpha=0.1148718628, ivac_gamma=1.582242871, ivac_omega_ref=0.02220862286 + 0.1191387745 + 0.06 / 93.14,
          ivac_clock=CLOCK, h=0.6748504303, Omega_ivac_corr=0.6881411058 - 1e-8)   # tiny positive Lambda: HMcode returns NaN if Omega_Lambda < 0 (even -1e-11)
c = run(IV); tgt = spectra(c, SURVEYS); S8, Om = s8_of(c); c.struct_cleanup()
print('model: S8 %.4f Om %.4f' % (S8, Om))
base = dict(omega_b=0.02238859301, omega_cdm=0.1178245252, h=0.6817131743, n_s=0.9692184422, logA=3.058817927, tau_reio=0.06290260267)
c = lcdm(base['logA'], base['omega_cdm'], base); print('LCDM best fit: S8 %.4f Om %.4f' % s8_of(c)); ref = spectra(c, SURVEYS); c.struct_cleanup()
eq = equivalent_s8(tgt, base)
for k, v in eq.items(): print('%-12s LCDM-equivalent S8 = %.4f  (Om %.3f, fit chi2 %.2f)' % (k, v['S8'], v['Om'], v['chi2']))
json.dump(dict(model_S8=S8, model_Om=Om, eq=eq), open('bestfit.json', 'w'), indent=1)

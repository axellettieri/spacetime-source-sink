"""Event clock from the observed cosmic star-formation history, as a table for the modified CLASS
(same format as clock_fine.dat: ln a, F, dF/dln a, with increasing ln a).

Definition, fixed on 19 December 2026 before the final analysis with this clock was run:
  psi(z)   = (1+z)^2.7 / (1 + ((1+z)/2.9)^5.6)     Madau & Dickinson (2014), eq. 15 (shape only)
  dF/dln a = psi(z) / E(z) / N                      star formation per e-fold of expansion
  E(z)     = sqrt(0.3 (1+z)^3 + 0.7)                the flat LCDM cosmology assumed by Madau & Dickinson
  F(ln a)  = integral of dF/dln a from z = 30       F = 0 before z = 30, as in the quick comparison (fit3.py)
  N        such that F = 1 today
There is no free parameter: the normalisation N is absorbed by alpha and gamma, the two parameters of the model.
The grid is the one of clock_fine.dat (4000 points in ln a, from z = 30 to a = e^0.05).

Usage: python orologio_stellare.py [output file, default clock_stellare.dat]"""
import sys, math, hashlib
import numpy as np

ZMAX, NROWS, LNA_END = 30.0, 4000, 0.05
OM_FID = 0.3                                     # Madau & Dickinson (2014): (Omega_M, Omega_Lambda, h) = (0.3, 0.7, 0.7)


def psi(z):
    o = 1.0 + z
    return o**2.7 / (1.0 + (o / 2.9)**5.6)


def e_fid(z):
    return np.sqrt(OM_FID * (1.0 + z)**3 + 1.0 - OM_FID)


def table():
    lna = np.linspace(-math.log(1.0 + ZMAX), LNA_END, NROWS)
    z = np.expm1(-lna)
    g = psi(z) / e_fid(z)                         # star formation per e-fold, not normalised
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(lna))])
    norm = float(np.interp(0.0, lna, cum))
    F, dF = cum / norm, g / norm
    dF[0] = 0.0                                   # CLASS holds the first row at earlier times: nothing before z = 30
    return lna, F, dF, norm


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'clock_stellare.dat'
    lna, F, dF, norm = table()
    np.savetxt(out, np.c_[lna, F, dF], fmt='%.10e')
    z = np.expm1(-lna)
    zf = np.linspace(0.0, 10.0, 100001)
    print('written %s: %d rows, z = %.1f to a = %.4f' % (out, len(lna), z[0], math.exp(lna[-1])))
    print('normalisation N = %.6f' % norm)
    print('peak of psi (per unit time) at z = %.2f; peak of dF/dln a (per e-fold) at z = %.2f'
          % (zf[np.argmax(psi(zf))], z[1:][np.argmax(dF[1:])]))
    for zz in (8.0, 3.0, 2.0, 1.0, 0.5, 0.0):
        print('  z = %4.1f   F = %.4f   dF/dln a = %.4f'
              % (zz, np.interp(-math.log1p(zz), lna, F), np.interp(-math.log1p(zz), lna, dF)))
    print('sha256 %s' % hashlib.sha256(open(out, 'rb').read()).hexdigest())

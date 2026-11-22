"""Quick re-optimization with the modified CLASS: source-sink model (emergent clock) vs LCDM, data = Planck lite + DESI + Pantheon+.
Usage: python ottimizza_class.py ivac|lcdm [max evaluations]"""
import sys, os, math, json, time, subprocess, tempfile
_a=sys.argv[:]; sys.argv=sys.argv[:1]
import numpy as np
import cmb_orologio as co, ivac_class as ic
sys.argv=_a
from scipy.optimize import minimize
from scipy.interpolate import interp1d
Fs = co.carica_orologio('fine_L250_s1.json', 10)

def bao_sn(root, wm, wb):
    b = ic.background(root); z = b['z'][::-1]; H = (b['H']*2997.92458)[::-1]; rs = b['comov.snd.hrz.'][::-1]
    zd = 1059.9
    import re
    e_u = np.interp(np.expm1(co.U), z, H)
    rd = float(np.interp(zd, z, rs))
    cb, csn, _, hh = co.observables(e_u, wm, wb, rd=rd)
    return cb, csn, rd

def chi2(kind, v, out=False):
    try:
        if kind == 'ivac':
            wm, wb, la, lg, logA, ns, tau = v
            r = ic.solve(wm, wb, math.exp(la), math.exp(lg), logA, ns, tau, 'clock_fine.dat', h0=0.677,
                         out='tCl,pCl,lCl', extra=dict(lensing='yes', l_max_scalars=2600))
            root, h = r['root'], r['h']
        else:
            wm, wb, h, logA, ns, tau = v
            tmp = tempfile.mkdtemp(prefix='lcdm_'); ini = os.path.join(tmp, 'l.ini')
            open(ini, 'w').write('h=%.7f\nomega_b=%.7f\nomega_cdm=%.7f\nN_ur=2.0328\nN_ncdm=1\nm_ncdm=0.06\nA_s=%.7e\nn_s=%.6f\ntau_reio=%.6f\n'
                                 'output=tCl,pCl,lCl\nlensing=yes\nl_max_scalars=2600\nwrite_background=yes\nroot=%s/o_\n'
                                 % (h, wb, wm-wb-ic.WNU, math.exp(logA)*1e-10, ns, tau, tmp))
            rr = subprocess.run([ic.CLASS, ini], capture_output=True, cwd=tmp)
            if rr.returncode: return 1e9
            root = tmp + '/o_'
        l, TT, EE, TE, PP = ic.cls(root)
        cpl = -2*co.PL.loglike(TT[l >= 2], TE[l >= 2], EE[l >= 2], 2)
        cb, csn, rd = bao_sn(root, wm, wb)
        ct = ((tau-0.0544)/0.0073)**2
        tot = cpl+cb+csn+ct
        if out: return dict(planck=cpl, bao=cb, sn=csn, tau=ct, tot=tot, h=h, rd=rd, p=list(map(float, v)))
        return tot
    except Exception as ex:
        return 1e9

if __name__ == '__main__':
    kind = sys.argv[1]; nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    if kind == 'ivac':
        C = np.load('catena_orologio_fine_L250_s1_10.npy'); Ca = C[C.shape[0]//3:].reshape(-1, C.shape[2]); x0 = Ca[np.argmax(Ca[:, 7]), :7]
        step = np.array([0.001, 0.0002, 0.05, 0.1, 0.01, 0.004, 0.006])
    else:
        J = json.load(open('cmb2_LCDM_U.json')); wm, wb, wx, logA, ns, tau = J['p']; x0 = np.array([wm, wb, math.sqrt(wm+co.OR+wx), logA, ns, tau])
        step = np.array([0.001, 0.0002, 0.004, 0.01, 0.004, 0.006])
    sim = np.vstack([x0]+[x0+np.eye(len(x0))[i]*step[i] for i in range(len(x0))])
    t0 = time.time(); f0 = chi2(kind, x0); print('start chi2 %.3f (%.0f s)' % (f0, time.time()-t0), flush=True)
    r = minimize(lambda v: chi2(kind, v), x0, method='Nelder-Mead', options=dict(initial_simplex=sim, maxfev=nmax, xatol=1e-6, fatol=0.01))
    d = chi2(kind, r.x, out=True); d['nfev'] = r.nfev
    print('FINAL', json.dumps(d), flush=True); json.dump(d, open('ottimo_class_%s.json' % kind, 'w'), indent=1)

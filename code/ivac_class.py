"""Run the modified CLASS (interacting vacuum, 'ivac') for the source-sink model and compare with the old pipeline.
Self-consistency: in the model H0 is an output. Given the early parameters, CLASS is run (background only) a few times
adjusting H0 and the budget correction until the leftover cosmological constant is zero."""
import os, re, math, subprocess, tempfile, json
import numpy as np
CLASS = os.environ.get('CLASS_EXE', '/home/claude/class_public/class')
WNU = 0.000645
TCMB = 2.7255

def write_clock(Fs, path, zmax=30.0):
    lna = np.linspace(-math.log(1+zmax), 0.05, 4000); u = -lna
    F = np.array([float(Fs(x)) for x in u]); dF = -np.array([float(Fs.derivative()(x)) for x in u])
    F = np.maximum(F, 0.0); np.savetxt(path, np.c_[lna, F, dF], fmt='%.10e')

def _run(params, out, tmp):
    ini = os.path.join(tmp, 'run.ini'); root = os.path.join(tmp, 'o_')
    with open(ini, 'w') as f:
        for k, v in params.items(): f.write('%s = %s\n' % (k, v))
        f.write('root = %s\noutput = %s\nbackground_verbose = 1\ninput_verbose = 1\nthermodynamics_verbose = 1\n' % (root, out))
        f.write('write_background = yes\noverwrite_root = yes\n')
    r = subprocess.run([CLASS, ini], capture_output=True, text=True, cwd=tmp)
    if r.returncode != 0: raise RuntimeError(r.stdout[-800:] + r.stderr[-800:])
    return r.stdout, root

def solve(wm, wb, al, ga, logA, ns, tau, clock_file, h0=0.68, out='', extra=None, tol=1e-6):
    """returns dict with h, CLASS output root, rs_d, and the temporary folder"""
    tmp = tempfile.mkdtemp(prefix='ivac_')
    h, corr = h0, 0.0
    base = dict(omega_b=wb, omega_cdm=wm-wb-WNU, N_ur=2.0328, N_ncdm=1, m_ncdm=0.06, A_s=math.exp(logA)*1e-10, n_s=ns,
                tau_reio=tau, ivac_clock=os.path.abspath(clock_file), ivac_alpha=al, ivac_gamma=ga, ivac_omega_ref=wm)
    for it in range(8):
        p = dict(base, h=h, Omega_ivac_corr=corr)
        txt, root = _run(p, '', tmp)
        lam = float(re.search(r'adjusting Omega_Lambda = ([-0-9.eE+]+)', txt).group(1))
        need = float(re.search(r'budget correction needed = ([-0-9.eE+]+)', txt).group(1))
        if abs(lam) < tol and abs(need-corr) < tol:
            break
        # rho without Lambda is (1-lam) H0^2 and does not depend on H0 (all inputs are physical): rescale H0
        corr_phys = need*h*h; h = h*math.sqrt(max(1e-6, 1-lam)); corr = corr_phys/h/h
    p = dict(base, h=h, Omega_ivac_corr=corr, **(extra or {})); txt, root = _run(p, out, tmp)
    m = re.search(r'rs_d\s*=\s*([0-9.]+)|rs\s*=\s*([0-9.]+)\s*Mpc', txt)
    rsd = float(re.findall(r'baryon drag stops at z = [0-9.]+\s*\n?.*?rs\s*=\s*([0-9.]+)', txt, re.S)[0]) if 'baryon drag' in txt else None
    lam = float(re.search(r'adjusting Omega_Lambda = ([-0-9.eE+]+)', txt).group(1))
    return dict(h=h, corr=corr, root=root, rsd=rsd, tmp=tmp, txt=txt, lam=lam)

def background(root):
    f = [x for x in os.listdir(os.path.dirname(root)) if x.startswith(os.path.basename(root)) and x.endswith('background.dat')][0]
    path = os.path.join(os.path.dirname(root), f); hdr = [l for l in open(path) if l.startswith('#')][-1]
    cols = re.findall(r'\d+:(\S+)', hdr); d = np.loadtxt(path); return {c: d[:, i] for i, c in enumerate(cols)}

def cls(root):
    f = [x for x in os.listdir(os.path.dirname(root)) if x.startswith(os.path.basename(root)) and x.endswith('cl_lensed.dat')][0]
    d = np.loadtxt(os.path.join(os.path.dirname(root), f)); k = (TCMB*1e6)**2
    return d[:, 0].astype(int), d[:, 1]*k, d[:, 2]*k, d[:, 3]*k, d[:, 5]

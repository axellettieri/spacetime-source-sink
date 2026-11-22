"""Renders the video 'Space created by events' (scientific style) from the recorded graph layouts."""
import pickle, json, math, subprocess, os, sys, numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw, ImageFont
W = H = 1080; FPS = 30; VMAX = 11000
FONT = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'; FONTL = '/usr/share/fonts/opentype/inter/Inter-Light.otf'
FONTM = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'; FONTB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
def F(path, size): return ImageFont.truetype(path, size)
EDGE = np.array([0.35, 0.55, 1.0]); NODE = np.array([0.75, 0.85, 1.0]); MASS = np.array([1.0, 0.72, 0.35]); HOT = np.array([1.0, 0.95, 0.85])
SAMP = np.array([0.2, 0.4, 0.6, 0.8], dtype=np.float32)

def rot(th, tilt=0.38):
    c, s = math.cos(th), math.sin(th); Ry = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    ct, st = math.cos(tilt), math.sin(tilt); Rx = np.array([[1, 0, 0], [0, ct, -st], [0, st, ct]])
    return (Rx @ Ry).astype(np.float32)

def splat(buf, x, y, w, col):
    h, wd = buf.shape[:2]; xi = np.round(x).astype(np.int64); yi = np.round(y).astype(np.int64)
    ok = (xi >= 0) & (xi < wd) & (yi >= 0) & (yi < h); idx = yi[ok] * wd + xi[ok]; ww = w[ok]
    for k in range(3):
        np.add.at(buf[..., k].reshape(-1), idx, ww * col[k])

def draw_graph(fr, w, h, cx, cy, rmax, th, glow=1.0, scale=None, center=None):
    """returns float image (h,w,3) of one graph frame; scale = pixels per unit of the layout"""
    buf = np.zeros((h, w, 3), np.float32); hot = np.zeros((h, w, 3), np.float32)
    c0 = fr['X'].mean(0) if center is None else center
    X = (fr['X'] - c0) @ rot(th).T; V = fr['V']
    ext = max(np.percentile(np.abs(X), 98), 1e-3)
    r = scale if scale is not None else rmax / ext
    X = X.copy(); X[:, 2] = np.clip(X[:, 2] / ext, -1, 1)
    E = fr['E']
    if len(E):
        a = X[E[:, 0]]; b = X[E[:, 1]]
        P = (a[None] * (1 - SAMP)[:, None, None] + b[None] * SAMP[:, None, None]).reshape(-1, 3)
        z = P[:, 2]; br = 0.25 + 0.75 * (z + 1) / 2
        if 'Ew' in fr: br = br * np.tile(fr['Ew'], len(SAMP))
        dens = 0.16 * min(1.0, (2500 / max(V, 1)) ** 0.5) * 2.4
        splat(buf, cx + r * P[:, 0], cy - r * P[:, 1], br * dens, EDGE)
    z = X[:, 2]; br = 0.25 + 0.75 * (z + 1) / 2
    if 'Xw' in fr: br = br * fr['Xw']
    splat(buf, cx + r * X[:, 0], cy - r * X[:, 1], br * 0.35, NODE)
    if len(fr['O']):
        Op = X[fr['O'][:, 0]]; m = fr['O'][:, 1].astype(np.float32); zb = 0.45 + 0.55 * (Op[:, 2] + 1) / 2
        splat(hot, cx + r * Op[:, 0], cy - r * Op[:, 1], zb * (0.6 + 0.35 * np.sqrt(m)), MASS)
    img = gaussian_filter(buf, (0.6, 0.6, 0)) * 2.2
    img += gaussian_filter(buf, (5, 5, 0)) * 6 * glow
    img += gaussian_filter(hot, (1.6, 1.6, 0)) * 9 + gaussian_filter(hot, (7, 7, 0)) * 60 * glow
    core = math.exp(-V / 140.0)          # the hot dense state: big bang and crunch
    if core > 0.01:
        yy, xx = np.mgrid[0:h, 0:w]; d2 = ((xx - cx) ** 2 + (yy - cy) ** 2) / (rmax * 0.25) ** 2
        img += (core * 3.0 * np.exp(-d2))[..., None] * HOT
    return img

def tone(img): return 1 - np.exp(-img)

def to8(img): return (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)

def text(im, xy, s, size, font=FONT, fill=(235, 238, 245), alpha=1.0, anchor='la', spacing=8):
    d = ImageDraw.Draw(im, 'RGBA'); f = F(font, size)
    d.multiline_text(xy, s, font=f, fill=fill + (int(255 * alpha),), anchor=anchor, spacing=spacing, align='center' if anchor[0] == 'm' else 'left')

def fade(i, n, a=12, b=12):
    return min(1, (i + 1) / a, (n - i) / b) if n else 1

class Enc:
    def __init__(self, path):
        self.tmp = path + '.part.mp4'; self.path = path
        self.p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H),
                                   '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', self.tmp], stdin=subprocess.PIPE)
    def put(self, im): self.p.stdin.write(np.asarray(im, np.uint8).tobytes())
    def close(self):
        self.p.stdin.close()
        if self.p.wait() == 0: os.replace(self.tmp, self.path)
        else: raise RuntimeError('ffmpeg failed ' + self.path)

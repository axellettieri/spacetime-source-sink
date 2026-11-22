import sys, pickle, json, math, numpy as np
from render import *
T = json.load(open('tempi.json'))
ROT = 0.10           # rad/s camera rotation
GOLD = (255, 190, 110)

def load(n): return pickle.load(open('frames_%s.pkl' % n, 'rb'))

def ext_of(fr):
    X = fr['X'] - fr['X'].mean(0); return np.percentile(np.linalg.norm(X, axis=1), 98)

def counters(im, x, y, t, V, anchor='ra', size=24):
    text(im, (x, y), 'internal steps %s\nspace: %s nodes' % (format(t, ',').replace(',', ' '), format(V, ',').replace(',', ' ')),
         size, FONTM, fill=(170, 180, 200), anchor=anchor)

def caption(im, s, a, y=900, size=40):
    if a > 0: text(im, (W // 2, y), s, size, FONT, alpha=a, anchor='ma', spacing=12)

def window(i, a, b, f=15):
    if i < a or i >= b: return 0.0
    return min(1, (i - a + 1) / f, (b - i) / f)

class Smooth:
    def __init__(s, k=0.15): s.v = None; s.k = k
    def __call__(s, x):
        s.v = x if s.v is None else s.v + s.k * (x - s.v); return s.v

def scene_title(path):
    e = Enc(path); n = 105
    for i in range(n):
        im = Image.new('RGB', (W, H), (0, 0, 0))
        text(im, (W // 2, 440), 'What if space were created by events…', 46, FONTL, alpha=window(i, 0, n, 20), anchor='ma')
        text(im, (W // 2, 520), '…and absorbed by masses?', 46, FONTL, alpha=window(i, 30, n, 20), anchor='ma')
        e.put(im)
    e.close()

def scene_bang(path, A, scaleA):
    e = Enc(path); ts = T['t2']; n = len(ts); cen = Smooth(0.2); last = None
    for i, t in enumerate(ts):
        fr = A[t]; c = cen(fr['X'].mean(0))
        img = tone(draw_graph(fr, W, H, W / 2, H / 2 - 20, 430, ROT * i / FPS, scale=scaleA, center=c))
        im = Image.fromarray(to8(img * min(1, (i + 1) / 10)))
        text(im, (50, 46), 'Space created by events · graph model', 24, FONT, fill=(170, 180, 200))
        counters(im, W - 50, 46, t, fr['V'])
        caption(im, '4 points of space, 300 hot particles', window(i, 8, 165))
        caption(im, 'Each event (two particles meeting)\nturns heat into new space', window(i, 170, 345))
        caption(im, 'Masses (gold) absorb space back.\nNo dark energy anywhere.', window(i, 350, n + 15), y=860)
        a = window(i, 380, n + 15)
        if a: text(im, (W // 2, 990), 'In its continuum version the model fits Planck, DESI and\nsupernovae at least as well as ΛCDM (paper and data: link at the end).',
                   24, FONT, fill=(170, 180, 200), alpha=a, anchor='ma', spacing=8)
        e.put(im); last = (img, t, fr['V'])
    e.close(); return last

def scene_whatif(path, last):
    img, t, V = last; e = Enc(path); n = 100
    for i in range(n):
        im = Image.fromarray(to8(img * (1 - 0.7 * min(1, i / 20))))
        text(im, (W // 2, 470), 'and now…', 44, FONTL, alpha=window(i, 10, n + 20, 15), anchor='ma')
        text(im, (W // 2, 540), 'what if…', 64, FONTB, alpha=window(i, 40, n + 20, 15), anchor='ma')
        e.put(im)
    e.close()

def scene_split(path, A, B, scale, i0):
    scale = scale * 0.95
    e = Enc(path); ts = T['t4']; n = len(ts); cA = Smooth(0.15); cB = Smooth(0.15); TB = 126880
    ib = next(i for i, t in enumerate(ts) if t >= TB + 160)
    for i, t in enumerate(ts):
        th = ROT * (i0 + i) / FPS
        L = draw_graph(A[t], W // 2, H, W / 4, H / 2 + 10, 240, th, scale=scale, center=cA(A[t]['X'].mean(0)))
        R = draw_graph(B[t], W // 2, H, W / 4, H / 2 + 10, 240, th, scale=scale, center=cB(B[t]['X'].mean(0)))
        img = np.concatenate([L, R], 1); im = Image.fromarray(to8(tone(img) * min(1, (i + 1) / 12)))
        d = ImageDraw.Draw(im); d.line([(W // 2, 220), (W // 2, H - 170)], fill=(60, 66, 80), width=1)
        a = min(1, (i + 1) / 15)
        text(im, (W // 2, 40), 'H Y P O T H E S I S', 22, FONTB, fill=GOLD, alpha=a, anchor='ma')
        text(im, (W // 4, 90), 'A · matter breaks up only at the end', 25, FONTB, alpha=a, anchor='ma')
        text(im, (W // 4, 124), '→ big crunch, then a bounce', 23, FONT, fill=(170, 180, 200), alpha=a, anchor='ma')
        text(im, (3 * W // 4, 90), 'B · matter breaks up earlier', 25, FONTB, alpha=a, anchor='ma')
        text(im, (3 * W // 4, 124), '→ the universe “breathes”', 23, FONT, fill=(170, 180, 200), alpha=a, anchor='ma')
        counters(im, W // 4, 160, t, A[t]['V'], anchor='ma', size=19)
        counters(im, 3 * W // 4, 160, t, B[t]['V'], anchor='ma', size=19)
        caption(im, 'A: masses swallow space… down to a few points', window(i, 230, ib - 10), y=980, size=30)
        caption(im, 'Bounce: a new big bang.\n≈ 0.03% of the previous cycle survives.', window(i, ib, n + 15), y=960, size=30)
        e.put(im)
    e.close()

def scene_question(path, A, scale):
    t = T['t4'][-1]; img = tone(draw_graph(A[t], W, H, W / 2, H / 2, 430, 0.0, scale=scale * 1.8))
    e = Enc(path); n = 130
    for i in range(n):
        im = Image.fromarray(to8(img * 0.25 * min(1, (i + 1) / 15)))
        text(im, (W // 2, 440), 'Could traces of the previous cycle\nsurvive in today’s universe?', 46, FONT, alpha=window(i, 5, n, 15), anchor='ma', spacing=14)
        text(im, (W // 2, 600), 'Open question.', 38, FONTL, fill=GOLD, alpha=window(i, 45, n, 15), anchor='ma')
        e.put(im)
    e.close()

def scene_end(path):
    e = Enc(path); n = 165
    for i in range(n):
        im = Image.new('RGB', (W, H)); a = window(i, 0, n + 30, 20)
        text(im, (W // 2, 330), 'Space created by events\ninstead of dark energy', 52, FONTB, alpha=a, anchor='ma', spacing=14)
        text(im, (W // 2, 480), 'a source–sink model compared with data', 32, FONTL, fill=(190, 198, 215), alpha=a, anchor='ma')
        text(im, (W // 2, 560), 'Axel Lettieri', 34, FONT, alpha=a, anchor='ma')
        text(im, (W // 2, 660), 'paper · code · data\ndoi.org/10.5281/zenodo.24250555\ngithub.com/axellettieri/spacetime-source-sink', 28, FONT,
             fill=GOLD, alpha=a, anchor='ma', spacing=12)
        text(im, (W // 2, 960), 'Visualization of a toy graph model (experiment 5): illustrative,\nnot a simulation of the real universe.', 22, FONT,
             fill=(140, 148, 165), alpha=a, anchor='ma', spacing=8)
        e.put(im)
    e.close()

if __name__ == '__main__':
    which = sys.argv[1:]
    A = load('A') if set(which) & {'2', '3', '4', '5'} else None
    B = load('B') if '4' in which else None
    if A is not None:
        emax = max(ext_of(A[t]) for t in T['t2'])
        scaleA = 430 / emax
    if '1' in which: scene_title('s1.mp4')
    if '2' in which or '3' in which:
        last = scene_bang('s2.mp4', A, scaleA)
        scene_whatif('s3.mp4', last)
    if '4' in which: scene_split('s4.mp4', A, B, 240 / emax, len(T['t2']))
    if '5' in which: scene_question('s5.mp4', A, 240 / emax)
    if '6' in which: scene_end('s6.mp4')

def scene_bang2(path, A2):
    """big bang in slow motion: every step of the first 300 interpolated, then faster up to step 6000"""
    from interp import at
    keys = np.array(sorted(A2)); emax = max(ext_of(A2[k]) for k in keys)
    n = 600; e = Enc(path); cen = Smooth(0.25); sc = Smooth(0.12); last = None
    for i in range(n):
        t = float(np.expm1(np.interp(i, [0, 150, 240, 300, 599], np.log1p([0, 8, 40, 300, 6000]))))
        fr, _ = at(A2, keys, t)
        Xc = fr['X'][fr.get('Xw', np.ones(len(fr['X']))) > 0.5] if len(fr['X']) > 3 else fr['X']
        c = cen(Xc.mean(0)); ext = np.percentile(np.linalg.norm(Xc - c, axis=1), 98) if len(Xc) > 3 else 0.5
        scale = 430 / sc(max(ext, 0.22 * emax))
        img = tone(draw_graph(fr, W, H, W / 2, H / 2 - 20, 430, ROT * i / FPS, scale=scale, center=c))
        im = Image.fromarray(to8(img * min(1, (i + 1) / 10)))
        text(im, (50, 46), 'Space created by events · graph model', 24, FONT, fill=(170, 180, 200))
        counters(im, W - 50, 46, int(t), fr['V'])
        caption(im, '4 points of space, 300 hot particles', window(i, 8, 110))
        caption(im, 'Each event (two particles meeting)\nturns heat into new space', window(i, 120, 330))
        caption(im, 'Masses (gold) absorb space back.\nNo dark energy anywhere.', window(i, 400, n + 15), y=860)
        a = window(i, 430, n + 15)
        if a: text(im, (W // 2, 990), 'In its continuum version the model fits Planck, DESI and\nsupernovae at least as well as ΛCDM (paper and data: link at the end).',
                   24, FONT, fill=(170, 180, 200), alpha=a, anchor='ma', spacing=8)
        e.put(im); last = (img, int(t), fr['V'])
    e.close(); return last

if __name__ == '__main__' and 'bang2' in sys.argv:
    last = scene_bang2('s2.mp4', load('A2')); scene_whatif('s3.mp4', last)

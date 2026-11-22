"""Original background music synthesized from scratch (no samples, no copyrighted material), timed to the scenes."""
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
import wave
SR = 44100; DUR = 56.67; N = int(SR * DUR); t = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N)
T_BANG, T_WHAT, T_SPLIT, T_CRUNCH, T_BOUNCE, T_Q, T_END = 3.5, 23.5, 26.833, 38.27, 41.27, 46.833, 51.167
def hz(n): return 440 * 2 ** ((n - 69) / 12)      # MIDI note -> Hz
def env(a, b, att, rel, shape=1.0):
    e = np.clip((t - a) / att, 0, 1) * np.clip((b - t) / rel, 0, 1); return e ** shape
def add(sig, pan=0.0, sl=slice(None)):
    global L, R
    L[sl] += sig * np.sqrt(0.5 * (1 - pan)); R[sl] += sig * np.sqrt(0.5 * (1 + pan))
rng = np.random.default_rng(7)
def pad_note(n, a, b, amp, att=1.5, rel=1.5, bright=5, pan=0.0):
    i0, i1 = max(0, int((a - 0.01) * SR)), min(N, int((b + 0.01) * SR)); tt = t[i0:i1]; s = np.zeros(i1 - i0)
    for det in (-0.07, 0.0, 0.06):                      # three detuned voices
        f = hz(n + det); ph = rng.uniform(0, 2 * np.pi)
        for k in range(1, bright + 1):
            if f * k > 9000: break
            s += np.sin(2 * np.pi * f * k * tt + ph * k) / k ** 1.3
    e = (np.clip((tt - a) / att, 0, 1) * np.clip((b - tt) / rel, 0, 1)) ** 1.5
    add(s * e * amp / 3, pan, slice(i0, i1))
def chord(notes, a, b, amp, **k):
    for j, n in enumerate(notes): pad_note(n, a, b, amp, pan=(j / max(1, len(notes) - 1) - 0.5) * 0.6, **k)
def boom(a, amp=1.0, f0=90, f1=32, dec=2.5):
    i0 = int(a * SR); tt = t[i0:] - a; f = f1 + (f0 - f1) * np.exp(-tt * 3)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / dec)
    nz = sosfilt(butter(2, 900, 'low', fs=SR, output='sos'), rng.normal(0, 1, len(tt))) * np.exp(-tt / 0.6) * 0.5
    add((s + nz) * amp, 0, slice(i0, None))
def swell(a, b, amp, lo=200, hi=4000):                 # rising filtered noise
    i0, i1 = int(a * SR), int(b * SR); nz = rng.normal(0, 1, i1 - i0)
    nz = sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), nz); e = np.linspace(0, 1, i1 - i0) ** 2.5
    add(nz * e * amp, 0, slice(i0, i1))
def shimmer(n, a, b, amp):
    i0, i1 = int(a * SR), int(b * SR); tt = t[i0:i1]
    s = np.sin(2 * np.pi * hz(n) * tt) * (0.6 + 0.4 * np.sin(2 * np.pi * 5.5 * tt)) + 0.4 * np.sin(2 * np.pi * hz(n + 12) * tt)
    e = np.clip((tt - a) / 0.8, 0, 1) * np.clip((b - tt) / 1.2, 0, 1); add(s * e * amp, 0.3, slice(i0, i1))
def pulse(times, amp, f=52):
    for a in times:
        i0 = int(a * SR); i1 = min(N, i0 + int(0.5 * SR)); tt = t[i0:i1] - a
        add(np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.12) * amp, 0, slice(i0, i1))

D2, F2, A2, D3, F3, A3, D4, F4, A4, C4, E4, G3, Bb2, Bb3, C3, E3, G4 = 38, 41, 45, 50, 53, 57, 62, 65, 69, 60, 64, 55, 46, 58, 48, 52, 67
# 1. title: low mysterious drone
chord([D2, A2], 0.0, T_BANG + 0.3, 0.10, att=2.5, rel=0.3, bright=4)
shimmer(A4 + 12, 1.2, T_BANG, 0.015)
swell(1.8, T_BANG, 0.10)
# 2. big bang + expansion: impact, then a slow crescendo through a progression
boom(T_BANG, 0.55)
prog = [([D3, A3, D4, F4], 0), ([Bb2, F3, D4, F4], 5), ([F2, C4, F4, A4], 10), ([C3, G3, E4, G4], 15)]
for notes, o in prog:
    a = T_BANG + 0.2 + o; b = min(a + 5.6, T_WHAT)
    amp = 0.07 + 0.17 * (o / 15)
    chord(notes, a, b, amp, att=1.2 if o else 0.4, rel=0.25 if b == T_WHAT else 1.0, bright=3 + o // 5)
chord([D2], T_BANG + 0.2, T_WHAT, 0.09, att=0.5, rel=0.15, bright=3)
# 3. 'and now... what if': hard stop, only a high shimmer and a sub
shimmer(A4 + 12, T_WHAT + 0.4, T_SPLIT + 0.2, 0.03)
pad_note(26, T_WHAT + 0.2, T_SPLIT + 0.3, 0.10, att=1.0, rel=0.5, bright=2)
# 4. scenarios: darker, a heartbeat that speeds up towards the crunch, silence, then the bounce
dark = [([D3, F3, A3], 0.0), ([G3 - 12, Bb2 + 12, D4], 3.0), ([A2, E3, C4], 6.0), ([Bb2, F3, D4], 9.0)]
for notes, o in dark:
    a = T_SPLIT + o; b = a + 3.6 if o < 9 else T_BOUNCE - 0.6
    chord(notes, a, b, 0.08 + 0.012 * o, att=1.0, rel=0.8 if o < 9 else 0.3, bright=4)
chord([D2], T_SPLIT, T_BOUNCE - 0.6, 0.08, att=1.0, rel=0.3, bright=2)
beats, x, gap = [], T_SPLIT + 0.5, 1.3
while x < T_BOUNCE - 0.7:
    beats.append(x); gap = max(0.28, gap * (0.93 if x > T_CRUNCH - 6 else 0.99)); x += gap
pulse(beats, 0.35)
swell(T_CRUNCH, T_BOUNCE - 0.6, 0.14, 300, 6000)
boom(T_BOUNCE, 0.6, f0=110, dec=3.0)
chord([D3, A3, D4, 66, A4], T_BOUNCE + 0.05, T_Q + 0.5, 0.13, att=0.25, rel=1.5, bright=6)     # D major bloom
shimmer(78, T_BOUNCE + 0.3, T_Q, 0.012)
# 5. open question: suspended, soft
chord([Bb2, F3, A3, D4], T_Q, T_END + 0.6, 0.09, att=1.5, rel=1.2, bright=3)
# 6. end: resolution, fade out
chord([D2, A2, D3, 66, A3], T_END, DUR, 0.11, att=1.5, rel=4.0, bright=4)
shimmer(A4 + 12, T_END + 1.0, DUR - 0.5, 0.012)

# reverb: exponentially decaying noise, stereo
ir_t = np.arange(int(2.8 * SR)) / SR
irL = rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t / 0.9); irR = rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t / 0.9)
irL /= np.sqrt((irL ** 2).sum()); irR /= np.sqrt((irR ** 2).sum())
wl = fftconvolve(L, irL)[:N]; wr = fftconvolve(R, irR)[:N]
outL = 0.75 * L + 0.55 * wl; outR = 0.75 * R + 0.55 * wr
out = np.stack([outL, outR], 1)
out *= np.clip(t / 0.05, 0, 1)[:, None] * np.clip((DUR - t) / 2.0, 0, 1)[:, None] ** 0.7
out = np.tanh(out / np.abs(out).max() * 1.6) / np.tanh(1.6) * 0.89      # soft limiter
with wave.open('musica.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes())
print('ok', out.shape)

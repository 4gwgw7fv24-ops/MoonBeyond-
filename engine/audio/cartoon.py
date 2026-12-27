"""Cartoon sound kit for MoonBeyond: original effects, ambience and light comic music, synthesised from scratch (numpy only; no samples, nothing to license).
usage: cartoon.py score.py DIR     score.py is a cue sheet written with the helpers below; DIR receives one stem per bus used: music, ambience, foley, movement, impacts, transitions, science (48 kHz, 24-bit, stereo, unducked)"""
import os, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; R = np.random.default_rng(11); db = lambda d: 10 ** (d / 20); tm = lambda d: np.arange(max(1, int(d * SR))) / SR; nrm = lambda x: x / (np.abs(x).max() + 1e-9); TAU = 2 * np.pi
f = lambda x, lo=None, hi=None, o=2: sosfilt(butter(o, [lo, hi] if lo and hi else (lo or hi), 'band' if lo and hi else ('high' if lo else 'low'), fs=SR, output='sos'), x)
noise = lambda n: R.standard_normal(n); sweep = lambda fr: TAU * np.cumsum(fr) / SR; ed = lambda x, a=.004, b=.02: x * np.minimum(1, np.arange(len(x)) / (a * SR)) * np.minimum(1, (len(x) - np.arange(len(x))) / (b * SR))
note = lambda n: 440 * 2 ** ((n - 69) / 12)
# --- one-shots
def beep(d=.09, fr=1960): t = tm(d); return ed(nrm(np.sign(np.sin(TAU * fr * t)) * .5 + np.sin(TAU * fr * t)), .003, .01)
def rattle(d): t = tm(d); x = f(noise(len(t)), 900, 5200) * (.5 + .5 * np.sign(np.sin(TAU * 30 * t))) + .6 * np.sin(TAU * 118 * t) * (.5 + .5 * np.sin(TAU * 30 * t)); return ed(nrm(x), .01, .01)
def slap(): t = tm(.3); return nrm(f(noise(len(t)), 300, 6500) * np.exp(-t * 70) + 1.1 * np.sin(sweep(70 + 130 * np.exp(-t * 40))) * np.exp(-t * 18))
def boom(d=2.6): t = tm(d); return nrm(np.tanh(1.9 * np.sin(sweep(34 + 66 * np.exp(-t * 9))) * np.exp(-t * 2.3)) + .5 * f(noise(len(t)), 60, 900) * np.exp(-t * 16))
def thud(fr=90): t = tm(.5); return nrm(np.sin(sweep(fr * .55 + fr * .9 * np.exp(-t * 28))) * np.exp(-t * 11) + .35 * f(noise(len(t)), 200, 1800) * np.exp(-t * 55))
def bonk(fr=410): t = tm(.7); return nrm(sum(a * np.sin(TAU * fr * r * t * (1 + .02 * np.exp(-t * 30))) * np.exp(-t * k) for r, a, k in ((1, 1, 9), (2.71, .5, 17), (5.2, .22, 30))) + .3 * f(noise(len(t)), 500, 4000) * np.exp(-t * 90))
def glass(fr=1500): t = tm(.5); return nrm(sum(a * np.sin(TAU * fr * r * t) * np.exp(-t * k) for r, a, k in ((1, 1, 14), (2.32, .5, 22), (4.25, .3, 34))))
def tick(): t = tm(.06); return nrm(np.sin(TAU * 2350 * t) * np.exp(-t * 150) + .6 * f(noise(len(t)), 3000) * np.exp(-t * 420))
def pop(fr=480): t = tm(.12); return ed(nrm(np.sin(sweep(fr * (1 + 1.3 * np.minimum(t / .05, 1)))) * np.exp(-t * 30)), .001)
def blip(a, b, d=.1): t = tm(d); return ed(nrm(np.sin(sweep(a * (b / a) ** (t / d))) * np.sin(np.pi * t / d) ** .5), .002, .01)
def slide(a, b, d, vib=6., depth=.012): t = tm(d); fr = a * (b / a) ** ((t / d) ** 1.15) * (1 + depth * np.sin(TAU * vib * t)); p = sweep(fr); return ed(nrm(np.sin(p) + .12 * np.sin(2 * p) + .04 * f(noise(len(t)), 1500, 6000)), .03, .05)
def whoosh(d=.5, lo=250, hi=3800, up=True):
    n = int(d * SR); t = np.linspace(0, 1, n); x = noise(n); y = np.zeros(n); K = 12
    for k in range(K): c = lo * (hi / lo) ** (k / (K - 1)); y += f(x, c * .75, min(c * 1.35, 20000)) * np.exp(-(((t if up else 1 - t) * (K - 1) - k) / 1.1) ** 2)
    return nrm(y * np.sin(np.pi * t) ** 1.5)
def cloth(d=.22): t = tm(d); return nrm(f(noise(len(t)), 500, 4200) * np.sin(np.pi * t / d) ** 2 * (1 + .5 * np.sin(TAU * 23 * t)))
def step(k=1.): t = tm(.12); return nrm(np.sin(TAU * 96 * k * t) * np.exp(-t * 46) + .55 * f(noise(len(t)), 500, 3000) * np.exp(-t * 80))
def scuff(d=.16): t = tm(d); return nrm(f(noise(len(t)), 900, 5200) * np.sin(np.pi * t / d) ** 1.4)
def squeak(d, a=620, b=430, rough=34.):          # skin dragged down glass: stick and slip
    t = tm(d); fr = a * (b / a) ** (t / d) * (1 + .05 * np.sin(TAU * 7.3 * t) + .03 * np.sin(TAU * 11.9 * t)); p = sweep(fr); g = .55 + .45 * np.maximum(0, np.sin(sweep(rough * (1 + .3 * np.sin(TAU * 2.1 * t))))) ** .6
    return ed(nrm(f(np.tanh(3 * np.sin(p)) + .4 * np.sin(2.01 * p), 350, 5200) * g), .02, .05)
def chime(ns, d=1.6, gap=.045): x = np.zeros(int((d + gap * len(ns)) * SR)); [x.__setitem__(slice(int(i * gap * SR), int(i * gap * SR) + len(tm(d))), x[int(i * gap * SR):int(i * gap * SR) + len(tm(d))] + sum(a * np.sin(TAU * note(n) * r * tm(d)) * np.exp(-tm(d) * k) for r, a, k in ((1, 1, 4), (3.01, .3, 9), (6.2, .1, 18)))) for i, n in enumerate(ns)]; return nrm(x)
def powerdown(d=.7): t = tm(d); return ed(nrm(np.sin(sweep(520 * .09 ** (t / d))) + .4 * np.sin(sweep(781 * .09 ** (t / d)))), .005, .15)
def zap(k=1.): t = tm(.09); return ed(nrm(np.sin(sweep(2600 * k * np.exp(-t * 16) + 500))) * np.exp(-t * 32), .001)
# --- instruments
def pizz(n, d=.5): fr = note(n); t = tm(d); return nrm(sum(np.sin(TAU * fr * k * t + .3 * k) / k ** 1.25 * np.exp(-t * (5.5 + 3.4 * k)) for k in range(1, 9)) + .16 * f(noise(len(t)), 300, 2600) * np.exp(-t * 130)) * np.minimum(1, t * 600)
def marimba(n, d=.55): fr = note(n); t = tm(d); return nrm(np.sin(TAU * fr * t) * np.exp(-t * 8) + .34 * np.sin(TAU * fr * 3.93 * t) * np.exp(-t * 24) + .1 * np.sin(TAU * fr * 9.6 * t) * np.exp(-t * 60)) * np.minimum(1, t * 900)
def clar(n, d, vib=.006): fr = note(n); t = tm(d); p = sweep(fr * (1 + vib * np.sin(TAU * 5.1 * t) * np.minimum(1, t / .3))); return ed(nrm(np.sin(p) + .38 * np.sin(3 * p) + .16 * np.sin(5 * p) + .05 * np.sin(7 * p)), .03, .09)
def snap(): t = tm(.09); return nrm(f(noise(len(t)), 1300, 3600) * np.exp(-t * 62) + .5 * np.sin(TAU * 1750 * t) * np.exp(-t * 110))
def shaker(): t = tm(.07); return nrm(f(noise(len(t)), 5500, 14000) * np.sin(np.pi * t / .07) ** 2)
# --- mixer
BUSES = ('music', 'ambience', 'foley', 'movement', 'impacts', 'transitions', 'science', 'sfx')   # 'sfx' is the old catch-all; new cue sheets name a bus, and narration is the eighth stem (mix.py)
class Mix:
    def __init__(s, d): s.d = d; s.mute = []; s.N = int(d * SR); s.B = {k: [np.zeros((s.N + 6 * SR, 2)), np.zeros((s.N + 6 * SR, 2))] for k in BUSES}
    def put(s, x, t, g=-14, pan=0., rev=.12, bus='sfx'):
        a = np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1) if x.ndim == 1 else x; i = int(round(t * SR))
        if i < 0: a, i = a[-i:], 0
        dry, wet = s.B[bus]; a = a[:len(dry) - i] * db(g); dry[i:i + len(a)] += a; wet[i:i + len(a)] += a * rev
    def bed(s, t0, t1, lo, hi, g, a=.4, b=.4, wob=0.):     # noise bed: room, wind, street
        t = tm(t1 - t0)
        for c in (-1, 1): x = f(noise(len(t)), lo, hi); x = x / x.std() * (1 + wob * np.sin(TAU * .23 * t + c)); s.put(np.stack([x * (c < 0), x * (c > 0)], 1) * np.minimum(1, np.minimum(t / max(a, 1e-3), (t[-1] - t) / max(b, 1e-3)))[:, None], t0, g, rev=.05, bus='ambience')
    def tone(s, t0, t1, ns, g, a=.8, b=.6, bus='ambience'): t = tm(t1 - t0); s.put(sum(np.sin(TAU * note(n) * t * (1 + .0008 * np.sin(TAU * .17 * t + i))) for i, n in enumerate(ns)) / len(ns) * np.minimum(1, np.minimum(t / a, (t[-1] - t) / b)), t0, g, rev=.4, bus=bus)
    def tune(s, t0, beat, bars, g=-20, t1=99, slow=None):  # comic walk: bass on every step, marimba answers, snaps on two and four. slow=(from, to) runs down like a tape losing power
        L = int((min(t1, s.d) - t0 + 3) * SR); x = np.zeros((L * 2, 2))
        def p(w, u, lv, pan=0): i = int(u * SR); a = np.stack([w * np.cos((pan + 1) * np.pi / 4), w * np.sin((pan + 1) * np.pi / 4)], 1) * db(lv); a = a[:max(0, len(x) - i)]; x[i:i + len(a)] += a
        for i, (b, m) in enumerate(bars):
            u = i * beat; b is not None and p(pizz(b), u, -3, -.12); i % 2 and p(snap(), u, -15, .25); p(shaker(), u + beat * .62, -19, -.3)
            for j, n in enumerate(m): n is not None and p(marimba(n), u + beat * (0, .62)[j], -7, .2)
        if slow:
            t = tm(L / SR); a, b = slow[0] - t0, slow[1] - t0; r = np.interp(t, [0, a, b, b + .01], [1, 1, .22, 0]); q = np.cumsum(r) / SR; amp = np.interp(t, [0, a + (b - a) * .55, b], [1, 1, 0]); x = np.stack([np.interp(q * SR, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1) * amp[:, None]
        else: x = x[:L]; t = tm(L / SR); x *= np.clip((t1 - t0 - t[:len(x)]) / .06, 0, 1)[:, None]
        s.put(x, t0, g, rev=.14, bus='music')
    def cut(s, x, t0, t1, a=.06, b=.04):                  # true silence from t0 to t1, reverb tails included. Set M.mute = [(t0, t1), ...]
        i, j, n, m = int(t0 * SR), int(t1 * SR), int(a * SR), int(b * SR); x[max(0, i - n):i] *= np.linspace(1, 0, n)[-len(x[max(0, i - n):i]):, None]; x[i:j] = 0; x[j:j + m] *= np.linspace(0, 1, m)[:len(x[j:j + m]), None]
    def save(s, out):
        os.makedirs(out, exist_ok=True); t = tm(1.5); ir = np.stack([f(noise(len(t)), 250, 6500) * np.exp(-t * 4.6) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0))
        for k, (dry, w) in s.B.items():
            if not np.abs(dry).max() > 0: os.path.exists(f'{out}/{k}.wav') and os.remove(f'{out}/{k}.wav'); continue
            x = dry[:s.N] + np.stack([fftconvolve(w[:s.N, c], ir[:, c])[:s.N] for c in (0, 1)], 1); [s.cut(x, *q) for q in s.mute]; e = int(.05 * SR); x[-e:] *= np.linspace(1, 0, e)[:, None]; sf.write(f'{out}/{k}.wav', x, SR, subtype='PCM_24'); print(f'  {k:11s} peak {20 * np.log10(np.abs(x).max() + 1e-9):6.1f} dB')
if __name__ == '__main__': g = dict(globals()); exec(compile(open(sys.argv[1]).read(), sys.argv[1], 'exec'), g); g['M'].save(sys.argv[2])

"""Original sound design for MB001, synthesised from scratch (numpy only: no samples, no licences), mixed under the narration.
usage: python mix.py vo.wav lines.json cues.json out.wav      (48 kHz stereo, about -14.5 LUFS, true peak below -1.2 dB)
Every sound has a story reason: before the freeze the world is loud; after it, only what the traveller carries (heart, coat, breath) can sound.
"""
import sys, json, numpy as np, soundfile as sf, subprocess, re
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
SR = 48000; vo_p, lines_p, cue_p, out = sys.argv[1:5]; J = json.load(open(cue_p)); D = J['duration']; N = int(D * SR); TF = J['freeze']; TL = J['dark']
R = np.random.default_rng(7); T = np.arange(N) / SR
f = lambda x, lo=None, hi=None, o=2: sosfilt(butter(o, [lo, hi] if lo and hi else (lo or hi), 'band' if lo and hi else ('high' if lo else 'low'), fs=SR, output='sos'), x)
noise = lambda n: R.standard_normal(n); db = lambda d: 10 ** (d / 20)
tr = np.zeros((N + 6 * SR, 2)); wet = np.zeros_like(tr)
def put(x, t, g=0., pan=0., rev=0.):
    i = int(t * SR); a = np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1) if x.ndim == 1 else x
    if i < 0: a, i = a[-i:], 0
    a = a[:len(tr) - i] * db(g) * 1.0; tr[i:i + len(a)] += a; wet[i:i + len(a)] += a * rev
tm = lambda d: np.arange(int(d * SR)) / SR
nrm = lambda x: x / (np.abs(x).max() + 1e-9)
def tick(k=1.): t = tm(.09); return nrm(np.sin(2 * np.pi * 2350 * k * t) * np.exp(-t * 130) + .7 * np.sin(2 * np.pi * 3870 * k * t) * np.exp(-t * 190) + .5 * f(noise(len(t)), 2500) * np.exp(-t * 420))
def boom(d=2.4, f0=74, f1=31): t = tm(d); ph = 2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * 7)) / SR; return nrm(np.tanh(1.7 * np.sin(ph) * np.exp(-t * 2.6)) + .25 * f(noise(len(t)), 40, 260) * np.exp(-t * 9))
def bell(fr, d=3.): t = tm(d); return nrm(sum(a * np.sin(2 * np.pi * fr * r * t + i) * np.exp(-t * k) for i, (r, a, k) in enumerate([(.5, .5, .8), (1, 1, 1.1), (1.19, .6, 1.5), (1.5, .4, 2), (2, .5, 2.4), (2.74, .3, 3.6), (4.1, .16, 6)])) * np.minimum(1, t * 900))
def heart(): t = tm(.5); g = lambda a, k, fr: k * np.sin(2 * np.pi * fr * (t - a) + 1.2 * np.exp(-np.maximum(t - a, 0) * 40)) * np.exp(-np.maximum(t - a, 0) * 21) * (t >= a) * np.minimum(1, np.maximum(t - a, 0) * 260); return nrm(g(0, 1, 52) + g(.17, .65, 64))
def whoosh(d=.7, lo=300, hi=3200, up=True):
    n = int(d * SR); t = np.linspace(0, 1, n); x = noise(n); y = np.zeros(n); K = 12     # crossfaded band-pass bank = moving filter
    for k in range(K):
        c = lo * (hi / lo) ** (k / (K - 1)); w = np.exp(-(((t if up else 1 - t) * (K - 1) - k) / 1.1) ** 2); y += f(x, c * .75, min(c * 1.35, 20000)) * w
    return nrm(y * np.sin(np.pi * t) ** 1.6)
def riser(d=1.1): t = tm(d); u = t / d; ph = 2 * np.pi * np.cumsum(120 * 2 ** (u * 2.6)) / SR; return nrm((.5 * np.sin(ph) + .3 * np.sin(1.503 * ph) + .6 * f(noise(len(t)), 900, 9000) * u) * u ** 2.4)
def drop(fr=900): t = tm(.22); return nrm(np.sin(2 * np.pi * np.cumsum(fr * (1 + .9 * np.minimum(t / .05, 1))) / SR) * np.exp(-t * 26) * np.minimum(1, t * 700))
def paper(d=.16): t = tm(d); return nrm(f(noise(len(t)), 1400, 9000) * (np.exp(-t * 34) + .5 * np.exp(-((t - .07) / .012) ** 2)) + .6 * f(noise(len(t)), 120, 500) * np.exp(-t * 60))
def clunk(): t = tm(.6); return nrm(np.sin(2 * np.pi * 92 * t) * np.exp(-t * 15) + .6 * f(noise(len(t)), 700, 4200) * np.exp(-t * 90) + .35 * np.sin(2 * np.pi * 610 * t) * np.exp(-t * 40))
def horn(d=.62): t = tm(d); s = sum(np.sign(np.sin(2 * np.pi * q * t)) for q in (349., 440.)); return nrm(f(s, 250, 2200) * np.minimum(1, t * 60))
def chord(fr, d, a=.6): t = tm(d); return nrm(sum(np.sin(2 * np.pi * q * k * t * (1 + .0012 * np.sin(2 * np.pi * .13 * t + i)) + i * 1.7) / k ** 1.7 for i, q in enumerate(fr) for k in (1, 2, 3))) * np.minimum(1, t / a) * np.minimum(1, (d - t) / .7)
SND = dict(tick=tick, boom=boom, bell=lambda: bell(196), ping=lambda: bell(784, 2.2), whoosh=whoosh, whooshdown=lambda: whoosh(.6, 250, 2600, False), pop=lambda: drop(520), pop2=lambda: drop(620), pop3=lambda: drop(740), pop4=lambda: drop(880), paper=paper, clunk=clunk, horn=horn, heart=heart, riser=riser)
# --- living world, cut dead at the freeze
live = (T < TF).astype(float); live[int((TF - .012) * SR):int(TF * SR)] = np.linspace(1, 0, int(TF * SR) - int((TF - .012) * SR))
for ch in (0, 1):
    r = f(noise(N), 900, 11000, 1) * (1 + .18 * f(noise(N), None, 3) / .01 * .0); r = r / r.std() * .05
    eng = f(noise(N), 45, 190); eng = eng / eng.std() * .05 * np.interp(T, [0, 1.2, TF], [.5, 1, 1.5]); tr[:N, ch] += (r + eng) * live * db(-3)
for i in range(120): put(drop(1500 + R.random() * 2600)[:int(.05 * SR)], R.random() * (TF - .06), -34 - R.random() * 9, R.random() * 1.8 - .9)
pulse = [0.02 + i * .5 for i in range(6) if .02 + i * .5 < TF - .05]
for i, t in enumerate(pulse): put(tick(1 if i % 2 == 0 else .84), t, -15 + i * .9, .15, .15)
put(chord([110, 164.8, 220], TF + .02, .3) * np.minimum(1, (TF - tm(TF + .02)).clip(0) * 80), 0, -23)
put(riser(1.0), TF - 1.0, -17); put(horn()[:int((TF - 2.04) * SR)], 2.04, -21, .55)
# --- freeze
put(boom(), TF, -5.5, 0, .25); put(bell(146.8, 1.6), TF, -17, 0, .35); put(whoosh(.45, 300, 7000, False), TF - .02, -16)
# --- frozen: thin air tone, sub bed, the only heart still beating
d = TL - TF; put(chord([1174.7, 1760, 2637], d, 1.0), TF + .3, -40, 0, .8); put(chord([73.4, 110, 146.8], d + .3, 1.4), TF + .4, -21); hb = TF + .62
while hb < TL + .7: put(heart(), hb, -11 if hb > 11 else -14.5); hb += .92 if hb < 9 else .74
if J.get('lift', 1): put(chord([146.8, 220, 293.7, 370], 1.75, .35), 9.5, -21, 0, .5)                      # the superpower minute: harmony opens for one breath
for c in J['cues']: put(SND[c['s']](), c['t'], c.get('db', -14), c.get('pan', 0), c.get('rev', .25))
# --- reverb: decaying noise
ir_t = tm(2.6); ir = np.stack([f(noise(len(ir_t)), 250, 6500) * np.exp(-ir_t * 2.6) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); L = N + SR
sfx = tr[:N].copy(); sfx += np.stack([fftconvolve(wet[:N, c], ir[:, c])[:N] for c in (0, 1)], 1) * .8
# --- narration + ducking
vo, sr = sf.read(vo_p); assert sr == SR; vo = vo if vo.ndim == 1 else vo.mean(1); v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]
env = sosfiltfilt(butter(1, 5, 'low', fs=SR, output='sos'), np.abs(v)); g = 1 - .52 * np.clip(env / (np.percentile(env[env > env.max() * .1], 50) + 1e-9), 0, 1)
v = v / np.sqrt((v[np.abs(v) > .02] ** 2).mean()) * db(-17.5); m = sfx * g[:, None] + v[:, None]
sp = lambda x: f(x, 300, 4000, 3)
for l in json.load(open(lines_p))['lines']:
    a, b = int(l['t'] * SR), int(l['end'] * SR); q_ = 10 * np.log10((sp(v)[a:b] ** 2).mean() / (sp(sfx.mean(1) * g)[a:b] ** 2).mean()); print(f"  voice over bed (300-4000 Hz) {q_:5.1f} dB {'ok ' if q_ > 9 else 'LOW'} {l['text']}")
m[-int(.06 * SR):] *= np.linspace(1, 0, int(.06 * SR))[:, None]
sf.write(out + '.raw.wav', m / max(1, np.abs(m).max()), SR, subtype='FLOAT')
a = 'loudnorm=I=-14.5:TP=-1.8:LRA=11'; e = subprocess.run(['ffmpeg', '-hide_banner', '-i', out + '.raw.wav', '-af', a + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; q = json.loads(re.search(r'\{[^{}]+\}\s*$', e[:e.rindex('}') + 1]).group())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.raw.wav', '-af', f"{a}:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}:linear=true,alimiter=limit=0.82:level=0", '-ar', str(SR), '-c:a', 'pcm_s24le', out], check=True)
import os; os.remove(out + '.raw.wav')
e = subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr[-700:]; print(out, 'I', re.findall(r'I:\s+(-?[\d.]+)', e)[-1], 'LUFS  TP', re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1], 'dBTP')

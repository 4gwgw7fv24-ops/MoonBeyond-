"""The MoonBeyond sound-effects library. Every sound is synthesised here from mathematics: no recordings, no samples, no downloads, so there is nothing to license, credit or pay for.

    python engine/sound/sfx.py list                         the catalogue
    python engine/sound/sfx.py render DIR [name ...]        audition files, 48 kHz 24-bit
    python engine/sound/sfx.py catalogue FILE.md            writes the catalogue as a table

Use from code:  from sfx import make;  x = make('clock_tick', seed=3, pitch=1.1)     -> array (samples, 2)
Every sound comes back at the same perceived loudness (0 dB = loudest 100 ms at 0 LUFS, K-weighted), so a level in a cue sheet means the same thing for a click and for a rumble.
The same name, seed and options always give the same samples. A new seed gives a sister of the sound, never an exact repeat.
"""
import inspect, sys, zlib
from pathlib import Path
import numpy as np
from scipy.signal import butter, fftconvolve, lfilter, sosfilt

SR = 48000
TAU = 2 * np.pi
LIB = {}
db = lambda d: 10 ** (d / 20)
tm = lambda d: np.arange(max(1, int(d * SR))) / SR
nrm = lambda x: x / (np.abs(x).max() + 1e-12)
turn = lambda fr: TAU * np.cumsum(fr) / SR                                    # phase of a tone whose pitch moves
hz = lambda n: 440 * 2 ** ((n - 69) / 12)

def band(x, lo=None, hi=None, o=2):
    return sosfilt(butter(o, [lo, hi] if lo and hi else (lo or hi), 'band' if lo and hi else 'high' if lo else 'low', fs=SR, output='sos'), x, axis=0)

def edge(x, a=.003, b=.02):
    n = np.arange(len(x)); g = np.minimum(1, n / max(1, a * SR)) * np.minimum(1, (len(x) - 1 - n) / max(1, b * SR)); return x * (g[:, None] if x.ndim == 2 else g)

def modes(d, parts, r):
    """A struck object: every (frequency, level, decay per second) rings and dies on its own."""
    t = tm(d); return sum(a * np.sin(TAU * f * t + r.uniform(0, TAU)) * np.exp(-t * k) for f, a, k in parts)

def drift(d, r, rate=3., lo=.3, hi=1.):
    """A slow random swell, so that beds and cloth never sound like a machine."""
    n = max(3, int(d * rate) + 2); return np.interp(tm(d), np.linspace(0, d, n), r.uniform(lo, hi, n))

def space(x, size='room', wet=.15, seed=1):
    """A small synthetic room or hall: filtered noise that dies away, different left and right."""
    d, lo, hi, k, pre = {'small': (.25, 250, 6000, 26, .004), 'room': (.5, 200, 5200, 13, .009), 'hall': (2.2, 160, 4200, 3.1, .022), 'void': (3.6, 90, 2400, 1.7, .03)}[size]
    r = np.random.default_rng(seed); t = tm(d); ir = np.stack([band(r.standard_normal(len(t)), lo, hi) * np.exp(-t * k) for _ in 'LR'], 1); ir /= np.sqrt((ir ** 2).sum(0)); x = x if x.ndim == 2 else np.stack([x, x], 1); p = int(pre * SR)
    out = np.zeros((len(x) + len(t) + p, 2)); out[:len(x)] += x; w = np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1); out[p:p + len(w)] += w * wet; return edge(out, 0, .05)

def kweight(x):
    """ITU-R BS.1770 weighting at 48 kHz: how loud it sounds, not how big the wave is."""
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x, axis=0)
    return lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], y, axis=0)

def loudest(x, win=.1):
    y = kweight(x if x.ndim == 2 else np.stack([x, x], 1)); p = (y ** 2).sum(1); n = int(win * SR); c = np.cumsum(np.r_[0, np.r_[p, np.zeros(n)]]); return -.691 + 10 * np.log10((c[n:] - c[:-n]).max() / n + 1e-12)

def sound(group, about, use, lead=None):                                      # lead: the option that says how long the sound runs before the event itself
    def reg(fn): LIB[fn.__name__] = dict(fn=fn, group=group, lead=lead, about=about, use=use, opts={k: p.default for k, p in list(inspect.signature(fn).parameters.items())[1:]}); return fn
    return reg

def make(name, seed=0, **o):
    q = LIB[name]; bad = set(o) - set(q['opts'])
    if bad: raise SystemExit(f'{name} has no option {bad}. It has {list(q["opts"])}')
    r = np.random.default_rng([zlib.crc32(name.encode()), int(seed)]); x = q['fn'](r, **o); x = x if x.ndim == 2 else np.stack([x, x], 1)
    return x * db(-loudest(x))

# ------------------------------------------------------------------ time
@sound('time', 'One beat of a small mechanical clock: the lever lands, the case answers', 'clocks, seconds, waiting')
def clock_tick(r, pitch=1., tock=0):
    p = pitch * (.86 if tock else 1) * r.uniform(.99, 1.01); d = .16; t = tm(d)
    x = modes(d, [(2150 * p, .8, 150), (3480 * p, .5, 210), (5150 * p, .28, 280), (690 * p, .55, 75), (310 * p, .5, 48)], r) + .5 * band(r.standard_normal(len(t)), 1800, 9000) * np.exp(-t * 520); i = int(.011 * SR); y = x.copy(); y[i:] += .35 * x[:-i]
    return space(edge(y, .0004, .03), 'small', .22)

@sound('time', 'Everything stops at once: air pulled away, a deep fall, a thin glass ring left hanging', 'the moment the world freezes', lead='pull')
def time_stop(r, d=2.6, pull=.35):
    t = tm(d); n = int(pull * SR); a = np.zeros(int((d + pull) * SR)); u = np.linspace(0, 1, n); a[:n] += .30 * band(r.standard_normal(n), 220, 3200) * u ** 3
    fall = np.sin(turn(30 + 105 * np.exp(-t * 6.5))) * np.exp(-t * 1.9) * np.minimum(1, t / .004); fall = np.tanh(1.8 * fall) * .6 + .5 * np.sin(turn(60 + 210 * np.exp(-t * 6.5))) * np.exp(-t * 3.2)
    ring = sum(g * np.sin(TAU * f * t) * np.exp(-t * k) for f, g, k in ((1174.7, .05, 1.6), (1760, .035, 1.9), (2637, .018, 2.6))) * np.minimum(1, t / .05)
    a[n:] += fall + ring; return space(edge(a, .01, .5), 'void', .16)

@sound('time', 'Time runs again: a soft breath of air opens up and the room comes back', 'the world starting to move')
def time_start(r, d=1.6):
    t = tm(d); u = t / d; x = np.stack([band(r.standard_normal(len(t)), 260, 2600) for _ in 'LR'], 1) * (np.sin(np.pi * u ** .6) ** 2 * .35)[:, None]; low = np.sin(turn(52 + 62 * u ** .7)) * np.sin(np.pi * np.minimum(1, u ** .7)) ** 1.5
    return space(edge(x + (.75 * low + .12 * np.sin(turn(208 + 122 * u ** .7)) * np.sin(np.pi * u) ** 2)[:, None], .02, .3), 'hall', .2)

@sound('time', 'A held low tone with a slow beat inside it: something is not moving that should be', 'frozen scenes, tension, under a pause')
def suspended(r, d=4., low=55.):
    t = tm(d); x = sum(g * np.sin(TAU * low * m * t + r.uniform(0, 6)) for m, g in ((1, 1), (1.0065, .8), (1.5, .35), (2.003, .30), (3.01, .14), (4.02, .08)))
    return edge(np.stack([x, np.roll(x, 210)], 1) * drift(d, r, 1.2, .75, 1)[:, None], min(.8, d / 3), min(1.2, d / 3))

@sound('time', 'A bedside alarm heard from the pillow: three short beeps through a cheap speaker', 'morning, a loop back to the start')
def alarm_beeps(r, n=3, gap=.085, pitch=1960.):
    x = np.zeros(int((n * gap + .1) * SR)); t = tm(.06); b = edge(np.tanh(2.4 * np.sin(TAU * pitch * t)) + .2 * np.sin(TAU * 2 * pitch * t), .002, .006)
    for i in range(n): k = int(i * gap * SR); x[k:k + len(b)] += b
    return space(band(x, 700, 5200), 'room', .22)

# ------------------------------------------------------------------ mind and electricity
@sound('mind', 'A handful of tiny electrical snaps running across the picture', 'nerve signals, thinking, data')
def synapse(r, d=.8, n=12, pitch=1.):
    x = np.zeros((int((d + .1) * SR), 2)); at = np.sort(r.uniform(0, d, n))
    for s in at:
        t = tm(.05); p = r.uniform(900, 2600) * pitch; c = np.sin(turn(p * (1 + 1.6 * np.exp(-t * 190)))) * np.exp(-t * r.uniform(90, 170)) + .25 * band(r.standard_normal(len(t)), 2500, 9000) * np.exp(-t * 420); g, pn = r.uniform(.35, 1), r.uniform(.15, .85); i = int(s * SR); x[i:i + len(t)] += np.stack([c * (1 - pn), c * pn], 1) * g
    return space(x, 'room', .25)

@sound('mind', 'A machine losing power: the hum sinks, thins out and is gone', 'a brain, a ship or an idea switching off')
def power_down(r, d=1.1, start=196.):
    t = tm(d); u = t / d; f = start * .16 ** (u ** .8); x = sum(np.sin(m * turn(f)) / m ** 1.3 for m in (1, 2, 3, 4, 5)) * (1 - u) ** 1.1; return space(edge(band(x, None, 1800) + .05 * r.standard_normal(len(t)) * (1 - u) ** 3, .015, .1), 'room', .2)

@sound('mind', 'A small warm click with a glow behind it: one thing comes on', 'an exception, a lamp, a decision')
def switch_on(r, note=69):
    d = 1.2; t = tm(d); g = sum(a * np.sin(TAU * hz(note) * m * t) * np.exp(-t * k) for m, a, k in ((1, .5, 4.2), (2, .16, 6), (3, .06, 9))) * np.minimum(1, t / .03); x = np.zeros(len(t)); c = modes(.06, [(1450, .9, 160), (2600, .5, 230), (420, .7, 95)], r); x[:len(c)] += edge(c, .0003, .01) * .8; x += .5 * g; return space(x, 'room', .25)

# ------------------------------------------------------------------ light
@sound('light', 'Light touching something: a clean glass point with a soft tail', 'a photon arriving, a mirror contact')
def photon(r, note=88, soft=0.):
    d = .9; t = tm(d); f = hz(note); x = np.sin(TAU * f * t + .9 * np.exp(-t * 26) * np.sin(TAU * f * 2.76 * t)) * np.exp(-t * 7) + .22 * np.sin(TAU * f * 2.003 * t) * np.exp(-t * 13); x *= np.minimum(1, t / (.0015 + .03 * soft)); x += (1 - soft) * .12 * band(r.standard_normal(len(t)), 5000, 12000) * np.exp(-t * 260); return space(edge(x, .0005, .1), 'hall', .20)

@sound('light', 'Light in flight: a faint moving shimmer, more felt than heard', 'following a photon through space')
def light_travel(r, d=1.5, note=76, to=0., pan0=-.5, pan1=.5):
    t = tm(d); u = t / d; f = hz(note) * 2 ** (to * u / 12); p = turn(f); e = np.sin(np.pi * u) ** 1.2; x = (np.sin(p + 1.1 * np.sin(1.5 * p)) * .3 + np.sin(2.005 * p) * .12) * (.75 + .25 * np.sin(TAU * 9 * t)) * e + .10 * band(r.standard_normal(len(t)), 3500, 9000) * e ** 2
    a = (pan0 + (pan1 - pan0) * u + 1) * np.pi / 4; return space(np.stack([x * np.cos(a), x * np.sin(a)], 1), 'hall', .35)

@sound('light', 'The light goes out: warmth draws in to a point and closes', 'darkness, an eye closing, a cut to black')
def go_dark(r, d=1.4):
    t = tm(d); u = t / d; x = sum(np.sin(turn(f * (1 - .35 * u ** 2))) / (i + 1) for i, f in enumerate((220, 330, 440))) * (1 - u) ** 1.6; n = band(r.standard_normal(len(t)), 300, 1600) * (1 - u) ** 3 * .25; lo = np.sin(turn(46 + 36 * np.exp(-t * 5))) * np.exp(-((t - d * .72) / .16) ** 2); return space(edge(.6 * x + n + .9 * lo, .05, .05), 'hall', .22)

# ------------------------------------------------------------------ air
@sound('air', 'The sound of a quiet bedroom with the window shut: almost nothing, but alive', 'under any indoor scene while time runs')
def room_air(r, d=6.):
    n = len(tm(d)); x = np.stack([band(r.standard_normal(n), 70, 420) + .22 * band(r.standard_normal(n), 420, 2400) for _ in 'LR'], 1); return edge(x * drift(d, r, .8, .7, 1)[:, None], min(.4, d / 4), min(.4, d / 4))

@sound('air', 'Open air: light wind moving past, no weather', 'outdoors, a street, height')
def open_air(r, d=6.):
    n = len(tm(d)); x = np.stack([band(r.standard_normal(n), 150, 900) * drift(d, r, 1.6, .35, 1) + .3 * band(r.standard_normal(n), 900, 3800) * drift(d, r, 2.4, .1, 1) for _ in 'LR'], 1); return edge(x, min(.5, d / 4), min(.6, d / 4))

@sound('air', 'Air going into a chest', 'breathing in')
def breath_in(r, d=1.1):
    t = tm(d); u = t / d; e = u ** .9 * np.minimum(1, (1 - u) / .10); x = band(r.standard_normal(len(t)), 500, 1500) + .7 * band(r.standard_normal(len(t)), 1700, 3600) * (.5 + .5 * u); return space(edge(x * e, .02, .03), 'small', .1)

@sound('air', 'Air leaving a chest', 'breathing out, a sigh')
def breath_out(r, d=1.1):
    t = tm(d); u = t / d; e = np.minimum(1, t / .07) * (1 - u) ** 1.5; x = band(r.standard_normal(len(t)), 380, 1250) + .4 * band(r.standard_normal(len(t)), 1500, 3000); return space(edge(x * e, .02, .05), 'small', .1)

@sound('air', 'A soft current of air with grains in it: many small things being carried', 'molecules moving, air flowing in')
def air_flow(r, d=1.2, pan0=-.6, pan1=.2):
    t = tm(d); u = t / d; e = np.sin(np.pi * u) ** 1.3; g = np.zeros(len(t))
    for s in r.integers(0, max(1, len(t) - 600), int(70 * d)): g[s:s + 500] += np.hanning(500) * r.uniform(.2, 1)
    x = band(r.standard_normal(len(t)), 260, 1500) * e * .8 + band(r.standard_normal(len(t)), 1500, 4200) * g * e * .22; a = (pan0 + (pan1 - pan0) * u + 1) * np.pi / 4; return space(np.stack([x * np.cos(a), x * np.sin(a)], 1), 'small', .12)

@sound('air', 'Air setting hard: a dull knock and a few dry creaks', 'the air freezing solid')
def air_sets(r, d=.8):
    t = tm(d); x = np.sin(turn(58 + 90 * np.exp(-t * 32))) * np.exp(-t * 11) * .6 + modes(d, [(196, .4, 24), (318, .3, 32), (505, .18, 45)], r); k = np.zeros(len(t))
    for s in np.sort(r.uniform(.01, d * .55, 7)): i = int(s * SR); c = band(r.standard_normal(900), 900, 3600) * np.exp(-np.arange(900) / SR * 420); k[i:i + 900] += c[:len(k) - i] * r.uniform(.2, .8) * np.exp(-s * 3)
    return space(edge(x + .8 * k, .001, .1), 'room', .15)

@sound('air', 'A breath against something shut: a short dry strain that gets nowhere', 'sucking on a straw when the air cannot move')
def blocked_suck(r, d=.55):
    t = tm(d); u = t / d; e = np.sin(np.pi * u ** .7) ** .8; f = 330 + 90 * u; x = band(r.standard_normal(len(t)), 700, 1900) * e * .5 + .3 * np.sin(turn(f)) * np.maximum(0, np.sin(TAU * 31 * t)) ** 3 * e; x[int(.93 * len(t)):] *= .1; return space(edge(x, .01, .008), 'small', .08)

@sound('air', 'Something large passing close: the body of the air, not a swish', 'one motivated camera move, a launch, a pass')
def air_pass(r, d=1., lo=110., hi=900., peak=.55, pan0=-.5, pan1=.5):
    t = tm(d); u = t / d; w = np.where(u < peak, u / peak, (1 - u) / (1 - peak)) ** 1.8; x = band(r.standard_normal(len(t)), lo, hi) * w + .25 * band(r.standard_normal(len(t)), hi, hi * 2.6) * w ** 3; a = (pan0 + (pan1 - pan0) * u + 1) * np.pi / 4; return space(edge(np.stack([x * np.cos(a), x * np.sin(a)], 1), .01, .05), 'hall', .12)

# ------------------------------------------------------------------ body
@sound('body', 'Clothing moving with an arm or a turn', 'any gesture that matters')
def cloth(r, d=.4, weight=1.):
    t = tm(d); g = np.interp(t, np.linspace(0, d, 7), np.r_[0, r.uniform(.3, 1, 5), 0]) ** 1.4; x = band(r.standard_normal(len(t)), 240 / weight, 2300 / weight) * g + .25 * band(r.standard_normal(len(t)), 2300, 5200) * g ** 2; return space(edge(x, .01, .03), 'small', .12)

@sound('body', 'A trainer landing on a hard floor: heel, then sole', 'steps, landing, a stumble')
def step(r, weight=1., soft=0.):
    t = tm(.24); h = r.uniform(.93, 1.07); x = np.sin(turn(74 * h + 80 * np.exp(-t * 62))) * np.exp(-t * 30) * weight + modes(.24, [(236 * h, .62, 60), (412 * h, .36, 85)], r) + (1 - soft) * .8 * band(r.standard_normal(len(t)), 500, 3200) * np.exp(-t * 110) + .15 * band(r.standard_normal(len(t)), 300, 1900) * np.exp(-((t - .06) / .018) ** 2); return space(edge(x, .0006, .04), 'small', .16)

@sound('body', 'A whole person meeting something that does not give: hands, chest, the deep thump, then nothing', 'the one big comic impact in a film', lead='hands')
def body_hit(r, d=1.6, hands=.055):
    t = tm(d); x = np.zeros(len(t)); s = tm(.12)
    for o, g in ((0, .34), (hands * .55, .30)): i = int(o * SR); x[i:i + len(s)] += g * (band(r.standard_normal(len(s)), 500, 3600) * np.exp(-s * 95) + .6 * np.sin(TAU * 210 * s) * np.exp(-s * 60))
    i = int(hands * SR); u = t[:len(t) - i]; x[i:] += np.tanh(2.1 * np.sin(turn(39 + 96 * np.exp(-u * 24))) * np.exp(-u * 6.2)) + 1.2 * modes(len(u) / SR, [(148, .8, 20), (231, .6, 28), (365, .4, 40), (540, .2, 55)], r)[:len(u)] + .8 * band(r.standard_normal(len(u)), 250, 2600) * np.exp(-u * 60); return space(edge(x, .0004, .3), 'room', .13)

@sound('body', 'Skin sliding down something smooth: it sticks, slips and sticks', 'a slow slide down glass')
def skin_slide(r, d=.7, a=310., b=225.):
    t = tm(d); u = t / d; f = a * (b / a) ** u * (1 + .02 * band(r.standard_normal(len(t)), None, 14) * 6); g = np.clip(band(r.standard_normal(len(t)), None, 26) * 9 + .35, 0, 1); s = 2 * ((turn(f) / TAU) % 1) - 1; x = (band(s, 200, 1700) * .5 + band(r.standard_normal(len(t)), 500, 2200) * .30) * g * np.sin(np.pi * u) ** .6; return space(edge(x, .02, .04), 'small', .12)

@sound('body', 'Suction letting go', 'a face, a cup or a seal coming off')
def pop(r, pitch=1.):
    t = tm(.13); x = np.sin(turn(pitch * (215 + 330 * np.minimum(1, t / .028)))) * np.exp(-t * 46) * np.minimum(1, t / .002) + .18 * band(r.standard_normal(len(t)), 900, 3800) * np.exp(-t * 170); return space(edge(x, .001, .02), 'small', .14)

@sound('body', 'Weight dropping into a padded seat or onto a mattress', 'sitting, lying down, landing')
def soft_land(r, weight=1.):
    t = tm(.55); x = np.sin(turn(52 + 58 * np.exp(-t * 26))) * np.exp(-t * 13) * weight * .7 + 1.5 * band(r.standard_normal(len(t)), 140, 900) * np.exp(-t * 20) + .16 * band(r.standard_normal(len(t)), 900, 2600) * np.exp(-((t - .07) / .05) ** 2); return space(edge(x, .003, .1), 'small', .14)

@sound('body', 'One bite of something soft', 'eating')
def bite(r):
    x = np.zeros(int(.34 * SR))
    for s in np.sort(r.uniform(0, .17, 12)): i = int(s * SR); t = tm(.03); x[i:i + len(t)] += band(r.standard_normal(len(t)), 260, 2400) * np.exp(-t * 130) * r.uniform(.25, 1)
    t = tm(.34); return space(edge(x + .35 * np.sin(TAU * 130 * t) * np.exp(-t * 40), .002, .05), 'small', .1)

@sound('body', 'A short puff at a candle', 'blowing something out')
def blow(r, d=.45):
    t = tm(d); u = t / d; x = band(r.standard_normal(len(t)), 300, 2600) * np.minimum(1, t / .025) * (1 - u) ** 1.3 + .4 * band(r.standard_normal(len(t)), 60, 220) * (1 - u) ** 2; return space(edge(x, .006, .05), 'small', .1)

@sound('body', 'Two heartbeats, from the inside', 'silence with a person in it')
def heartbeat(r):
    x = np.zeros(int(.7 * SR)); t = tm(.24)
    for s, g in ((0, 1.), (.22, .62)): i = int(s * SR); x[i:i + len(t)] += g * (np.sin(turn(44 + 30 * np.exp(-t * 28))) * np.exp(-t * 15) + .3 * np.sin(TAU * 118 * t) * np.exp(-t * 34))
    return edge(x, .003, .08)

# ------------------------------------------------------------------ objects
@sound('object', 'One steel string plucked and left to ring in a wooden body', 'guitar, a wave starting')
def string(r, note=45, d=2.2, bright=.16, damp=.9985):
    f = hz(note); n = int(d * SR); L = int(SR / f - .5); fr = SR / f - .5 - L; ex = band(r.uniform(-1, 1, 3 * (L + 1)), None, 900 + 7000 * bright)[L + 1:2 * L + 2]; ex = ex - np.roll(ex, max(1, int(L * .19))); y = np.zeros(n + L + 2); y[:L + 1] = ex
    for i in range(L + 1, n + L + 1, L - 1): a = np.arange(i, i + min(L - 1, n + L + 1 - i)); p, q, s = y[a - L], y[a - L - 1], y[np.maximum(a - L - 2, 0)]; y[a] = damp * (((1 - fr) * p + fr * q) * .92 + .04 * (p + q) * .5 + .04 * (q + s) * .5)
    x = nrm(y[L + 1:L + 1 + n]); x = x + .7 * band(x, 90, 240) + .35 * band(x, 380, 620); return space(edge(x, .0008, .15), 'room', .12)

@sound('object', 'One steel ball meeting the next', 'a desk cradle, small metal, a clean point in time')
def steel_click(r, pitch=1.):
    t = tm(.2); p = pitch * r.uniform(.992, 1.008); x = modes(.2, [(1130 * p, .55, 52), (2480 * p, .6, 78), (4020 * p, .34, 120), (6350 * p, .15, 190), (300 * p, .4, 60)], r) + .3 * band(r.standard_normal(len(t)), 2000, 9000) * np.exp(-t * 700); return space(edge(x, .0003, .04), 'room', .16)

@sound('object', 'A finger, a pen or a chess piece touching wood', 'taps, putting something down')
def tap(r, pitch=1.):
    t = tm(.12); x = modes(.12, [(410 * pitch, .8, 70), (890 * pitch, .45, 105), (1710 * pitch, .22, 160), (150 * pitch, .4, 50)], r) + .25 * band(r.standard_normal(len(t)), 900, 5000) * np.exp(-t * 330); return space(edge(x, .0004, .02), 'small', .2)

@sound('object', 'A solid button: down, and the click inside it', 'pressing something that matters')
def button(r, pitch=1.):
    x = np.zeros(int(.3 * SR)); a = modes(.12, [(118 * pitch, 1, 34), (260 * pitch, .5, 58), (980 * pitch, .3, 120)], r) + .2 * band(r.standard_normal(int(.12 * SR)), 600, 3600) * np.exp(-tm(.12) * 190); b = modes(.06, [(1750 * pitch, .5, 170), (3100 * pitch, .3, 260)], r); x[:len(a)] += a; i = int(.034 * SR); x[i:i + len(b)] += .6 * b; return space(edge(x, .0005, .05), 'small', .18)

@sound('object', 'A label or a stamp arriving: paper weight, no fanfare', 'a card, a tag, a title; use for a few, not for every one')
def label(r, pitch=1.):
    t = tm(.14); x = modes(.14, [(182 * pitch, .8, 48), (372 * pitch, .35, 72)], r) + .5 * band(r.standard_normal(len(t)), 700, 3000) * np.exp(-t * 130); return space(edge(x, .001, .03), 'small', .12)

@sound('object', 'Paper or card sliding a short way', 'a reminder pushed aside, a page')
def paper(r, d=.4):
    t = tm(d); g = np.zeros(len(t))
    for i in r.integers(0, max(1, len(t) - 400), int(42 * d) + 2): g[i:i + 400] += np.hanning(400) * r.uniform(.3, 1)
    x = band(r.standard_normal(len(t)), 1100, 6000) * (.18 + .8 * g) * np.sin(np.pi * t / d) ** .8; return space(edge(x, .01, .05), 'small', .1)

@sound('object', 'A small electric motor turning: a helpful machine', 'robots, mechanisms')
def servo(r, d=.5, a=150., b=250.):
    t = tm(d); f = a + (b - a) * np.sin(np.pi * t / d); x = band(np.sign(np.sin(turn(f))), 180, 1500) * .6 + .1 * band(r.standard_normal(len(t)), 900, 3200); return space(edge(x, .04, .06), 'small', .12)

@sound('object', 'A single quiet marker for a number or a result: round, short, not a bell', 'a figure appearing, a reading, a count')
def marker(r, note=69):
    d = .8; t = tm(d); f = hz(note); x = (np.sin(TAU * f * t) * np.exp(-t * 6.5) + .28 * np.sin(TAU * f * 3.93 * t) * np.exp(-t * 22) + .10 * np.sin(TAU * f * 2 * t) * np.exp(-t * 11)) * np.minimum(1, t / .003); return space(edge(x, .001, .1), 'room', .22)

# ------------------------------------------------------------------ space and scale
@sound('space', 'Inside a ship: a low steady engine felt through the floor', 'any cabin scene')
def ship_hum(r, d=6., pitch=1.):
    t = tm(d); x = sum(np.sin(TAU * f * pitch * t + r.uniform(0, 6)) * g for f, g in ((55, 1), (82.6, .5), (110.4, .45), (165.2, .22), (220.7, .1))) * drift(d, r, .7, .85, 1); n = np.stack([band(r.standard_normal(len(t)), 90, 520) for _ in 'LR'], 1) * .55; return edge(x[:, None] + n, min(.35, d / 4), min(.35, d / 4))

@sound('space', 'Engines taking hold: the rumble rises from the floor, no explosion', 'a launch, leaving, speed')
def engines(r, d=2.4, peak=.35):
    t = tm(d); u = t / d; w = np.where(u < peak, (u / peak) ** 1.6, ((1 - u) / (1 - peak)) ** 1.3); x = np.stack([band(r.standard_normal(len(t)), 45, 300) + .9 * band(r.standard_normal(len(t)), 300, 1200) * w for _ in 'LR'], 1) * w[:, None] * 1.2; return space(edge(x + (np.sin(turn(38 + 34 * u)) * w)[:, None] * .4, .02, .2), 'hall', .10)

@sound('space', 'A deep soft note opening under an idea: scale, not drama', 'a revelation; two or three in a film at most')
def reveal(r, d=3.2, note=38):
    t = tm(d); f = hz(note); e = np.minimum(1, t / .22) * np.exp(-np.maximum(0, t - .5) * 1.25); x = sum(g * np.sin(TAU * f * m * t * (1 + .0006 * i) + r.uniform(0, 6)) for i, (m, g) in enumerate(((1, 1), (2, .5), (3, .28), (4, .16), (6, .06)))); s = sum(.05 * np.sin(TAU * f * m * t + r.uniform(0, 6)) for m in (8, 10, 12)) * np.minimum(1, t / .7) * np.exp(-np.maximum(0, t - .8) * 1.6); return space(edge((x + s) * e, .02, .5), 'hall', .28)

@sound('space', 'Jets far overhead', 'aircraft seen from a distance')
def jet_far(r, d=3., pan0=-.6, pan1=.6):
    t = tm(d); u = t / d; e = np.sin(np.pi * u) ** 1.1; x = band(r.standard_normal(len(t)), 90, 700) * e + .12 * np.sin(turn(620 - 130 * u)) * e ** 2; a = (pan0 + (pan1 - pan0) * u + 1) * np.pi / 4; return space(np.stack([x * np.cos(a), x * np.sin(a)], 1), 'hall', .25)

def lead(name, o):
    k = LIB[name]['lead']; return o.get(k, LIB[name]['opts'][k]) if k else 0.

def main():
    import soundfile as sf
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'list'
    if cmd == 'render':
        out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); names = sys.argv[3:] or list(LIB)
        for n in names: x = make(n) * db(-20); x *= min(1, .89 / np.abs(x).max()); sf.write(out / f'{LIB[n]["group"]}_{n}.wav', x, SR, subtype='PCM_24')
        print(len(names), 'sounds in', out)
    elif cmd == 'catalogue':
        L = ['# Sound catalogue', '', 'Written by `python engine/sound/sfx.py catalogue`. Every sound is synthesised by [`sfx.py`](sfx.py); source: this repository; licence: original work of MoonEnterprises; cost: 0.', '']
        for g in dict.fromkeys(q['group'] for q in LIB.values()): L += [f'## {g.capitalize()}', '', '| Name | What it is | Use it for | Options (default) |', '|---|---|---|---|'] + [f'| `{n}` | {q["about"]} | {q["use"]} | {", ".join(f"{k}={v}" for k, v in q["opts"].items()) or "none"} |' for n, q in LIB.items() if q['group'] == g] + ['']
        Path(sys.argv[2]).write_text('\n'.join(L)); print(len(LIB), 'sounds listed in', sys.argv[2])
    else:
        for n, q in LIB.items(): print(f"{q['group']:8}{n:14}{q['about']}  [{q['use']}]")

if __name__ == '__main__': main()

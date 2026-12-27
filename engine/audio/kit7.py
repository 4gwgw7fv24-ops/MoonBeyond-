"""Second sound kit: warm instruments, a plucked guitar, a small arranger, and longer realistic effects. All synthesised here with numpy: no samples, no loops, nothing to license.
Load from a score with: exec(open('engine/audio/kit7.py').read())   (cartoon.py has already put its own kit in scope). Generic to every channel; nothing in here belongs to one episode."""
def _pan(x, p): return np.stack([x * np.cos((p + 1) * np.pi / 4), x * np.sin((p + 1) * np.pi / 4)], 1)
def ks(n, d=2.5, bright=.5, pick=.18, damp=.9965):                       # plucked string (Karplus and Strong): a burst of noise going round a loop as long as the string
    fr = note(n); N = int(d * SR); P = SR / fr - .5; L = int(P); fra = P - L; ex = R.uniform(-1, 1, L + 1); ex = f(np.r_[ex, ex, ex], None, 900 + 9000 * bright)[L + 1:2 * L + 2]; k = max(1, int(L * pick)); ex = ex - np.roll(ex, k); y = np.zeros(N + L + 2); y[:L + 1] = ex; hop = L - 1
    for i in range(L + 1, N + L + 1, hop):                                # one trip round the string at a time
        m = min(hop, N + L + 1 - i); a = np.arange(i, i + m); x0 = y[a - L]; x1 = y[a - L - 1]; y[a] = damp * ((1 - fra) * x0 + fra * x1) * (.5 + .5 * .92) + damp * .04 * (x1 + y[np.maximum(a - L - 2, 0)])
    return ed(nrm(y[L + 1:L + 1 + N]), .001, .08)
def body(x): return nrm(x + .7 * f(x, 90, 240) + .35 * f(x, 380, 620))     # what the wooden box adds
def strum(ns, d=2.5, gap=.022, **k): x = np.zeros(int((d + gap * len(ns)) * SR)); [x.__setitem__(slice(int(i * gap * SR), int(i * gap * SR) + int(d * SR)), x[int(i * gap * SR):int(i * gap * SR) + int(d * SR)] + ks(n, d, **k)) for i, n in enumerate(ns)]; return nrm(x)
def ep(n, d=1.4, hard=.5): fr = note(n); t = tm(d); m = hard * 1.5 * np.exp(-t * 5) * np.sin(TAU * fr * t) + .35 * np.exp(-t * 22) * np.sin(TAU * fr * 14 * t); return ed(nrm(np.sin(TAU * fr * t + m) * np.exp(-t * 2.1) + .25 * np.sin(TAU * 2 * fr * t) * np.exp(-t * 4)), .003, .12)     # electric piano
def felt(n, d=2.6): fr = note(n); t = tm(d); return ed(nrm(sum(np.sin(TAU * fr * k * np.sqrt(1 + .0004 * k * k) * t + k) / k ** 1.9 * np.exp(-t * (1.2 + .9 * k)) for k in range(1, 8)) + .05 * f(noise(len(t)), 200, 1400) * np.exp(-t * 60)), .006, .3)     # soft upright piano
def bass(n, d=.5): fr = note(n); t = tm(d); return ed(nrm(np.tanh(1.5 * (np.sin(TAU * fr * t) + .45 * np.sin(TAU * 2 * fr * t) * np.exp(-t * 6) + .2 * np.sin(TAU * 3 * fr * t) * np.exp(-t * 12))) * np.exp(-t * 2.6) + .1 * f(noise(len(t)), 300, 1800) * np.exp(-t * 120)), .003, .06)
def pad(ns, d, a=1., b=1., lo=1500):                                     # slow strings: three detuned saws a note, dark, wide
    t = tm(d); o = []
    for c in (-1, 1): x = sum(sum((2 * ((note(n) * (1 + .0022 * q + .0006 * c) * t + .37 * i + .21 * q) % 1) - 1) for q in (-1, 0, 1)) for i, n in enumerate(ns)); o.append(f(x, None, lo) * (1 + .06 * np.sin(TAU * .31 * t + c)))
    x = np.stack(o, 1); return x / np.abs(x).max() * np.minimum(1, np.minimum(t / a, (t[-1] - t) / b))[:, None]
def kick(): t = tm(.28); return nrm(np.sin(sweep(46 + 95 * np.exp(-t * 34))) * np.exp(-t * 13))
def hat(d=.05): t = tm(d); return nrm(f(noise(len(t)), 7000, 15000) * np.exp(-t * 75))
def brush(): t = tm(.16); return nrm(f(noise(len(t)), 1200, 7000) * np.minimum(1, t / .012) * np.exp(-t * 26))
def groove(M, t0, t1, beat, bars, g=-20, on='bckhs', fade=.05, comp=(0, 1.5, 2.5), arp=None, lead=None, voice=ep):
    """bars = [(bass note, (chord notes)), ...], four beats each, looped until t1. on = layers: b bass, c chords, k kick, h hat, s brush. arp = beats between broken-chord notes. lead = [(beat, note, beats)]. fade = seconds to stop"""
    n = int((t1 - t0 + 3) * SR); x = np.zeros((n, 2))
    def p(w, u, lv, pn=0.):
        i = int(u * SR); w = _pan(w, pn) if w.ndim == 1 else w
        if u < t1 - t0 and i < n: w = w[:n - i]; x[i:i + len(w)] += w * db(lv)
    B4 = 4 * beat; nb = int(np.ceil((t1 - t0) / B4))
    for k in range(nb):
        u, (b, ch) = k * B4, bars[k % len(bars)]
        if 'b' in on: [p(bass(b + j, beat * L), u + q * beat, lv, -.05) for q, j, L, lv in ((0, 0, 1.6, -3), (1.75, 0, .5, -8), (2.5, 7, 1., -5), (3.5, 12, .45, -10))]
        if 'c' in on: [p(voice(q, beat * 1.7), u + c * beat + .006 * i, -11 - (c > 0) * 2, -.35 + .2 * i) for c in comp for i, q in enumerate(ch)]
        if arp: [p(voice(ch[(3 * j) % len(ch)] + 12 * (j % 4 == 3), beat * 2), u + j * arp * beat, -10 - 2 * (j % 2), .45 * np.sin(j * 1.3)) for j in range(int(4 / arp))]
        if 'k' in on: [p(kick(), u + q * beat, -6) for q in (0, 2.5)]
        if 'h' in on: [p(hat(), u + (q + .5) * beat, -21 - 3 * (q % 2), .3) for q in range(4)]
        if 's' in on: [p(brush(), u + q * beat, -14, .15) for q in (1, 3)]
    for q, m, L in lead or []: p(voice(m, max(.5, L * beat)), q * beat, -5, .12)
    t = np.arange(n) / SR; x *= np.clip((t1 - t0 - t[:n]) / fade, 0, 1)[:, None]; M.put(x, t0, g, rev=.16, bus='music')
# --- effects with some life in them: no two alike
def fabric(d=.4, k=1.): t = tm(d); m = np.interp(t, np.linspace(0, d, 9), np.r_[0, R.uniform(.25, 1, 7), 0]); return nrm(f(noise(len(t)), 260 * k, 3200 * k) * m ** 1.5)
def shoe(k=1., soft=0.): t = tm(.2); h = R.uniform(.92, 1.08) * k; return nrm(np.sin(sweep(70 * h + 60 * h * np.exp(-t * 60))) * np.exp(-t * 34) + (1 - soft) * .5 * f(noise(len(t)), 700, 4200) * np.exp(-t * 95) + .22 * f(noise(len(t)), 300, 2400) * np.exp(-((t - .055) / .02) ** 2))
def paper(d=.5): t = tm(d); g = np.zeros(len(t)); [g.__setitem__(slice(i, i + 300), R.uniform(.3, 1)) for i in R.integers(0, max(1, len(t) - 300), int(38 * d))]; return ed(nrm(f(noise(len(t)), 1800, 9000) * (.12 + f(g, None, 160)) * np.sin(np.pi * t / d) ** .7), .01, .05)
def switch(k=1.): x = np.zeros(int(.12 * SR)); a = tick(); x[:len(a)] += a; b = f(tick(), None, 2600 * k); i = int(.045 * SR); x[i:i + len(b)] += .7 * b; return nrm(x)
def hum(d, fr=60, a=.3, b=.3): t = tm(d); return nrm(sum(np.sin(TAU * fr * k * t + k) / k ** 1.4 for k in (1, 2, 3, 5)) + .05 * noise(len(t))) * np.minimum(1, np.minimum(t / a, (t[-1] - t) / b))
def escape(k=1.): t = tm(.09); return nrm(sum(a * np.sin(TAU * q * k * t) * np.exp(-t * e) for q, a, e in ((1900, 1, 130), (3270, .6, 170), (5400, .4, 240))) + .5 * np.sin(TAU * 420 * k * t) * np.exp(-t * 60))
def heart(): x = np.zeros(int(.55 * SR)); t = tm(.2); a = np.sin(sweep(38 + 22 * np.exp(-t * 30))) * np.exp(-t * 17); x[:len(a)] += a; i = int(.21 * SR); x[i:i + len(a)] += .6 * a; return nrm(x)
def exhale(d, up=False): t = tm(d); e = (t / d) ** 1.1 * np.minimum(1, (d - t) / .06) if up else np.minimum(1, t / .05) * (1 - t / d) ** 1.4; return nrm((f(noise(len(t)), 700, 2600) + .5 * f(noise(len(t)), 2600, 6000)) * e)
def bite(): x = np.zeros(int(.35 * SR)); [x.__setitem__(slice(i, i + len(w)), x[i:i + len(w)] + w * R.uniform(.3, 1)) for i in R.integers(0, int(.18 * SR), 9) for w in [f(noise(int(.02 * SR)), 300, 2600) * np.exp(-tm(.02) * 160)]]; return ed(nrm(x), .002, .05)
def skid(d, a, b): return nrm(squeak(d, a, b, 24) + .5 * f(noise(int(d * SR)), 900, 3600)[:int(d * SR)] * np.sin(np.pi * tm(d) / d))
def servo(d=.5, a=180, b=320): t = tm(d); return ed(nrm(f(np.sign(np.sin(sweep(a + (b - a) * np.sin(np.pi * t / d)))), 200, 2400) + .15 * noise(len(t))), .03, .05)

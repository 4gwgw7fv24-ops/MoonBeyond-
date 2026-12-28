"""Listens for what a narration should not contain. A pause that never falls silent is a hum, a breath or half a syllable from the machine: the fault people hear as "a strange noise after the word".
usage: voice.py vo.wav words.json [--max=1]      exit 1 when more than --max pauses never fall silent (0 by default)
Reports, for every word that ends in punctuation: how quiet the gap after it gets (dB under normal speech), how long it is truly silent, and any separate burst of sound inside the gap (a tail).
Also: sentence ends that stop in mid air are not checked here; draw the melody with engine/audio/direct.py's log and look."""
import json, re, sys, numpy as np, soundfile as sf
x, fs = sf.read(sys.argv[1], dtype='float64'); x = x if x.ndim == 1 else x.mean(1); W = json.load(open(sys.argv[2])); lim = next((int(a[6:]) for a in sys.argv if a.startswith('--max=')), 0); n = fs // 100; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(n) / n, 'same')) + 1e-6)[::n]; ref = np.percentile(e[e > -45], 75); bad, tails, tot = [], [], 0
for i, w in enumerate(W[:-1]):
    if not re.search(r'[.,?!]$', w['w']): continue
    a, b = w['s'] + min(.12, (w['e'] - w['s']) * .5), W[i + 1]['s']; q = e[int(a * 100):int((b + .02) * 100)] - ref
    if len(q) < 4 or (w['w'].endswith(',') and b - w['e'] < .09): continue
    tot += 1; dead = q < -45; sil = dead.sum() / 100; late = int((w['e'] + .10 - a) * 100); r = np.flatnonzero(np.diff(np.r_[0, (q[late:-10] > -38).astype(int), 0])).reshape(-1, 2) if len(q) - late > 14 else []; burst = [(round(float(a + (late + p) / 100), 2), round(float(z - p) / 100, 2)) for p, z in r if z - p >= 3 and dead[:late + p].any()]
    if sil < .03: bad.append((round(w['s'], 2), w['w']))
    if burst: tails.append((w['w'], burst))
    print(f"{w['s']:7.2f} {w['w']:16} gap {b - w['e']:5.2f}s  quietest {q.min():6.1f} dB  silent {sil:.2f}s {'<<< NEVER SILENT' if sil < .03 else ''}{'  <<< sound inside the pause at ' + str(burst) if burst else ''}")
print(f'{tot} pauses, {len(bad)} never silent {bad}, {len(tails)} with a separate sound in them {tails}'); sys.exit(len(bad) + len(tails) > lim)

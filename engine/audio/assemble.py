"""Lay the chosen takes of narrate.py on a timeline. usage: assemble.py narration.json takesdir timing.json outdir --asr DIR
timing.json = { "start": .2, "duration": D or null, "tail": seconds after the last word, "plan": [ { "id": thought, "gap": silence before it, "hold": { "word": seconds, "word#2": seconds } } ], "beats": { name: [thought, "word" or "word#2" or "start"/"end", offset] }, "shots": [[beat or seconds, scene]] , "captions": [[beat, y]] }
Holds are added only inside a silence that is already there after that word; a negative hold shortens that silence (from its middle, never below .2 s). Speech is never stretched, squeezed or cut into.
Takes may be 24 kHz (Kokoro) or 48 kHz (import_voice.py). A take that comes with <take>.json (direct.py writes it) brings the exact start and end of every word; only takes without one are timed by the recogniser.
Writes vo.wav (one gain per thought, one gentle chain for the whole film), words.json, lines.json and edit.json (every beat as film time), which picture and sound both read."""
import argparse, difflib, json, os, re, sys, numpy as np, soundfile as sf, sherpa_onnx
from scipy import signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from narrate import finish, trim, FS
a = argparse.ArgumentParser(); a.add_argument('script'); a.add_argument('takes'); a.add_argument('timing'); a.add_argument('out'); a.add_argument('--asr', required=True); a = a.parse_args(); S = {q['id']: q for q in json.load(open(a.script))['thoughts']}; P = json.load(open(a.timing)); d = a.asr
R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d + '/encoder.int8.onnx', decoder=d + '/decoder.int8.onnx', joiner=d + '/joiner.int8.onnx', tokens=d + '/tokens.txt', model_type='nemo_transducer', num_threads=4); n = lambda s: re.sub(r"[^a-z0-9]", '', s.lower().replace('centimetres', 'centimeters').replace('idealised', 'idealized'))
def timed(x, text):   # when each word of the script starts inside this take
    st = R.create_stream(); st.accept_waveform(24000, np.concatenate([np.zeros(2400), x]).astype('float32')); R.decode_stream(st); r = st.result; H = []
    for k, t in zip(r.tokens, r.timestamps):
        if k.startswith((' ', '▁')) or not H: H.append([k.strip(' ▁'), t - .1])
        else: H[-1][0] += k
    ref = text.split(); T = [None] * len(ref); m = difflib.SequenceMatcher(None, [n(w) for w in ref], [n(h[0]) for h in H], autojunk=False)
    for b in m.get_matching_blocks():
        for k in range(b.size): T[b.a + k] = H[b.b + k][1]
    T[0] = max(0, T[0] or 0); T.append(len(x) / 24000)
    for i in range(len(ref)):
        if T[i] is None: j = next(k for k in range(i, len(T)) if T[k] is not None); T[i] = T[i - 1] + (T[j] - T[i - 1]) / (j - i + 1)
    return ref, T, r.text
def find(ref, w): w, _, k = w.partition('#'); k = int(k or 1); hit = [i for i, q in enumerate(ref) if n(q) == n(w)]; assert len(hit) >= k, (w, ref); return hit[k - 1]
def trimmed(x): e = np.convolve(np.abs(x), np.ones(300) / 300, 'same'); return trim(x), max(0, np.where(e > .006)[0][0] - 480) / 24000   # the same cut as trim(), and how much it took off the front
grp = lambda i: re.match(r'[a-z]+\d+', i)[0]   # s1a and s1b belong to the same thought, s1
t = P['start']; parts, W, L, B, ln = [], [], [], {}, 0
for q in P['plan']:
    f_ = f"{a.takes}/{q.get('take', q['id'])}"; x, fs = sf.read(f_ + ('.wav' if os.path.exists(f_ + '.wav') else '.flac'), dtype='float64'); assert fs in (24000, 48000), f_; full = x if fs == 48000 else None; x = x if full is None else signal.resample_poly(x, 1, 2); x, off_ = trimmed(x); g = np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)); x = x * .12 / g; full = None if full is None else np.r_[full, np.zeros(9600)][round(off_ * 48000):][:2 * len(x)] * .12 / g; ref, T, heard = timed(x, S[q['id']]['text']); X = json.load(open(f_ + '.json')) if os.path.exists(f_ + '.json') else None
    if X: assert [n(v['w']) for v in X] == [n(w) for w in ref], q['id']; T = [max(0, v['s'] - off_) for v in X] + [len(x) / 24000]
    t += q.get('gap', 0); off = [0.] * len(ref); cuts = []; e = np.convolve(np.abs(x), np.ones(480) / 480, 'same')
    for w, s in q.get('hold', {}).items():
        i = find(ref, w); lo = int((T[i] + .08) * 24000); hi = min(len(x), int((T[i + 1] + .12) * 24000)); runs = np.flatnonzero(np.diff(np.r_[0, (e[lo:hi] < .012).astype(int), 0])).reshape(-1, 2); r = max(runs, key=lambda z: z[1] - z[0]) if len(runs) else None; assert r is not None and r[1] - r[0] > 360, ('no silence after', w, q['id']); c = lo + int(r[0] + (.6 if s > 0 else .5) * (r[1] - r[0])); assert s > 0 or (r[1] - r[0]) / 24000 + s >= .2, ('would leave less than .2 s after', w); print(f"      hold after {w}: {s} s, inside a pause of {(r[1] - r[0]) / 24:.0f} ms"); cuts.append((c, s))
    cuts.sort()
    def cut(x, m=1):   # m = 2: the same edit on a 48 kHz recording, which then keeps its full quality
        y, p = [], 0
        for c, s in cuts: h = int(max(0, -s) * 12000); f = np.ones(m * (c - h - p)); k = min(144 * m, len(f)); f[-k:] = np.linspace(1, 0, k); f[:k] *= np.linspace(0, 1, k) if p else 1; y += [x[m * p:m * (c - h)] * f, np.zeros(m * int(max(0, s) * 24000))]; p = c + h
        return np.concatenate(y + [x[m * p:]])
    y = cut(x); sh = lambda s: s + sum(v for c, v in cuts if s * 24000 > c - 3000); parts.append((t, y if full is None else cut(full, 2), full is not None)); ts = [t + sh(v) for v in T]
    e2 = np.convolve(np.abs(y), np.ones(480) / 480, 'same')
    for i, w in enumerate(ref):
        en = ts[i + 1]
        if X: en = X[i]['e'] - off_; en = t + en + sum(v for c, v in cuts if en * 24000 > c)
        elif re.search(r'[.,?!]$', w): k0, k1 = int((ts[i] - t + .1) * 24000), int((ts[i + 1] - t) * 24000); z = np.flatnonzero(e2[k0:k1] > .012); en = t + (k0 + (z[-1] if len(z) else 0)) / 24000 + .02   # the last sound of the word, not the start of the next one
        W.append(dict(w=w, s=round(ts[i], 3), e=round(en, 3), line=ln, th=grp(q['id'])))
        if re.search(r'[.?!]$', w): j = [k for k in W if k['line'] == ln]; L.append(dict(t=j[0]['s'], end=j[-1]['e'], text=' '.join(k['w'] for k in j), th=grp(q['id']))); ln += 1
    g_ = grp(q['id']); B[q['id']] = t; B.setdefault(g_, t); t += len(y) / 24000; B[g_ + '.end'] = W[-1]['e']; print(f"{q['id']:4} {B[q['id']]:7.2f} - {t:7.2f}  {len(x) / 24000:5.2f}s spoken  {len(ref) / (len(x) / 24000):.2f} w/s  heard: {heard}")
D = P.get('duration') or round((t + P['tail']) * 30) / 30; m = np.zeros(int(D * FS) + FS)
for s, y, hq in parts: z = y if hq else signal.resample_poly(y, 2, 1); i = int(s * FS); m[i:i + len(z)] += z
os.makedirs(a.out, exist_ok=True); sf.write(a.out + '/vo.wav', finish(m)[:int(D * FS)], FS, subtype='PCM_24'); json.dump(W, open(a.out + '/words.json', 'w'), indent=0); json.dump(dict(voice='am_fenrir', duration=D, lines=L), open(a.out + '/lines.json', 'w'), indent=1)
for k, (th, w, o) in P.get('beats', {}).items(): j = [q for q in W if q['th'] == th]; B[k] = B[th] + o if w == 'start' else j[-1]['e'] + o if w == 'end' else j[find([q['w'] for q in j], w.rstrip('>'))]['e' if w.endswith('>') else 's'] + o
val = lambda v: B[v] if isinstance(v, str) else v; json.dump(dict(duration=D, b={k: round(v, 3) for k, v in B.items()}, shots=[[round(val(q[0]) * 30) / 30, *q[1:]] for q in P.get('shots', [])], captions=[[val(q[0]), q[1]] for q in P.get('captions', [[0, 1540]])]), open(os.path.dirname(a.timing) + '/edit.json', 'w'), indent=1); print('duration', D)

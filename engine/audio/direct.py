"""Directed narration: the free voice is told how to say a line, word by word. Needs the two models written by open_voice.py.
usage: direct.py narration.json outdir --model OPEN.onnx --kokoro DIR --asr DIR [--mos DIR] [--only id,id] [--jobs 4]      (3 GB of memory a job)
narration.json = { "voice", "row": 170, "hz": middle pitch, "mix": { other voice: share }, "thoughts": [ { "id", "text": what the captions show, "say": the directed line, "hz", "mix", "accept": [..] } ] }
Writes id.wav, id.json (the exact start and end of every word, good to 20 ms: captions and picture use these, no guessing by a recogniser) and directed.json (what a recogniser heard, naturalness score, silence inside every pause).
The directed line is the text with marks between the words:
  {1.05}        from here on, sounds last 1.05 times as long            {+1} {-1} {0}   from here on, higher or lower by so many semitones. {0} is the normal register
  {r.85}        from here on, the melody moves less (1 = as planned)    *word*  the word the sentence is about    **word**  more so    _word_  a word nobody would stress
  |.5           a pause of .5 s after the word before it: real silence, made in the same breath, so nothing is cut or joined
  v  v2         the word before it lands on the floor of the voice, or 2 semitones above it (a full stop)
  ^4            it rises by 4 semitones (a real question)               ~1      it stays in the air, 1 semitone above the middle (more is coming)
  Marks after a word come in this order: word, ending, pause.
"mix" changes HOW he says it, never who he is: a style is 256 numbers, the first 128 are the sound of the voice and the last 128 plan rhythm and melody, and only the last 128 are mixed.
How it works: the model plans a length, a pitch and a loudness for every sound. We scale the lengths (the rounding error is carried along), let it plan the melody again for the new timing, draw our own endings and stresses into that melody, and only then is sound made. Recorded sound is never stretched, squeezed, gated or shifted.
Three faults of the V9 tool that this one does not have: a pause was made by stretching the full stop, and the voice hummed through it (now a pause has no pitch and no loudness); stressed words got two pitches at once (see open_voice.py); a sentence ending could stop in mid air (now it slows down and lands)."""
import argparse, json, os, re, sys, numpy as np, soundfile as sf
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import narrate as N; FR = .025
PUN = ' .,?!…;:—"'; VOW = set('AIOWYaeiouæɑɒɔəɚɛɜɪʊʌᵊᵻɐ'); STOP = set('ptkbdɡʔɾʤʧ'); FLOOR = -9.2; LEAD = .048      # LEAD: the model is this much ahead of its own plan (measured on 69 words after a pause: .043 to .052)
LEN, LIFT, PUSH = {1: 1.10, 2: 1.20}, {1: 1.3, 2: 2.2}, {1: .25, 2: .45}      # how much a stressed word is held, lifted (semitones) and leaned on
def sess(p):
    import onnxruntime as o; q = o.SessionOptions(); q.intra_op_num_threads = 1; q.log_severity_level = 3; q.enable_cpu_mem_arena = False; q.enable_mem_pattern = False; return o.InferenceSession(p, q, providers=['CPUExecutionProvider'])
def boot(model, K, P, MOS): global PLAN, SE; N.boot(K, P, MOS, model); SE = N.SE = sess(model); PLAN = sess(model.replace('.onnx', '.plan.onnx'))
def parse(say):   # -> plain text and one direction per word
    out, pace, reg, rng = [], 1., 0., 1.
    for q in say.split():
        if m := re.fullmatch(r'\{([+-][\d.]+|0)\}', q): reg = float(m[1])
        elif m := re.fullmatch(r'\{r([\d.]+)\}', q): rng = float(m[1])
        elif m := re.fullmatch(r'\{([\d.]+)\}', q): pace = float(m[1]); assert .6 < pace < 1.6, ('pace', q)
        elif m := re.fullmatch(r'\|([\d.]+)', q): out[-1]['pause'] = float(m[1])
        elif m := re.fullmatch(r'([\^v~])([\d.]*)', q): out[-1]['end'] = (m[1], float(m[2]) if m[2] else None)
        else: s = 2 if '**' in q else 1 if '*' in q else -1 if re.match(r'_.*_', q) else 0; out.append(dict(w=re.sub(r'[*_]', '', q), s=s, pace=pace, reg=reg, rng=rng))
    return ' '.join(d['w'] for d in out), out
def sounds(text):   # every sound, and the word it belongs to
    ids, own, ph, w = [], [], [], 0
    for t in N.G2(text)[1]:
        for c in (t.phonemes or ''):
            if c in N.TOK: ids.append(N.TOK[c]); own.append(w); ph.append(c)
        if t.whitespace: ids.append(N.TOK[' ']); own.append(w); ph.append(' '); w += 1
    return ids, np.array(own), ph, w
def style(voice, row, mix):
    V = lambda n: N.VO[N.NAMES.index(n)][row]; st = V(voice)[None].copy(); own = st[0, 128:].copy()
    for n, k in (mix or {}).items(): st[0, 128:] += k * (V(n)[128:] - own)
    return st
def speak(say, voice='am_fenrir', row=170, mix=None, hz=0., low=84.):
    text, D = parse(say); ids, own, ph, w = sounds(text); assert w + 1 == len(D), (w + 1, len(D), text); st = style(voice, row, mix); tok = np.array([[0, *ids, 0]], 'int64'); A = lambda q: q.astype('float32')
    plan = lambda sp, o=None: PLAN.run(o, dict(tokens=tok, style=st, speed=A(sp))); snd = lambda i: [j for j in np.flatnonzero(own == i) if ph[j] not in PUN]; end = lambda i: [j for j in np.flatnonzero(own == i) if ph[j] in PUN]
    raw = plan(np.ones(1), ['/ReduceSum_output_0'])[0].reshape(-1); goal = raw.copy(); Q = []; lean = np.zeros(len(ids), bool)
    for i, d in enumerate(D):   # 1. lengths
        L, E = snd(i), end(i); k = np.full(len(L), d['pace'] * (.88 if d['s'] < 0 else 1)); ac = next((n for n, j in enumerate(L) if ph[j] == 'ˈ'), next((n for n, j in enumerate(L) if ph[j] in VOW), 0))
        if d['s'] > 0:
            for n in range(ac, len(L)): k[n] *= LEN[d['s']] if n <= ac + 1 else 1.03
            lean[[L[n] for n in range(ac, min(len(L), ac + 3))]] = True
        for n, j in enumerate(L): goal[j + 1] = raw[j + 1] * k[n]
        if d.get('pause') is not None or i == len(D) - 1:   # people slow down into a stop: the last vowel is held, the last sound only dies away
            lv = max((n for n, j in enumerate(L) if ph[j] in VOW), default=0); tail = [L[n] + 1 for n in range(max(0, lv - 1), len(L) - 1)] or [L[0] + 1]; goal[tail] *= np.clip((.26 if (d.get('pause') or 1) >= .3 else .19) / FR / goal[tail].sum(), 1, 1.6); goal[L[-1] + 1] = min(goal[L[-1] + 1], 2 if ph[L[-1]] in STOP else 3)
        if d.get('pause') is not None and E:
            dot, sp = [j for j in E if ph[j] != ' '], [j for j in E if ph[j] == ' ']; goal[[j + 1 for j in sp]] = 3; rem = max(2, d['pause'] / FR - 1)
            if dot: goal[[j + 1 for j in dot]] = rem / len(dot); Q.append((dot[0], sp[-1] if sp else dot[-1]))
            else: goal[[j + 1 for j in sp]] = rem + 3; Q.append((sp[0], sp[-1]))
        elif E: goal[[j + 1 for j in E]] = raw[[j + 1 for j in E]] * d['pace']
    if z := end(len(D) - 1): goal[[j + 1 for j in z]] = np.minimum(goal[[j + 1 for j in z]], 8); goal[len(ids) + 1] = 4
    want, c = np.zeros(len(goal)), 0.
    for j, g in enumerate(goal): want[j] = max(1, round(g + c)); c = np.clip(c + g - want[j], -1, 1)
    speed = raw / want; f0, en, dur, _ = [q.reshape(-1) for q in plan(speed)]; T = np.r_[0, np.cumsum(np.maximum(1, np.round(dur)))].astype(int) * 2; n_ = len(f0); x = np.arange(n_)      # 2. the melody the model wants for this timing
    med = np.median(f0[f0 > 60]); gain = (hz or med) / med; f0 = f0 * gain; med = hz or med; cur0 = np.where(f0 > 50, 12 * np.log2(np.maximum(f0, 1) / med), 0); mul, add, hush = np.zeros(n_), np.zeros(n_), np.zeros(n_)
    for i, d in enumerate(D):   # 3. register, stress
        J, L = np.flatnonzero(own == i), snd(i); a0, b0 = T[J[0] + 1], T[J[-1] + 2]; mul[a0:b0] += d['reg'] + (d['rng'] - 1) * cur0[a0:b0]
        if d['s'] > 0: S_ = [j for j in L if lean[j]]; m0, r = (T[S_[0] + 1] + T[S_[-1] + 2]) / 2, (T[L[-1] + 2] - T[L[0] + 1]) / 2 + 6; b = .5 + .5 * np.cos(np.pi * np.clip((x - m0) / r, -1, 1)); mul += LIFT[d['s']] * b; add += PUSH[d['s']] * b
        elif d['s'] < 0: mul[a0:b0] -= .4; add[a0:b0] -= .2
    base = 12 * np.log2(low / med)
    for i, d in enumerate(D):   # 4. endings
        if 'end' not in d: continue
        kind, amt = d['end']; L = snd(i); A_ = [j for j in L if ph[j] == 'ˈ'] or [j for j in L if ph[j] in VOW][:1]; e0, e1 = T[A_[-1] + 1], T[L[-1] + 1] + 2; u = np.clip((x - e0) / max(1, e1 - e0), 0, 1); c0 = cur0 + mul; seg = slice(e0, min(n_, e1 + 3)); top = np.median(c0[e0:e0 + 6])
        if kind == 'v': line = np.minimum(c0, top + (base + (amt or 0) - top) * u ** 1.25); mul[seg] += (line - c0)[seg] * np.clip(u * 5, 0, 1)[seg]
        elif kind == '~': mul[seg] += (top + ((amt or 0) - top) * u - c0)[seg] * np.clip(u * 4, 0, 1)[seg]
        else: mul[seg] += (np.clip(top, -5, 2) - 1.2 * np.sin(np.pi * u) + (amt or 4) * u ** 1.6 - c0)[seg] * np.clip(u * 4, 0, 1)[seg]
    k = np.hanning(9); mul = np.convolve(np.pad(mul, 4, 'edge'), k / k.sum(), 'valid'); over = lambda j: T[j + 1] + (1 if ph[j] in STOP else 3)      # where the last sound of a word is over
    for a, b in Q: q0, q1 = over(max(j for j in range(a) if ph[j] not in PUN)), T[b + 2] - 5; hush = np.maximum(hush, np.clip((x - q0 + 1) / 9, 0, 1) * np.clip((q1 + 3 - x) / 4, 0, 1))      # 5. pauses: the voice is told to stop, not to wait
    hush = np.maximum(hush, np.clip((x - over(max(j for j in range(len(ph)) if ph[j] not in PUN)) + 1) / 9, 0, 1)); hush = hush * hush * (3 - 2 * hush); e2 = en + add; e2 = e2 + (np.minimum(e2, FLOOR) - e2) * hush; f2 = gain * 2 ** (mul / 12) * (hush < .6)
    y = SE.run(['audio'], dict(tokens=tok, style=st, speed=A(speed), f0_mul=A(f2)[None], en_add=A(e2 - en)[None]))[0].reshape(-1); TT = T / 2 * FR
    return y, [(d['w'], float(TT[snd(i)[0] + 1]), float(TT[snd(i)[-1] + 2])) for i, d in enumerate(D)], [(TT[a + 1], TT[b + 2]) for a, b in Q]
def release(y, words):   # trims the file and nothing else: no gate, no processing of the words. -> sound, words, seconds cut from the front
    a, b = max(0, int((words[0][1] - .12) * 24000)), min(len(y), int((words[-1][2] + .22) * 24000)); y = y[a:b].copy(); y[:240] *= np.linspace(0, 1, 240); f = 1440; y[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2; o = a / 24000; return y, [dict(w=w, s=round(max(0, s - o - LEAD), 3), e=round(e - o, 3)) for w, s, e in words], o
def job(q):
    th, S = q; g = lambda k, d=None: th.get(k, S.get(k, d)); y, words, P = speak(th['say'], S['voice'], g('row', 170), g('mix'), g('hz', 0.)); y, words, o = release(y, words); hd = N.heard(y, 24000); e = 20 * np.log10(np.sqrt(np.convolve(y ** 2, np.ones(240) / 240, 'same')) + 1e-6)
    return th['id'], y, words, dict(ok=N.norm(hd) in {N.norm(t) for t in [th['text'], *th.get('accept', [])]}, heard=hd, mos=N.mos(y), sec=round(len(y) / 24000, 2), silence=[round(float((e[int((a - o) * 24000):int((b - o) * 24000)] < -60).mean() * (b - a)), 2) for a, b in P])
def main():
    a = argparse.ArgumentParser(); [a.add_argument(k) for k in ('script', 'out')]; [a.add_argument('--' + k, default='') for k in ('model', 'kokoro', 'asr', 'mos', 'only')]; a.add_argument('--jobs', type=int, default=4); a = a.parse_args(); S = json.load(open(a.script)); os.makedirs(a.out, exist_ok=True); log = a.out + '/directed.json'; D = json.load(open(log)) if os.path.exists(log) else {}
    J = [(t, S) for t in S['thoughts'] if 'say' in t and (not a.only or t['id'] in a.only.split(','))]
    with ProcessPoolExecutor(min(a.jobs, len(J)), initializer=boot, initargs=(a.model, a.kokoro, a.asr, a.mos)) as ex:
        for k, y, words, r in ex.map(job, J): D[k] = r; sf.write(f'{a.out}/{k}.wav', y, 24000, subtype='FLOAT'); json.dump(words, open(f'{a.out}/{k}.json', 'w')); print(f"{k:5} {'ok ' if r['ok'] else 'BAD'} {r['sec']:5.2f}s natural {r['mos']} silence in pauses {r['silence']} | {r['heard']}", flush=True)
    json.dump(D, open(log, 'w'), indent=0)
if __name__ == '__main__': main()

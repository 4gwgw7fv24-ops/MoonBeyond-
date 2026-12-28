"""Directed narration. narrate.py asks the voice for a passage and picks a take; this tells it how to say it, word by word. Needs the model written by open_voice.py.
usage: direct.py script.json outdir --model kokoro_open.onnx --kokoro DIR --asr DIR [--mos DIR] [--only id,id] [--jobs 4]
script.json = { "voice", "rows": [330], "thoughts": [ { "id", "text": what the captions show, "say": the directed line, "rows", "range": 1.1 (pitch movement, 1 = as planned), "accept": [..] } ] }
The directed line is the text with marks between the words:
  {1.15}      from here on, sounds last 1.15 times as long. Pace belongs to a sentence, not to a film
  {+1} {-1}   from here on, one semitone higher or lower. {+0} goes back
  *word*      the word the sentence is about: its stressed vowel is held and lifted.   **word**  more so
  _word_      a word nobody would stress: shorter, a little lower
  |.3         a pause of .3 s after the word before it, made by the voice in the same breath, so nothing is cut or joined
  ^2  v2      the word before it glides 2 semitones up or down at its end (a real question; a landing)
How it works: the model plans a length for every sound; we scale that plan (error is carried over so nothing is lost to rounding), let the model re-plan its melody for the new timing, add the directed movement to that melody, and only then is any sound made. Recorded sound is never stretched, squeezed or shifted."""
import argparse, json, os, re, sys, numpy as np, soundfile as sf
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import narrate as N; FR = .025
VOW = set('AIOWYaeiouæɑɒɔəɚɛɜɪʊʌᵊᵻɐ')
def boot(model, K, P, MOS):
    global SE; N.boot(K, P, MOS, model); SE = N.SE
def parse(say):   # -> plain text and one direction per word
    out, pace, reg = [], 1., 0.
    for q in say.split():
        if m := re.fullmatch(r'\{([+-][\d.]+)\}', q): reg = float(m[1])
        elif m := re.fullmatch(r'\{([\d.]+)\}', q): pace = float(m[1])
        elif m := re.fullmatch(r'\|([\d.]+)', q): out[-1]['pause'] = float(m[1])
        elif m := re.fullmatch(r'([\^v])([\d.]+)', q): out[-1]['glide'] = float(m[2]) * (1 if m[1] == '^' else -1)
        else: s = 2 if '**' in q else 1 if '*' in q else -1 if re.match(r'_.*_', q) else 0; out.append(dict(w=re.sub(r'[*_]', '', q), s=s, pace=pace, reg=reg))
    return ' '.join(d['w'] for d in out), out
def speak(say, voice, row, rng=1., tempo=1., rest=1.):
    text, D = parse(say); _, tk = N.G2(text); ids, own, ph, w = [], [], [], 0      # own = which word each sound belongs to
    for t in tk:
        for c in (t.phonemes or ''):
            if c in N.TOK: ids.append(N.TOK[c]); own.append(w); ph.append(c)
        if t.whitespace: ids.append(N.TOK[' ']); own.append(w); ph.append(' '); w += 1
    assert w + 1 == len(D), (w + 1, len(D), text); own = np.array(own); st = N.VO[N.NAMES.index(voice)][row][None].copy(); tok = np.array([[0, *ids, 0]], 'int64'); one = np.ones((1, 1), 'float32')
    O_ = [q.name for q in SE.get_outputs()]; run = lambda sp, f, o=None: SE.run(o, dict(tokens=tok, style=st, speed=sp.astype('float32'), f0_mul=f.astype('float32')))
    raw = run(np.ones(1), one, O_[3:])[0].reshape(-1)          # only the plan is computed here, no sound: this pass is nearly free
    goal = raw.copy(); stressed = np.zeros(len(ids), bool)
    for i, d in enumerate(D):
        J = np.flatnonzero(own == i); L = [j for j in J if ph[j] not in ' .,?!…;:—"']; end = [j for j in J if j not in L]; k = np.full(len(L), d['pace'] * tempo * (.86 if d['s'] < 0 else 1))
        ac = next((n for n, j in enumerate(L) if ph[j] == 'ˈ'), next((n for n, j in enumerate(L) if ph[j] in VOW), 0))
        if d['s'] > 0:
            for n in range(ac, len(L)): k[n] *= {1: 1.18, 2: 1.34}[d['s']] if n <= ac + 2 else 1.05
            stressed[[L[n] for n in range(ac, min(len(L), ac + 3))]] = True
        if d.get('pause') and len(L) > 2: k[-3:] *= 1.1                                        # people slow down into a pause
        for n, j in enumerate(L): goal[j + 1] = raw[j + 1] * k[n]
        if d.get('pause') is not None and end: q = raw[[j + 1 for j in end]]; goal[[j + 1 for j in end]] = np.maximum(1, q / q.sum() * d['pause'] * rest / FR)
        elif end: goal[[j + 1 for j in end]] = raw[[j + 1 for j in end]] * d['pace'] * tempo
    want, c = np.zeros(len(goal)), 0.
    for j, g in enumerate(goal): want[j] = max(1, round(g + c)); c = np.clip(c + g - want[j], -1, 1)
    sp = raw / want; dur, f0 = run(sp, one, O_[1:3]); f0 = f0.reshape(-1); T = np.r_[0, np.cumsum(dur)] * 2; mul = np.zeros(len(f0)); v = f0 > 60; med = np.median(f0[v]); mul[v] += (rng - 1) * 12 * np.log2(f0[v] / med)
    for i, d in enumerate(D):
        J = np.flatnonzero(own == i); a0, b0 = T[J[0] + 1], T[J[-1] + 2]; mul[a0:b0] += d['reg']; L = [j for j in J if ph[j] not in ' .,?!…;:—"']
        if d['s'] > 0: S_ = [j for j in L if stressed[j]]; m0, r = (T[S_[0] + 1] + T[S_[-1] + 2]) / 2, (T[L[-1] + 2] - T[L[0] + 1]) / 2 + 6; x = np.clip((np.arange(len(mul)) - m0) / r, -1, 1); mul += {1: 2.4, 2: 3.7}[d['s']] * (.5 + .5 * np.cos(np.pi * x))
        elif d['s'] < 0: mul[a0:b0] -= .5
        if d.get('glide', 0) > 0:   # a question: from the stressed vowel the line climbs, whatever the plan did
            A_ = [j for j in L if ph[j] == 'ˈ'] or L[:1]; e0, e1 = T[A_[0] + 1], T[L[-1] + 2]; cur = 12 * np.log2(np.maximum(f0, 60) / med) + mul; base = np.median(cur[e0:e0 + 6][v[e0:e0 + 6]]) if v[e0:e0 + 6].any() else 0; base = np.clip(base, -4, 3); u = np.linspace(0, 1, e1 - e0); mul[e0:e1] += (base - .6 * np.sin(np.pi * u) + d['glide'] * u ** 1.5 - cur[e0:e1]) * np.clip(u / .25, 0, 1)
        elif d.get('glide'): e0, e1 = T[L[0] + 1], T[L[-1] + 2]; u = np.clip((np.arange(len(mul)) - e0) / max(1, e1 - e0), 0, 1); mul[:e1 + 4] += (d['glide'] * u ** 1.6)[:e1 + 4] * (np.arange(len(mul)) >= e0)[:e1 + 4]
    k = np.hanning(9); mul = np.convolve(np.pad(mul, 4, 'edge'), k / k.sum(), 'valid'); a, dur, f0, _ = run(sp, (2 ** (mul / 12))[None]); T = np.r_[0, np.cumsum(dur)] * FR; words = [(d['w'], round(float(T[np.flatnonzero(own == i)[0] + 1]), 3), round(float(T[[j for j in np.flatnonzero(own == i) if ph[j] not in ' .,?!…;:—"'][-1] + 2]), 3)) for i, d in enumerate(D)]
    return a.reshape(-1), words, f0.reshape(-1)
def release(x, words):   # the last sound dies away; whatever the model breathes out after it is not part of the line
    e = int(words[-1][2] * 24000); y = x[:min(len(x), e + int(.22 * 24000))].copy(); k = len(y) - e; y[e:] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2 if k > 0 else 1; n = np.convolve(np.abs(y), np.ones(240) / 240, 'same')
    g = np.clip((n / .006), 0, 1) ** 1.5; g = np.convolve(g, np.ones(480) / 480, 'same'); return y * np.maximum(g, .12)   # a gentle expander: breath noise inside pauses drops, consonants stay
def job(q):
    global TEMPO, REST; th, voice, row, TEMPO, REST = q; x, words, f0 = speak(th['say'], voice, row, th.get('range', 1.), th.get('tempo', TEMPO), th.get('rest', REST)); y = release(x, words); hd = N.heard(y, 24000); plain = parse(th['say'])[0]; ok = N.norm(hd) in {N.norm(t) for t in [th['text'], plain, *th.get('accept', [])]}; n = len(th['text'].split()); t0, t1 = words[0][1], words[-1][2]
    return dict(id=th['id'], row=row, ok=ok, heard=hd, mos=N.mos(y), wpm=round(n / (t1 - t0) * 60), sec=round(t1 - t0, 2), words=words), y
def main():
    a = argparse.ArgumentParser(); [a.add_argument(k) for k in ('script', 'out')]; [a.add_argument('--' + k, default='') for k in ('model', 'kokoro', 'asr', 'mos', 'only')]; a.add_argument('--jobs', type=int, default=4); a = a.parse_args(); S = json.load(open(a.script)); os.makedirs(a.out, exist_ok=True)
    J = [(t, S['voice'], r, S.get('tempo', 1.), S.get('rest', 1.)) for t in S['thoughts'] if not a.only or t['id'] in a.only.split(',') for r in t.get('rows', S['rows'])]; log = a.out + '/directed.json'; D = json.load(open(log)) if os.path.exists(log) else {}
    with ProcessPoolExecutor(a.jobs, initializer=boot, initargs=(a.model, a.kokoro, a.asr, a.mos)) as ex:
        for r, y in ex.map(job, J, chunksize=1): k = f"{r['id']}__{r['row']}"; D[k] = r; sf.write(f'{a.out}/{k}.wav', y, 24000, subtype='FLOAT'); print(f"{k:10} {'ok ' if r['ok'] else 'BAD'} {r['wpm']:4} wpm {r['sec']:5.2f}s mos {r['mos']} | {r['heard']}", flush=True)
    json.dump(D, open(log, 'w'), indent=0)
if __name__ == '__main__': main()

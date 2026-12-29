"""Word times for a finished voice recording, from any source (for example an approved ElevenLabs take). Nothing is generated and the recording is not changed.

usage: python align.py voice.(wav|m4a|mp3) script.txt words.json --asr DIR
script.txt   the exact words, one caption phrase per line. A blank line starts a new thought. *stars* mark the words the caption shows in the accent colour.
words.json   [{w, s, e, line, th, hot}]  s and e in seconds. The spoken start is moved onto the instant the sound rises after a pause.
Speech recogniser: NVIDIA Parakeet TDT 0.6b v2 (CC BY 4.0) in sherpa-onnx (Apache-2.0), local and free."""
import sys, os, json, re, subprocess, difflib, numpy as np
FS = 16000


def load(p):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(FS), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32)


def level(x, hop=160, win=320):
    c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2])); i = np.arange(0, len(x) - win, hop)
    return 10 * np.log10((c[i + win] - c[i]) / win + 1e-12)          # dB, one value every 10 ms


def hear(x, d):
    import sherpa_onnx
    R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d + '/encoder.int8.onnx', decoder=d + '/decoder.int8.onnx', joiner=d + '/joiner.int8.onnx', tokens=d + '/tokens.txt', model_type='nemo_transducer', num_threads=4)
    q = level(x) < -45; mid, i = [], 0
    while i < len(q):
        j = i
        while j < len(q) and q[j]: j += 1
        if j - i > 25: mid.append((i + j) // 2 * 160)
        i = max(j, i + 1)
    cuts, a, out = [0] + mid + [len(x)], 0, []
    for k in range(1, len(cuts)):                                    # pieces of up to about 14 s, cut only inside silence
        if k < len(cuts) - 1 and cuts[k + 1] - cuts[a] < 14 * FS: continue
        s = R.create_stream(); pad = np.zeros(FS // 4, np.float32); s.accept_waveform(FS, np.concatenate([pad, x[cuts[a]:cuts[k]], pad])); R.decode_stream(s)
        for w, t in zip(s.result.tokens, s.result.timestamps):
            t += cuts[a] / FS - .25
            if w[0] in ' \u2581' or not out: out.append([w.strip(' \u2581'), t, t])
            else: out[-1][0] += w; out[-1][2] = t
        a = k
    return out


norm = lambda w: re.sub(r"[^a-z0-9']", '', w.lower().replace('\u2019', "'")).replace('centimetre', 'centimeter').replace('idealise', 'idealize')


def script(p):
    W, th, blank = [], 0, False
    for i, l in enumerate(open(p, encoding='utf-8').read().splitlines()):
        if not l.strip(): blank = True; continue
        if blank and W: th += 1
        blank = False; hot = False
        for w in l.split():
            if w.startswith('*'): hot = True
            W.append(dict(w=w.replace('*', ''), line=i, th=f's{th + 1}', hot=hot))
            if '*' in w.lstrip('*'): hot = False
    return W


def main():
    a = sys.argv; x = load(a[1]); W = script(a[2]); H = hear(x, a[a.index('--asr') + 1]); L = level(x)
    A, B = [norm(w['w']) for w in W], [norm(h[0]) for h in H]; bad = []
    for tag, i0, i1, j0, j1 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == 'equal':
            for i, j in zip(range(i0, i1), range(j0, j1)): W[i]['s'], W[i]['t'] = H[j][1], H[j][2]
        else:                                                         # numbers are written short and spoken long; anything else is a difference to look at
            if not (i1 > i0 and j1 > j0 and all(re.search(r'\d', q) for q in A[i0:i1])): bad.append((' '.join(q['w'] for q in W[i0:i1]), ' '.join(h[0] for h in H[j0:j1])))
            n = max(1, i1 - i0); t0 = H[j0][1] if j0 < len(H) else H[-1][2]; t1 = H[j1][1] if j1 < len(H) else len(x) / FS
            if i1 > i0 and j1 - j0 > 0: t1 = H[j1 - 1][2] + .1
            for k, i in enumerate(range(i0, i1)): W[i]['s'], W[i]['t'] = t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n
    raw = [w['s'] for w in W] + [len(x) / FS]
    for i, w in enumerate(W):                                         # onto the sound itself, but never over a neighbouring word
        a0 = int(max(w['s'] - .16, W[i - 1]['s'] + .08 if i else 0) * 100); z = L[max(0, a0):int(min(w['s'] + .22, raw[i + 1] - .06) * 100)]; q = np.where(z < -42)[0]
        if len(q) and (z[q[-1]:] > -42).any(): w['s'] = (max(0, a0) + q[-1] + 1) / 100
    for i, w in enumerate(W):
        n = W[i + 1]['s'] if i + 1 < len(W) else len(x) / FS; k = int(max(w['s'] + .08, w.pop('t')) * 100); e = min(int(n * 100), len(L))
        while k < e and L[k] > -42: k += 1
        w['e'] = round(min(n, k / 100), 3)
    for w in W: w['s'] = round(w['s'], 3)
    json.dump(W, open(a[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for i in range(1, len(W)): assert W[i]['s'] > W[i - 1]['s'], (W[i - 1], W[i])
    print(f"{len(W)} words, {len(x) / FS:.2f} s, voice from {W[0]['s']:.2f} to {W[-1]['e']:.2f}"); print('differences to check:', bad or 'none')


if __name__ == '__main__': main()

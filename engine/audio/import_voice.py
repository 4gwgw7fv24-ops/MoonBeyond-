"""Bring finished recordings from anywhere (ElevenLabs, a person, another voice tool) into the timeline. No key, no network: it only reads files.
usage: import_voice.py FOLDER narration.json TAKESDIR --asr DIR [--only s1a,s1b]
FOLDER holds one file for each thought, named after it: s1a.wav, s1b.mp3 ... (any format, rate or number of channels). Writes TAKESDIR/<id>.flac (48 kHz, mono, untouched except for the silence at both ends) and <id>.json with the start and end of every word.
Then run assemble.py as usual. It stops when a word was not said, so a wrong take cannot reach the film unnoticed."""
import argparse, difflib, glob, json, os, re, subprocess, sys, numpy as np, soundfile as sf, sherpa_onnx
from scipy import signal
a = argparse.ArgumentParser(); a.add_argument('folder'); a.add_argument('script'); a.add_argument('out'); a.add_argument('--asr', required=True); a.add_argument('--only', default=''); a = a.parse_args(); os.makedirs(a.out, exist_ok=True); FS, d, bad = 48000, a.asr, 0
R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d + '/encoder.int8.onnx', decoder=d + '/decoder.int8.onnx', joiner=d + '/joiner.int8.onnx', tokens=d + '/tokens.txt', model_type='nemo_transducer', num_threads=2); n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower()); NUM = set('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion point half percent'.split())
os.dup2(os.open(os.devnull, os.O_WRONLY), 2)      # the recogniser writes a note for every file
for q in json.load(open(a.script))['thoughts']:
    if a.only and q['id'] not in a.only.split(','): continue
    hit = [f for f in sorted(glob.glob(os.path.join(a.folder, q['id'] + '.*'))) if not f.endswith('.json')]
    if not hit: print(f"{q['id']:5} MISSING"); bad += 1; continue
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', hit[0], '-ac', '1', '-ar', str(FS), '-f', 'f64le', '-'], capture_output=True, check=True).stdout, 'float64'); peak = np.abs(x).max(); g = .12 / np.sqrt(np.mean(x[np.abs(x) > .1 * peak] ** 2)); e = np.convolve(np.abs(x * g), np.ones(600) / 600, 'same'); on = np.flatnonzero(e > .006); x = x[max(0, on[0] - 960):on[-1] + 2880]; v = signal.resample_poly(x * g, 1, 2); e = np.convolve(np.abs(v), np.ones(480) / 480, 'same')
    s = R.create_stream(); s.accept_waveform(24000, np.concatenate([np.zeros(2400), v]).astype('float32')); R.decode_stream(s); r, H = s.result, []
    for k, t in zip(r.tokens, r.timestamps):
        if k.startswith((' ', '▁')) or not H: H.append([k.strip(' ▁'), t - .1])
        else: H[-1][0] += k
    ref = q['text'].split(); T = [None] * len(ref); same = difflib.SequenceMatcher(None, [n(w) for w in ref], [n(h[0]) for h in H], autojunk=False)
    for b in same.get_matching_blocks():
        for k in range(b.size): T[b.a + k] = max(0, H[b.b + k][1])
    lost = [w for w, t in zip(ref, T) if t is None]; digits = [w for w in lost if all(k in NUM for k in re.findall('[a-z]+', w.lower()))]; lost = [w for w in lost if w not in digits]; T[0] = T[0] or 0; T.append(len(v) / 24000)
    for i in range(len(ref)):
        if T[i] is None: j = next(k for k in range(i, len(T)) if T[k] is not None); T[i] = T[i - 1] + (T[j] - T[i - 1]) / (j - i + 1)
    W = []
    for i, w in enumerate(ref):
        en = T[i + 1]
        if re.search(r'[.,?!]$', w): k0, k1 = int((T[i] + .1) * 24000), int(T[i + 1] * 24000); z = np.flatnonzero(e[k0:k1] > .012); en = T[i] + .1 + (z[-1] if len(z) else 0) / 24000 + .02
        W.append(dict(w=w, s=round(T[i], 3), e=round(min(en, len(v) / 24000), 3)))
    sf.write(f"{a.out}/{q['id']}.flac", x, FS, subtype='PCM_24'); json.dump(W, open(f"{a.out}/{q['id']}.json", 'w')); told = sum(w['e'] - w['s'] for w in W); bad += len(lost) > 0
    print(f"{q['id']:5} {len(x) / FS:6.2f} s  {60 * len(ref) / told:4.0f} words a minute while speaking  {'clipped! ' if peak > .999 else ''}{'CHECK, not heard as written: ' + ' '.join(lost) + ' | heard: ' + r.text if lost else 'every word heard' + (' (numbers came back as digits: ' + ' '.join(digits) + ')' if digits else '')}")
print(f'{bad} to look at'); sys.exit(bad > 0)

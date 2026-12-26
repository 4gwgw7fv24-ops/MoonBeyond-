"""Directed narration with the free Kokoro voices (Apache-2.0, offline). Replaces a voice without touching the picture.
usage: perform.py direction.json outdir --voice am_puck --kokoro DIR --asr DIR [--flow] [--tempo 1.1 --gaps 0.7] [--takes earlier/lines.json]
Each line is recorded several ways (wording of the punctuation x pace). A take is rejected if a speech recogniser mishears it or it contains a dead pause; of the rest, the one with the liveliest pitch
that suits the wanted length wins. Default: lines start at their picture times "t". --flow: natural gaps ("gap" seconds before a line), for a stand-alone sample.
Writes vo.wav (48 kHz mono, voice only) and lines.json (start and end of every line, for words.py, mix.py and the captions)."""
import argparse, json, os, re, numpy as np, soundfile as sf, sherpa_onnx as so
from math import gcd
from scipy import signal
a = argparse.ArgumentParser(); a.add_argument('script'); a.add_argument('out'); a.add_argument('--voice', required=True); a.add_argument('--kokoro', required=True); a.add_argument('--asr', required=True); a.add_argument('--flow', action='store_true'); a.add_argument('--tempo', type=float, default=1.); a.add_argument('--gaps', type=float, default=1.); a.add_argument('--takes', help='lines.json of an earlier run: start from the wording that won there (much faster)'); a = a.parse_args()
NAMES = 'af_alloy af_aoede af_bella af_heart af_jessica af_kore af_nicole af_nova af_river af_sarah af_sky am_adam am_echo am_eric am_fenrir am_liam am_michael am_onyx am_puck'.split(); K = a.kokoro; P = a.asr
T = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K + '/model.onnx', voices=K + '/voices.bin', tokens=K + '/tokens.txt', lexicon=K + '/lexicon-us-en.txt,' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lexicon-extra.txt'), data_dir=K + '/espeak-ng-data', dict_dir=K + '/dict'), num_threads=2), max_num_sentences=1))
E = so.OfflineRecognizer.from_transducer(encoder=P + '/encoder.int8.onnx', decoder=P + '/decoder.int8.onnx', joiner=P + '/joiner.int8.onnx', tokens=P + '/tokens.txt', model_type='nemo_transducer', num_threads=2)
S = json.load(open(a.script)); V = S['voices'][a.voice]; FS = 48000; sid = NAMES.index(a.voice); norm = lambda s: re.sub('[^a-z]', '', s.lower().replace('8', 'eight'))
def heard(x, fs): s = E.create_stream(); s.accept_waveform(fs, np.concatenate([np.zeros(fs // 4), x, np.zeros(fs // 4)]).astype('float32')); E.decode_stream(s); return s.result.text
def pitch(x, fs):
    h, w, o = fs // 100, fs // 25, []
    for i in range(0, len(x) - w, h):
        s = x[i:i + w] - x[i:i + w].mean()
        if np.sqrt((s ** 2).mean()) < .02: continue
        c = np.correlate(s, s, 'full')[w - 1:]; lo, hi = fs // 330, fs // 65; k = lo + c[lo:hi].argmax()
        if c[k] > .6 * c[0]: o.append(fs / k)
    return np.array(o or [1.])
def dead(x, fs):                                     # longest silence inside the line
    e = np.convolve(np.abs(x), np.ones(fs // 50) / (fs // 50), 'same') > .008; i = np.where(e)[0]; return 0 if len(i) < 2 else np.diff(i).max() / fs
def trim(x, fs): e = np.convolve(np.abs(x), np.ones(300) / 300, 'same'); i = np.where(e > .006)[0]; return x[max(0, i[0] - int(.015 * fs)):i[-1] + int(.05 * fs)]
if a.takes:
    for L, o in zip(S['lines'], json.load(open(a.takes))['lines']): L['say'] = [o['take']] + [x for x in L['say'] if x != o['take']]
clips = []
for L in S['lines']:
    best = None; n = 0
    for say in L['say']:
        if a.takes and best: break
        for k in (.94, 1., 1.06):
            r = T.generate(say, sid=sid, speed=L.get('pace', 1) * V.get('pace', 1) * a.tempo * k); fs = r.sample_rate; x = trim(np.array(r.samples, 'float32'), fs); n += 1; q = pitch(x, fs); st = 12 * np.log2(q / np.median(q)); spread = min(12, np.percentile(st, 92) - np.percentile(st, 8)); d = dead(x, fs)
            hd = heard(x, fs)
            if norm(hd) not in {norm(q) for q in [L['text'], *L.get('accept', [])]} or d > L.get('pause', .3): print(f'  rejected ({len(x) / fs:.2f}s, pause {d:.2f}s) heard: {hd!r}'); continue
            sc = spread - 9 * abs(np.log(len(x) / fs / (L['len'] / a.tempo))) - 40 * max(0, len(x) / fs - L.get('max', 9))
            if best is None or sc > best[0]: best = (sc, x, spread, d, say, k)
    if best is None: print('NO CLEAN TAKE:', L['text']); L['missing'] = 1; continue
    x = best[1]; p = 2 ** ((L.get('lift', 0) + V.get('lift', 0)) / 12); up, dn = 20000, round(10000 * p); g_ = gcd(up, dn); x = signal.resample_poly(x, up // g_, dn // g_); x = x * .16 / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * 10 ** (L.get('gain', 0) / 20)
    x *= np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / 300); clips.append(x); L.update(take=best[4], tried=n, spread=round(float(best[2]), 1)); print(f"{len(x) / FS:.2f}s  pitch spread {best[2]:4.1f} st  longest gap {best[3]:.2f}s  {best[4]}", flush=True)
MISS = [L['text'] for L in S['lines'] if L.pop('missing', 0)]; S['lines'] = [L for L in S['lines'] if L['text'] not in MISS]   # the good lines are still written; the script then exits with an error
t = .1
for L, x in zip(S['lines'], clips): L['t'] = round(t + L['gap'] * a.gaps, 3) if a.flow else L['t']; L['end'] = round(L['t'] + len(x) / FS, 3); t = L['end']
D = round(t + .25, 2) if a.flow else S['duration']; m = np.zeros(int(D * FS) + FS)
for L, x in zip(S['lines'], clips): i = int(L['t'] * FS); m[i:i + len(x)] += x
m = m[:int(D * FS)]; over = [L['text'] for L, N in zip(S['lines'], S['lines'][1:]) if L['end'] > N['t'] - .05]; assert not over, ('lines collide', over)
def eq(x, f, g, q): A = 10 ** (g / 40); w = 2 * np.pi * f / FS; al = np.sin(w) / 2 / q; b = [1 + al * A, -2 * np.cos(w), 1 - al * A]; d = [1 + al / A, -2 * np.cos(w), 1 - al / A]; return signal.lfilter(np.array(b) / d[0], np.array(d) / d[0], x)
m = signal.sosfilt(signal.butter(4, 70, 'hp', fs=FS, output='sos'), m); m = eq(eq(eq(m, 160, 1.5, .8), 380, -1.5, 1), 4200, 2, .8)
e = np.sqrt(signal.sosfiltfilt(signal.butter(2, 10, fs=FS, output='sos'), m ** 2).clip(1e-9)); m *= np.where(e > .09, (e / .09) ** -.35, 1); m *= .8 / np.abs(m).max()
os.makedirs(a.out, exist_ok=True); sf.write(a.out + '/vo.wav', m, FS, subtype='PCM_24'); S.pop('voices'); S.update(voice=a.voice, duration=D); json.dump(S, open(a.out + '/lines.json', 'w'), indent=1); print(a.voice, 'total', D, 's')
if MISS: raise SystemExit(f'{len(MISS)} line(s) without a clean take: {MISS}')

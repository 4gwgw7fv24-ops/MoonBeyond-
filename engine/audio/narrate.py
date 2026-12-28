"""Connected narration with the free Kokoro voices (Apache-2.0, offline). One whole thought or paragraph is spoken in a single pass, so the melody runs through it; nothing is stitched from fragments.
usage: narrate.py script.json outdir --kokoro DIR --asr DIR [--only id,id] [--jobs 4] [--sample STYLE]
script.json = { "voice": "am_fenrir", "rate": words per second wanted, "thoughts": [ { "id", "t": start on the timeline, "text": what the captions show, "say": [ways to write it for the voice], "rate", "styles": {row: ..}, "hold": { "after these words": seconds of silence there }, "accept": [other spellings the recogniser may return] } ] }
What makes it sound like a person talking and not a list being read:
  1. one pass per thought. The V6 tool sent the voice one sentence at a time, and a two-word sentence came back as a complete little announcement.
  2. the style row. Kokoro keeps 510 versions of each voice, indexed by how long the text is; short text gets a clipped, final-sounding delivery. We choose the row on purpose, which also sets a natural pace without stretching anything.
  3. a light colour from a second voice (`mix`) on the rhythm half of the style only. The half that decides whose voice it is stays Fenrir.
  4. holds are placed only where a sentence has already ended, as silence. The spoken words are never slowed, sped up or cut.
  5. one gain for the whole film. V6 levelled every line separately, which flattened the difference between a throwaway and a statement.
Takes are rejected when a speech recogniser hears other words; the rest are ranked by melody, by how much the sentence endings differ from each other, by pace, and by a naturalness predictor when --mos is given."""
import argparse, json, os, re, sys, numpy as np, soundfile as sf
from math import gcd
from scipy import signal
from concurrent.futures import ProcessPoolExecutor
FS = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); NUMS = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand point half percent'.split()
def norm(s): s = re.sub(r'tres\b', 'ters', s.lower().replace('idealis', 'idealiz').replace('-', ' ')); return ''.join(w for w in re.findall('[a-z]+', s.replace("'", '')) if w not in NUMS)   # numbers come back as digits, so they are checked by eye in takes.json
def boot(K, P, MOS, model=None):
    global SE, VO, TOK, G2, ASR, MM, NAMES; import onnxruntime as o, sherpa_onnx as so; from misaki import en, espeak
    TOK = {}
    for l in open(K + '/tokens.txt', encoding='utf8'): a, b = l.rstrip('\n').rsplit(' ', 1); TOK[a or ' '] = int(b)
    q = o.SessionOptions(); q.intra_op_num_threads = 1; q.log_severity_level = 3; SE = o.InferenceSession(model or K + '/model.onnx', q, providers=['CPUExecutionProvider']); NAMES = SE.get_modelmeta().custom_metadata_map['speaker_names'].split(','); VO = np.fromfile(K + '/voices.bin', 'float32').reshape(-1, 510, 256)
    G2 = en.G2P(trf=False, british=False, fallback=espeak.EspeakFallback(british=False)); ASR = so.OfflineRecognizer.from_transducer(encoder=P + '/encoder.int8.onnx', decoder=P + '/decoder.int8.onnx', joiner=P + '/joiner.int8.onnx', tokens=P + '/tokens.txt', model_type='nemo_transducer', num_threads=1); MM = None
    if MOS:
        import torch, types; sys.path.insert(0, MOS); torch.set_num_threads(1); ta = types.ModuleType('torchaudio'); ta.functional = types.SimpleNamespace(resample=lambda w, orig_freq, new_freq: w); sys.modules['torchaudio'] = ta   # we already feed it 16 kHz
        from speechmos.utmos22.strong.model import UTMOS22Strong; MM = UTMOS22Strong(); MM.load_state_dict(torch.load(MOS + '/../w.pt', map_location='cpu', weights_only=True)); MM.eval()
def speak(text, voice, row, speed=1., mix=None):
    ids = [TOK[c] for c in G2(text)[0] if c in TOK]; v = NAMES.index(voice); s = VO[v][min(509, row or len(ids))].copy()
    for n, w in (mix or {}).items(): s[128:] += w * (VO[NAMES.index(n)][min(509, row or len(ids))][128:] - VO[v][min(509, row or len(ids))][128:])
    return SE.run(['audio'], {'tokens': np.array([[0, *ids, 0]], 'int64'), 'style': s[None], 'speed': np.array([speed], 'float32')})[0].reshape(-1)
def heard(x, fs): s = ASR.create_stream(); s.accept_waveform(fs, np.concatenate([np.zeros(fs // 4), x, np.zeros(fs // 4)]).astype('float32')); ASR.decode_stream(s); return s.result.text
def pitch(x, fs=24000):
    h, w, out = 240, 960, []
    for i in range(0, len(x) - w, h):
        s = x[i:i + w] - x[i:i + w].mean()
        if np.sqrt((s ** 2).mean()) < .02: out.append(np.nan); continue
        c = np.correlate(s, s, 'full')[w - 1:]; lo, hi = fs // 330, fs // 65; k = lo + c[lo:hi].argmax(); out.append(fs / k if c[k] > .6 * c[0] else np.nan)
    return np.array(out)
def quiet(x, fs=24000, least=.1): e = np.convolve(np.abs(x), np.ones(fs // 50) / (fs // 50), 'same') < .008; d = np.flatnonzero(np.diff(np.r_[0, e.astype(int), 0])).reshape(-1, 2); return [(a, b) for a, b in d if b - a > least * fs]
def trim(x, fs=24000): e = np.convolve(np.abs(x), np.ones(300) / 300, 'same'); i = np.where(e > .006)[0]; return x[max(0, i[0] - int(.02 * fs)):i[-1] + int(.06 * fs)]
def judge(x, n, rate):
    q = pitch(x); st = 12 * np.log2(q / np.nanmedian(q)); spread = np.nanpercentile(st, 95) - np.nanpercentile(st, 5); ends = [np.nanmean(st[max(0, a // 240 - 14):a // 240]) for a, b in quiet(x) if b - a > .2 * 24000 and np.isfinite(st[max(0, a // 240 - 14):a // 240]).any()]; wps = n / (len(x) / 24000); sil = quiet(x[2400:-2400], fs=24000, least=.13); return dict(pauses=len(sil), spread=round(float(spread), 1), endings=round(float(np.std(ends)) if len(ends) > 1 else 0, 1), wps=round(wps, 2))
def mos(x):
    if MM is None: return None
    import torch; y = signal.resample_poly(x, 2, 3).astype('float32')
    with torch.no_grad(): return round(float(MM(torch.from_numpy(y)[None], 16000)[0]), 3)
def one(job):
    text, say, voice, row, speed, mix, rate, accept = job; ends = len(re.findall(r'[.?!](?= )', text)); x = trim(speak(say, voice, row, speed, mix)); hd = heard(x, 24000); ok = norm(hd) in {norm(q) for q in [text, *accept]}; j = judge(x, len(text.split()), rate); m = mos(x) if ok else None
    j.update(ok=ok, heard=hd, mos=m, say=say, row=row, speed=speed, mix=mix, len=round(len(x) / 24000, 2)); j['score'] = -99 if not ok else round((m or 0) * 3 + min(j['spread'], 15) * .12 + min(j['endings'], 3) * .3 + (1.6 * min(1, j['pauses'] / ends) if ends else 0) - 9 * max(0, abs(np.log(j['wps'] / rate)) - .04), 2); return j, x
def eq(x, f, g, q): A = 10 ** (g / 40); w = 2 * np.pi * f / FS; al = np.sin(w) / 2 / q; b = [1 + al * A, -2 * np.cos(w), 1 - al * A]; d = [1 + al / A, -2 * np.cos(w), 1 - al / A]; return signal.lfilter(np.array(b) / d[0], np.array(d) / d[0], x)
def finish(m):   # gentle: a little warmth, a little air, slow 1.5:1 levelling. No limiting, no squeezing of single words
    m = signal.sosfilt(signal.butter(2, 65, 'hp', fs=FS, output='sos'), m); m = eq(eq(eq(m, 150, 1.2, .8), 420, -1.2, 1), 5200, 1.6, .7); e = np.sqrt(signal.sosfiltfilt(signal.butter(1, 2.5, fs=FS, output='sos'), m ** 2).clip(1e-9)); m = m * np.where(e > .1, (e / .1) ** -.22, 1); return m * .8 / np.abs(m).max()
def main():
    a = argparse.ArgumentParser(); a.add_argument('script'); a.add_argument('out'); a.add_argument('--kokoro', required=True); a.add_argument('--asr', required=True); a.add_argument('--mos', default=''); a.add_argument('--only', default=''); a.add_argument('--jobs', type=int, default=4); a.add_argument('--rows', default='330,360,390,420'); a.add_argument('--keep', action='store_true');   # --keep writes every clean take, so a person (or choose.py) can pick
    a = a.parse_args(); S = json.load(open(a.script)); os.makedirs(a.out + '/takes', exist_ok=True); J = []
    for T in S['thoughts']:
        if a.only and T['id'] not in a.only.split(','): continue
        for say in T.get('say', [T['text']]):
            for row in T.get('rows', [int(r) for r in a.rows.split(',')]):
                for mix in T.get('mixes', S.get('mixes', [None])): J.append((T['id'], (T['text'], say, S['voice'], row, T.get('speed', S.get('speed', 1.)), mix, T.get('rate', S['rate']), T.get('accept', []))))
    with ProcessPoolExecutor(a.jobs, initializer=boot, initargs=(a.kokoro, a.asr, a.mos)) as ex: R = list(ex.map(one, [j for _, j in J], chunksize=1))
    log = json.load(open(a.out + '/takes.json')) if os.path.exists(a.out + '/takes.json') else {}
    for id_ in dict.fromkeys(i for i, _ in J):
        q = sorted([r for (i, _), r in zip(J, R) if i == id_], key=lambda r: -r[0]['score']); log[id_] = [r[0] for r in q]; print(id_, *[f"\n   {r[0]['score']:6.2f} mos {r[0]['mos']} pauses {r[0]['pauses']} spread {r[0]['spread']} ends {r[0]['endings']} {r[0]['wps']} w/s {r[0]['len']}s row {r[0]['row']} mix {r[0]['mix']} {'' if r[0]['ok'] else 'HEARD ' + r[0]['heard']} | {r[0]['say'][:46]}" for r in q[:4]], flush=True)
        if a.keep:
            for k, r in enumerate(q):
                if r[0]['ok']: sf.write(f'{a.out}/takes/{id_}__{k:02d}.wav', r[1], 24000, subtype='FLOAT')
        if q[0][0]['ok']: sf.write(f'{a.out}/takes/{id_}.wav', q[0][1], 24000, subtype='FLOAT')
        else: print('   NO CLEAN TAKE'); 
    json.dump(log, open(a.out + '/takes.json', 'w'), indent=1)
if __name__ == '__main__': main()

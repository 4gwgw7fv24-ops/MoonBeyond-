"""Re-time lines from a finished performance without re-recording them. usage: recut.py source_dir plan.json outdir
plan.json = {"duration": s, "lines": [{"t": new start, "match": "first words of the line"}, ...]}. Same voice, same take, new places on the timeline; writes vo.wav + lines.json for words.py and mix.py."""
import json, os, sys, numpy as np, soundfile as sf
src, plan, out = sys.argv[1:4]; x, sr = sf.read(src + '/vo.wav'); L = json.load(open(src + '/lines.json')); P = json.load(open(plan)); y = np.zeros(int(P['duration'] * sr)); R = []
for q in P['lines']:
    l = next(l for l in L['lines'] if l['text'].startswith(q['match'])); a = max(0, int((l['t'] - .06) * sr)); b = int((l['end'] + .10) * sr); s = x[a:b].copy(); n = int(.012 * sr); s[:n] *= np.linspace(0, 1, n); s[-3 * n:] *= np.linspace(1, 0, 3 * n); i = int((q['t'] - .06) * sr); s = s[max(0, -i):]; i = max(0, i); y[i:i + len(s)] += s[:len(y) - i]; e = q['t'] + l['end'] - l['t']; R.append(dict(l, t=q['t'], end=round(e, 3)))
for a, b in zip(R, R[1:]): assert b['t'] > a['end'] + .1, ('lines collide', a['text'], b['text'])
os.makedirs(out, exist_ok=True); sf.write(out + '/vo.wav', y, sr, subtype='PCM_24'); json.dump({**{k: v for k, v in L.items() if k != 'lines'}, 'duration': P['duration'], 'note': 'recut from ' + os.path.basename(src.rstrip('/')), 'lines': R}, open(out + '/lines.json', 'w'), indent=1); [print(r['t'], r['end'], r['text']) for r in R]

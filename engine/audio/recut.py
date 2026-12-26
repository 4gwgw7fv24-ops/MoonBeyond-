"""Re-time lines from finished performances without re-recording them. usage: recut.py source_dir[,source_dir2,...] plan.json outdir
plan.json = {"duration": s, "lines": [{"t": new start, "match": "first words of the line"}, ...]}. Same voice, same takes, new places on the timeline; writes vo.wav + lines.json for words.py and mix.py.
Several source folders (a script recorded in parts) are levelled line by line, so no part of the script is louder than another."""
import json, os, sys, numpy as np, soundfile as sf
srcs, plan, out = sys.argv[1].split(','), sys.argv[2], sys.argv[3]; P = json.load(open(plan)); R = []; POOL = []; HEAD = None
for d in srcs:
    x, sr = sf.read(d + '/vo.wav'); L = json.load(open(d + '/lines.json')); HEAD = HEAD or L; POOL += [(l, x, sr) for l in L['lines']]
y = np.zeros(int(P['duration'] * sr)); rms = lambda s: np.sqrt((s[np.abs(s) > .02] ** 2).mean())
for q in P['lines']:
    l, x, sr = next(p for p in POOL if p[0]['text'].startswith(q['match'])); a = max(0, int((l['t'] - .06) * sr)); b = int((l['end'] + .10) * sr); s = x[a:b].copy()
    if len(srcs) > 1: s *= .16 / rms(s)
    n = int(.012 * sr); s[:n] *= np.linspace(0, 1, n); s[-3 * n:] *= np.linspace(1, 0, 3 * n); i = int((q['t'] - .06) * sr); s = s[max(0, -i):]; i = max(0, i); y[i:i + len(s)] += s[:len(y) - i]; e = q['t'] + l['end'] - l['t']; R.append(dict(l, t=q['t'], end=round(e, 3)))
for a, b in zip(R, R[1:]): assert b['t'] > a['end'] + .1, ('lines collide', a['text'], b['text'])
if len(srcs) > 1: y *= .8 / np.abs(y).max()
os.makedirs(out, exist_ok=True); sf.write(out + '/vo.wav', y, sr, subtype='PCM_24'); json.dump({**{k: v for k, v in HEAD.items() if k != 'lines'}, 'duration': P['duration'], 'note': 'recut from ' + ', '.join(os.path.basename(d.rstrip('/')) for d in srcs), 'lines': R}, open(out + '/lines.json', 'w'), indent=1); [print(f"{r['t']:6.2f} {r['end']:6.2f}  {r['text']}") for r in R]

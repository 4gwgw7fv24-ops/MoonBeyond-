"""Subtitles from the timed words: only what is said, nothing else.
   srt.py words.json out.srt [--line=32]
A subtitle ends where a sentence ends, or at a comma or a real pause when the sentence is too long for two lines. It appears with its first word and leaves shortly after its last one."""
import json, sys

args = [a for a in sys.argv[1:] if not a.startswith('--')]; opt = dict(a[2:].split('=') for a in sys.argv[1:] if a.startswith('--'))
LINE = int(opt.get('line', 32)); W = json.load(open(args[0]))
said = lambda w: min(w['e'], w['s'] + .28 + .075 * len(w['w']))          # a word's slot can include the pause after it: the voice itself has stopped by here
text = lambda ws: ' '.join(w['w'] for w in ws)
SMALL = set('a an the of to in your my his her our and by at on for with than that is was have has it'.split())       # a line should not end on one of these


def two(s):                                                               # one line if it fits, else the split that leaves the two lines most alike, not after a small word if that can be helped
    if len(s) <= LINE: return [s]
    p = s.split(' '); best = None
    for i in range(1, len(p)):
        a, b = ' '.join(p[:i]), ' '.join(p[i:])
        if max(len(a), len(b)) > LINE: continue
        cost = abs(len(a) - len(b)) + (0 if a[-1] in ',;:.' else 4) + (9 if p[i - 1].lower() in SMALL else 0)
        if best is None or cost < best[0]: best = (cost, [a, b])
    return best and best[1]


def cut(ws):                                                              # a sentence that does not fit is cut at a comma, else at its longest pause near the middle
    if two(text(ws)): return [ws]
    n = len(ws); c = [(abs(i - n / 2) - (n if ws[i - 1]['w'][-1] in ',;:' else 0) - 12 * max(0, ws[i]['s'] - said(ws[i - 1])) + (n if ws[i - 1]['w'].lower() in SMALL else 0), i) for i in range(2, n - 1)]
    i = min(c)[1]; return cut(ws[:i]) + cut(ws[i:])


S, cur = [], []
for w in W:
    cur.append(w)
    if w['w'].rstrip('"\'')[-1] in '.?!': S.append(cur); cur = []
if cur: S.append(cur)
C = [c for s in S for c in cut(s)]
tc = lambda t: (lambda ms: f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}')(round(t * 1000))
out, prev = [], 0
for i, c in enumerate(C):
    a = max(c[0]['s'], prev); nxt = C[i + 1][0]['s'] if i + 1 < len(C) else 1e9
    b = min(max(said(c[-1]) + .3, a + .9), nxt - .04); prev = b + .04
    out.append(f'{i + 1}\n{tc(a)} --> {tc(b)}\n' + '\n'.join(two(text(c))) + '\n')
open(args[1], 'w', encoding='utf-8').write('\n'.join(out))
d = [min(max(said(c[-1]) + .3, c[0]['s'] + .9), (C[i + 1][0]['s'] if i + 1 < len(C) else 1e9) - .04) - c[0]['s'] for i, c in enumerate(C)]
cps = max((len(text(c)) / x, text(c)) for c, x in zip(C, d))
print(f'{len(C)} subtitles, {len(W)} words, shortest {min(d):.2f} s, longest {max(d):.2f} s, fastest {cps[0]:.0f} characters a second ("{cps[1]}")')

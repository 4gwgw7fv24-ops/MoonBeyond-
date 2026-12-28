"""Finds things that happen in one single frame and should not: an object that vanishes or appears, a hand that changes place, a layer that swaps, a flash. Real motion spreads over several frames; an error is a spike in one small area while its surroundings stay calm.
usage: steps.py film.mp4 [--min=24] [--out=pairs.jpg] [--top=40] [--skip=y0,y1]  (skip: leave out a strip, for example the captions: --skip=1440,1620)
Prints time, place (in 1080 x 1920) and strength of every spike, strongest first, and draws the frames before and after side by side so that a person can judge them. Scene cuts are listed separately. A spike is a question, not a verdict: an intended impact, a blink or a word appearing also shows up."""
import subprocess, sys, numpy as np
from PIL import Image, ImageDraw
A = [a for a in sys.argv[1:] if not a.startswith('--')]; O = {a[2:].split('=')[0]: a.split('=')[1] for a in sys.argv[1:] if a.startswith('--')}; W, H, B = 216, 384, 12; lim = float(O.get('min', 24)); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', A[0], '-vf', f'scale={W}:{H}:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE); F = []
while len(b := p.stdout.read(W * H * 3)) == W * H * 3: F.append(np.frombuffer(b, 'uint8').reshape(H, W, 3))
F = np.array(F); n = len(F); D = np.zeros((n - 1, H // B, W // B), 'float32')
for i in range(n - 1): D[i] = np.abs(F[i + 1].astype('int16') - F[i]).mean(2).reshape(H // B, B, W // B, B).mean((1, 3))
g = D.mean((1, 2)); sk = [round(float(v) / 1920 * H / B) for v in O['skip'].split(',')] if 'skip' in O else [0, 0]; D[:, sk[0]:sk[1]] = 0; cuts = [i for i in range(n - 1) if g[i] > 22 and g[i] > 4 * np.median(g[max(0, i - 4):i + 5])]; near = lambda i: any(abs(i - c) < 2 for c in cuts); hits = []
for i in range(5, n - 6):
    if near(i): continue
    base = np.median(D[[i - 4, i - 3, i - 2, i - 1, i + 1, i + 2, i + 3, i + 4]], 0); m = D[i] - 2.5 * np.maximum(base, np.maximum(D[i - 1], D[i + 1]) * .8); y, x = np.unravel_index(m.argmax(), m.shape)
    if m[y, x] > lim: hits.append((float(m[y, x]), i, int(y), int(x), int((m > lim * .6).sum())))
hits.sort(reverse=True); keep = []; [keep.append(q) for q in hits if not any(abs(q[1] - r[1]) < 4 and abs(q[2] - r[2]) < 4 and abs(q[3] - r[3]) < 4 for r in keep)]; hits = keep; print(len(cuts), 'cuts:', [round((i + 1) / 30, 2) for i in cuts]); print(len(hits), 'sudden local changes'); [print(f'{(i + 1) / 30:8.3f} s  at x {x * 60 + 30:4d} y {y * 60 + 30:4d}  strength {s:5.1f}  blocks {k}') for s, i, y, x, k in hits[:int(O.get('top', 40))]]
if 'out' in O:
    T = hits[:int(O.get('top', 40))]; c = 6; w, h = W, W; S = Image.new('RGB', (c * (2 * w + 10), -(-len(T) // c) * (h + 22) or 1), '#222'); d = ImageDraw.Draw(S)
    for k, (s, i, y, x, _) in enumerate(T):
        X, Y = (k % c) * (2 * w + 10), (k // c) * (h + 22); y0 = min(max(0, y * B + B // 2 - h // 2), H - h); [S.paste(Image.fromarray(F[i + q][y0:y0 + h]), (X + q * w, Y + 20)) for q in (0, 1)]; [d.rectangle([X + q * w + x * B - 6, Y + 20 + y * B - y0 - 6, X + q * w + x * B + B + 6, Y + 20 + y * B - y0 + B + 6], outline='#FF3030', width=2) for q in (0, 1)]; d.text((X + 4, Y + 4), f'{(i + 1) / 30:.2f} s   {s:.0f}', fill='#FFF')
    S.save(O['out'], quality=88)

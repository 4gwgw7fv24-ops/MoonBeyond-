"""The last gate before a film goes to its owner. Everything here is measured on the exported file; none of it replaces watching it.

    python engine/qa/final.py film.mp4 --picture=picture.mp4 --voice=voice.m4a --mix=mix.wav --captions=layer.ass --duration=144.3 [--loop=1] [--cues=sound.json] [--copy=film_voice-only.mp4] [--dark=a-b,..] [--still=a-b,..]

1 container, frame count, full decode (qa.py)   2 the narration in the finished file against the approved recording   3 silences   4 every caption: present, on time, clear of the edges and the buttons, and absent when nobody speaks   5 the join from the last frame to the first   6 the voice-only copy carries the approved recording packet for packet
"""
import hashlib, json, re, subprocess as sp, sys
from pathlib import Path
import numpy as np
from scipy.signal import correlate
sys.path.insert(0, str(Path(__file__).parents[1] / 'sound'))
from mix import L, SR, loudness, peak, read, zero

film = sys.argv[1]; O = dict(a[2:].split('=', 1) for a in sys.argv[2:]); D = float(O['duration']); FPS = 30; N = round(D * FPS); R = []; W, H = 270, 480
def ck(ok, name, text): R.append(bool(ok)); print(f"{'PASS' if ok else 'FAIL'}  {name:<34} {text}", flush=True)
q = sp.Popen([sys.executable, str(Path(__file__).with_name('qa.py')), film, '--dur', str(D), '--master', *(['--dark', O['dark']] if 'dark' in O else []), *(['--still', O['still']] if 'still' in O else [])], stdout=sp.PIPE, text=True)
gray = lambda p: sp.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-'], stdout=sp.PIPE)
a, b = gray(film), gray(O['picture']); sec = lambda s: sum(float(v) * k for v, k in zip(s.split(':'), (3600, 60, 1)))
cap = [(sec(m[1]), sec(m[2]), re.sub(r'\{.*?\}', '', m[3])) for m in re.finditer(r'^Dialogue: \d+,([\d:.]+),([\d:.]+),(?:[^,]*,){6}(.*)$', Path(O['captions']).read_text(), re.M)]
box, head, tail, n = [], [], [], 0
while True:
    u, v = a.stdout.read(W * H), b.stdout.read(W * H)
    if len(u) < W * H or len(v) < W * H: break
    u, v = (np.frombuffer(z, 'u1').reshape(H, W).astype('i2') for z in (u, v)); d = np.abs(u - v) > 45; ys, xs = np.flatnonzero(d.sum(1) > 1), np.flatnonzero(d.sum(0) > 1); box.append((xs[0] * 4, ys[0] * 4, xs[-1] * 4 + 4, ys[-1] * 4 + 4, int(d.sum())) if len(xs) and len(ys) else (0, 0, 0, 0, 0)); tail = [*tail[-1:], v]; head += [v] * (n < 2); n += 1
print(q.communicate()[0].rstrip()); R.append(q.returncode == 0)
# captions
box = np.array(box); T = np.arange(n) / FPS; live = np.zeros(n, bool); miss, out = [], []
for s, e, text in cap:
    i = (T >= s + .034) & (T < e - .034); live |= (T > s - .034) & (T < e + .034)
    if not i.any() or (box[i, 4] < 60).any(): miss.append(f'{s:.1f} s "{text}"')
    else:
        x0, y0, x1, y1 = box[i, 0].min(), box[i, 1].min(), box[i, 2].max(), box[i, 3].max()
        if x0 < 100 or x1 > 944 or y0 < 1440 or y1 > 1596: out.append(f'{s:.1f} s "{text}" {x0}-{x1}, {y0}-{y1}')
ck(n == N, 'picture and film run together', f'{n} frames compared'); ck(not miss, 'every caption is there', f'{len(cap)} captions, drawn for the whole of their time' if not miss else '; '.join(miss)); ck(not out, 'captions clear of edge and buttons', f'x {box[live, 0][box[live, 4] > 60].min()} to {box[live, 2].max()}, y {box[live, 1][box[live, 4] > 60].min()} to {box[live, 3].max()} of 1080 x 1920' if not out else '; '.join(out[:6])); ck((box[~live, 4] < 60).all(), 'nothing drawn when nobody speaks', f'{(~live).sum()} frames without a caption, difference from the clean picture at most {box[~live, 4].max()} points')
step = lambda p, q: np.abs(p[40:360] - q[40:360]).mean(); gap, near = step(tail[1], head[0]), max(step(*tail), step(*head)); loop = f'last frame to first changes {gap:.1f} grey levels, the steps on either side {step(*tail):.1f} and {step(*head):.1f}'
if O.get('loop') == '1': ck(gap < 1.25 * near + 2, 'the loop closes', loop)   # a moving camera may cross the join, but no faster than it was already moving
else: print('      not a loop: ' + loop)
# sound
V, M, F = read(O['voice']), read(O['mix']), read(film); k = min(len(V), len(M), len(F), N * SR // FPS); V, M, F = V[:k], M[:k], F[:k]; m = slice(max(0, k // 2 - 3 * SR), min(k, k // 2 + 3 * SR)); c = correlate(F[m].mean(1), M[m].mean(1), 'full', 'fft'); off = int(np.abs(c).argmax()) - (m.stop - m.start - 1)
g = (F * M).sum() / (M * M).sum(); err = 10 * np.log10((M ** 2).sum() / ((F - M) ** 2).sum()); ck(off == 0 and abs(20 * np.log10(g)) < .1 and err > 18, 'sound in the film is the mix', f'offset {off} samples, gain {20 * np.log10(g):+.2f} dB, coding noise {err:.0f} dB below')
sp_ = lambda x: zero(x.mean(1), 100, 8000); f_, v_ = sp_(F), sp_(V); w = SR // 2; e1 = np.add.reduceat(f_ * v_, np.arange(0, k, w)); e2 = np.add.reduceat(v_ * v_, np.arange(0, k, w)); e3 = np.add.reduceat(f_ * f_, np.arange(0, k, w)); on = e2 > np.percentile(e2, 90) * .02; r = e1[on] / np.sqrt(e2[on] * e3[on]); gg = 20 * np.log10(e1[on] / e2[on]); ck(np.median(r) > .995 and np.abs(np.median(gg)) < .1 and np.abs(gg).max() < 1.5, 'the approved narration is in it', f'half-second pieces agree {np.median(r):.4f} in the middle, {r.min():.3f} at worst; level {np.median(gg):+.2f} dB')
for z in [c_['mute'] for c_ in json.loads(Path(O['cues']).read_text()) if 'mute' in c_] if 'cues' in O else []: i = slice(int((z[0] + .15) * SR), int((z[1] - .1) * SR)); lf, lv = (10 * np.log10((y[i] ** 2).mean() + 1e-12) for y in (F, V)); ck(lf < -58, f'silence {z[0]:.1f} to {z[1]:.1f} s', f'{lf:.0f} dBFS in the film, {lv:.0f} in the recording itself')
print(f'      loudness {loudness(F):.1f} LUFS, true peak {peak(F):.2f} dBTP; the recording alone {loudness(V):.1f} and {peak(V):.2f}')
if 'copy' in O:
    h = lambda p: sp.run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a', '-c', 'copy', '-f', 'streamhash', '-hash', 'sha256', '-'], capture_output=True, text=True).stdout.strip(); ck(h(O['copy']) == h(O['voice']) != '', 'voice-only copy, packet for packet', h(O['voice'])[-64:][:16] + '...')
print('sha256', hashlib.sha256(Path(film).read_bytes()).hexdigest()); print(f'{sum(R)}/{len(R)} passed'); sys.exit(not all(R))

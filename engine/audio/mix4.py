"""Four deliverable stems and the master. usage: mix4.py vo.wav lines.json BUSDIR out.wav STEMDIR
Buses from cartoon.py are gathered into music, ambience and effects, ducked under the voice, brought to -14 LUFS and limited at -1.3 dB on a 4x oversampled copy. The stems are written after ducking and gain, so narration + music + ambience + effects, limited, IS the master (checked below)."""
import os, sys, json, re, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt, resample_poly
from scipy.ndimage import minimum_filter1d, gaussian_filter1d
SR = 48000; vo_p, lines_p, D, out, S = sys.argv[1:6]; db = lambda d: 10 ** (d / 20); os.makedirs(S, exist_ok=True); rd = lambda ks: sum(sf.read(f'{D}/{k}.wav')[0] for k in ks if os.path.exists(f'{D}/{k}.wav'))
mu, am, fx = rd(['music']), rd(['ambience']), rd(['foley', 'movement', 'impacts', 'transitions', 'science']); N = len(mu); vo, sr = sf.read(vo_p); assert sr == SR; v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]; v *= db(-17.5) / np.sqrt((v[np.abs(v) > .02] ** 2).mean())
e = np.abs(v); k = int(.03 * SR); e = np.sqrt(np.convolve(e ** 2, np.ones(k) / k, 'same')); a = np.clip((20 * np.log10(e + 1e-6) + 42) / 14, 0, 1); a = -minimum_filter1d(-a, int(.34 * SR)); a = gaussian_filter1d(a[::48], 55).repeat(48)[:N]     # voice present or not, held across the gaps between words so the music does not pump
g = lambda depth: db(-depth * a)[:, None]; st = {'narration': np.stack([v, v], 1), 'music': mu * g(7.5), 'ambience': am * g(3), 'effects': fx * g(4.5)}
def lufs(x): sf.write(out + '.t.wav', x, SR, subtype='FLOAT'); r = subprocess.run(['ffmpeg', '-hide_banner', '-i', out + '.t.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr[-700:]; os.remove(out + '.t.wav'); return float(re.findall(r'I:\s+(-?[\d.]+)', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', r)[-1]), float(re.findall(r'LRA:\s+(-?[\d.]+)', r)[-1])
def limit(x, c=db(-1.3)): p = np.abs(resample_poly(x, 4, 1, axis=0)).max(1)[:4 * len(x)].reshape(-1, 4).max(1); q = np.minimum(1, c / (p + 1e-9)); w = int(.006 * SR); q = gaussian_filter1d(minimum_filter1d(q, 2 * w + 1), w / 3); return x * q[:, None], q
def total(G): s = {n: x * G * fade[:, None] for n, x in st.items()}; s['narration'] = limit(s['narration'], db(-3.))[0]; return s     # the voice is evened on its own stem first, so a loud consonant never pulls the music down with it
fade = np.ones(N); fade[-int(.03 * SR):] = np.linspace(1, 0, int(.03 * SR)); G = 1.
for _ in range(3): m, q = limit(sum(total(G).values())); I = lufs(m)[0]; G *= db(-14.0 - I)
st = total(G); m, q = limit(sum(st.values())); sf.write(out, m, SR, subtype='PCM_24')
for n, x in st.items(): sf.write(f'{S}/{n}.wav', x, SR, subtype='PCM_24')
back = sum(sf.read(f'{S}/{n}.wav')[0] for n in st); print('stems add up to the master before limiting: largest difference', f'{np.abs(back * q[:, None] - m).max():.6f}', ' limiter works on', f'{(q < .98).mean() * 100:.1f}% of the time, at most {-20 * np.log10(q.min()):.1f} dB')
# how far the voice stands above everything else, measured only while words are being said: a held pause inside a line is not speech
sp = lambda x: sosfilt(butter(3, [300, 4000], 'band', fs=SR, output='sos'), x); V, Bd = sp(st['narration'].mean(1)), sp((st['music'] + st['ambience'] + st['effects']).mean(1)); low = 0
for l in json.load(open(lines_p))['lines']: a_, b_ = int(l['t'] * SR), int(l['end'] * SR); w_ = e[a_:b_] > db(-36); r = 10 * np.log10((V[a_:b_][w_] ** 2).mean() / ((Bd[a_:b_][w_] ** 2).mean() + 1e-12)); low += r <= 9; print(f"  voice over the rest {r:5.1f} dB {'ok ' if r > 9 else 'LOW'} {l['text'][:70]}")
I, P, L = lufs(m); print(f'{out}: {I} LUFS, true peak {P} dBTP, loudness range {L} LU, {low} lines too quiet')

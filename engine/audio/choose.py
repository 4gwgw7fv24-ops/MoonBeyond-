"""Compare takes with a reference performance the owner has approved, so a take is never picked on a naturalness score alone.
usage: choose.py reference.wav takesdir [id ...] [--sheet contours.png]
Each sentence of a take is described by its pace, where its melody starts, peaks and lands, and the pause before it. The table shows, for every take:
  ref    how far its pace, pitch height, pitch range and loudness movement are from the reference (0 = the same)
  same   how alike the sentence melodies are to one another (1 = every sentence sung the same way: a robot). Lower is better
  land   the last half second of each sentence in semitones against the speaker's middle: identical numbers in a row are the give-away
  pause  silences between sentences, in seconds
The sheet draws the melody of each take, to be read by eye against the script: does it lift on the word that matters, does it land where the thought ends?"""
import sys, glob, os, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from narrate import pitch, quiet
from concurrent.futures import ProcessPoolExecutor
def read(p): x, fs = sf.read(p, dtype='float64'); x = x if x.ndim == 1 else x.mean(1); return x if fs == 24000 else x[::fs // 24000]
def desc(p):
    x = read(p); f = pitch(x); mid = np.nanmedian(f); st = 12 * np.log2(f / mid); q = [(a, b) for a, b in quiet(x) if b - a > .16 * 24000 and a > 2400 and b < len(x) - 2400]; cut = [0] + [v for a, b in q for v in (a, b)] + [len(x)]; seg = [(cut[i], cut[i + 1]) for i in range(0, len(cut), 2)]; C, land = [], []
    for a, b in seg:
        s = st[a // 240:b // 240]; ok = np.isfinite(s)
        if ok.sum() < 12: land.append(None); continue
        s = np.interp(np.linspace(0, 1, 24), np.flatnonzero(ok) / len(s), s[ok]); C.append(s - s.mean()); land.append(round(float(s[-5:].mean()), 1))
    R = [np.corrcoef(C[i], C[j])[0, 1] for i in range(len(C)) for j in range(i)]; e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')[::240] + 1e-9); v = 20 * np.log10(e[e > .01])
    return dict(p=p, st=st, sec=len(x) / 24000, mid=float(mid), rng=float(np.nanpercentile(st, 95) - np.nanpercentile(st, 5)), dyn=float(v.std()), same=round(float(np.mean(R)), 2) if R else 0, land=land, pause=[round(float(b - a) / 24000, 2) for a, b in q])
if __name__ == '__main__':
    A = sys.argv[1:]; sheet = A[A.index('--sheet') + 1] if '--sheet' in A else None; A = A[:A.index('--sheet')] if sheet else A; ref = desc(A[0]); print('reference', f"{ref['mid']:.0f} Hz, range {ref['rng']:.1f} st, loudness movement {ref['dyn']:.1f} dB, same {ref['same']}, land {ref['land']}"); P = [p for i in A[2:] for p in sorted(glob.glob(f'{A[1]}/{i}__*.wav'))]
    with ProcessPoolExecutor(4) as ex: D = list(ex.map(desc, P))
    for d in D: d['ref'] = abs(np.log2(d['mid'] / ref['mid'])) * 12 / 2 + abs(d['rng'] - ref['rng']) / 5 + abs(d['dyn'] - ref['dyn']) / 3; print(f"{os.path.basename(d['p'])[:-4]:9} {d['sec']:5.2f}s ref {d['ref']:.2f} {d['mid']:.0f}Hz range {d['rng']:.1f} same {d['same']:5} land {d['land']} pause {d['pause']}")
    if sheet:
        from PIL import Image, ImageDraw; n = len(D); im = Image.new('RGB', (1500, 120 * n), 'white'); g = ImageDraw.Draw(im)
        for k, d in enumerate(D): y = 120 * k + 60; g.line((0, y, 1500, y), '#DDDDDD'); g.line((0, y + 60, 1500, y + 60), '#999999'); g.text((4, y - 56), os.path.basename(d['p'])[:-4], '#C03020'); [g.ellipse((60 + i * .8 - 1.5, y - v * 4 - 1.5, 60 + i * .8 + 1.5, y - v * 4 + 1.5), '#205080') for i, v in enumerate(d['st']) if np.isfinite(v)]
        im.save(sheet)

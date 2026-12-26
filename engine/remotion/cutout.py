"""Turns studio renders (RGBA PNG) into printed paper cut-outs: tone curve, 45-degree halftone, scissor-cut border, baked soft shadow.
usage: cutout.py INDIR OUTDIR [--amber prefix,...] [--scale prefix=0.5,...]    also writes paper0-2.png textures"""
import sys, os, glob, argparse, numpy as np, cv2
a = argparse.ArgumentParser(); a.add_argument('src'); a.add_argument('dst'); a.add_argument('--amber', default=''); a.add_argument('--scale', default=''); a = a.parse_args(); os.makedirs(a.dst, exist_ok=True)
hexc = lambda h: np.array([int(h[i:i + 2], 16) for i in (4, 2, 0)], float); INK, PAP, OFF = hexc('17171A'), hexc('EFEBE0'), hexc('F7F4EB')
def tone(g, pts): v = np.linspace(0, 1, len(pts)); return np.stack([np.interp(g, v, [p[i] for p in pts]) for i in range(3)], -1)
sc = dict(x.split('=') for x in a.scale.split(',') if x)
for f in sorted(glob.glob(a.src + '/*.png')):
    n = os.path.basename(f)[:-4]; im = cv2.imread(f, cv2.IMREAD_UNCHANGED).astype(float); k = next((float(v) for p, v in sc.items() if n.startswith(p)), 1.)
    if k != 1: im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    pad = 34; im = cv2.copyMakeBorder(im, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); al = im[..., 3] / 255; g = (im[..., :3] @ [.114, .587, .299]) / 255; m = al > .5
    lo, hi = np.percentile(g[m], [2, 97]); g = np.clip((g - lo) / (hi - lo + 1e-6), 0, 1); g = g ** .85; g = np.clip(g + .55 * (g - cv2.GaussianBlur(g, (0, 0), 14)), 0, 1)
    H, W = g.shape; y, x = np.mgrid[:H, :W]; pt = 5.6; u, v = (x + y) / np.sqrt(2) / pt, (x - y) / np.sqrt(2) / pt; scr = (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)) / 4 + .5
    ht = np.clip((cv2.GaussianBlur(g, (0, 0), 1.2) - (1 - scr) * .92 - .02) * 6 + .5, 0, 1); q = .58 * g + .42 * ht
    amber = any(n.startswith(p) for p in a.amber.split(',') if p); rgb = tone(q, [INK, hexc('B35E00'), hexc('FFB400'), hexc('FFD84A'), hexc('FFF0B8')] if amber else [INK, hexc('5C5D61'), hexc('B9B6AE'), PAP])
    if amber:                                               # only the coat is printed in amber; boots, gloves and the empty hood stay ink
        B, Gc, Rr = im[..., 0], im[..., 1], im[..., 2]; coat = cv2.GaussianBlur(((Rr > 62) & ((Rr - B > 16) | (Rr > 215))).astype(np.float32), (0, 0), 1.0)[..., None]; qa = np.clip(Gc / 235, 0, 1) ** .95; qa = np.clip(qa + .5 * (qa - cv2.GaussianBlur(qa, (0, 0), 14)), 0, 1); qa = .62 * qa + .38 * np.clip((qa - (1 - scr) * .92 - .02) * 6 + .5, 0, 1)
        rgb = tone(qa, [INK, hexc('A65200'), hexc('F39A00'), hexc('FFBE1A'), hexc('FFE79A')]) * coat + tone(np.clip(q - .35, 0, 1) * .6, [INK, hexc('5C5D61'), hexc('B9B6AE'), PAP]) * (1 - coat)
    big = cv2.dilate((al > .4).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))); cs, _ = cv2.findContours(big, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cut = np.zeros((H * 2, W * 2), np.uint8)
    for c in cs:
        if cv2.contourArea(c) > 120: cv2.fillPoly(cut, [cv2.approxPolyDP(c, 2.6, True) * 2], 255)          # straight little snips, like scissors
    cut = cv2.resize(cut, (W, H), interpolation=cv2.INTER_AREA) / 255; out = OFF * (1 - al[..., None]) + rgb * al[..., None]; cv2.imwrite(f'{a.dst}/{n}.png', np.dstack([out, cut * 255]).clip(0, 255).astype(np.uint8))
    sh = .55 * cv2.GaussianBlur(cut, (0, 0), 3) + .45 * cv2.GaussianBlur(cut, (0, 0), 13); s2 = cv2.resize(sh, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); cv2.imwrite(f'{a.dst}/{n}.sh.png', np.dstack([np.zeros((*s2.shape, 3)), s2 * 255]).astype(np.uint8))
r = np.random.default_rng(5)
for i in range(3):                                          # grey 128 = neutral; used with mix-blend-mode: overlay/multiply
    h, w = 1920, 1080; z = sum(k * cv2.resize(r.standard_normal((h // d + 2, w // d + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) for d, k in ((1, 5), (3, 4), (12, 3), (160, 5)))
    for _ in range(240): p = np.array([r.integers(w), r.integers(h)]); th = r.uniform(0, 6.28); L = r.uniform(6, 26); e = p + L * np.array([np.cos(th), np.sin(th)]); cv2.line(z, tuple(map(int, p)), tuple(map(int, e)), float(r.choice([-9, 9])), 1, cv2.LINE_AA)
    cv2.imwrite(f'{a.dst}/paper{i}.jpg', (205 + z * 1.15).clip(0, 255).astype(np.uint8), [1, 88])
print(len(glob.glob(a.dst + '/*.png')) // 2, 'cut-outs')

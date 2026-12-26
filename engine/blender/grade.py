"""Develops Cycles EXRs (combined + depth) into the final picture: fog, bloom, shock front, cold/warm split that spares amber, filmic curve, grain; overlays captions; encodes.
usage: grade.py EXRDIR out.mp4 mix.wav CAPDIR [--frames a,b,c --sheet out.jpg] [--freeze 2.62] [--n 405]"""
import sys, argparse, subprocess, os, numpy as np, cv2, OpenEXR
from concurrent.futures import ThreadPoolExecutor
ap = argparse.ArgumentParser(); [ap.add_argument(x) for x in ('exr', 'out', 'wav', 'cap')]; ap.add_argument('--frames'); ap.add_argument('--sheet'); ap.add_argument('--freeze', type=float, default=2.62); ap.add_argument('--n', type=int, default=405); ap.add_argument('--clean', action='store_true'); a = ap.parse_args()
cv2.setNumThreads(1); W, H, TF = 1080, 1920, a.freeze; sm = lambda x: (lambda p: p * p * (3 - 2 * p))(np.clip(x, 0, 1)); G = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)
yy, xx = np.mgrid[:H, :W].astype(np.float32); ux, uy = (xx - W / 2) / W, (yy - H * .46) / W; rad = np.sqrt(ux ** 2 + uy ** 2); vig = (1 - .34 * sm((rad - .38) / .75))[..., None]
curve = lambda x: np.clip((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0, 1) ** (1 / 2.2)
def dev(i):
    p = f'{a.exr}/f{i:04d}.exr'
    if not os.path.exists(p):
        if i < 384: raise FileNotFoundError(p)
        im = np.zeros((H, W, 3), np.float32)
    else:
        f = OpenEXR.File(p); c = f.parts[0].channels['ViewLayer.Combined'].pixels[..., :3].astype(np.float32); z = f.parts[1].channels['ViewLayer.Depth.Z'].pixels.astype(np.float32); t = i / 30; live = t < TF; cold = float(sm((t - TF) / .3)); z = np.minimum(z, 400)
        c = np.nan_to_num(np.minimum(c, 60)); fog = np.float32([.060, .048, .044]) * (1 - cold) + np.float32([.018, .042, .078]) * cold; dark = float(1 - sm((t - 11.45) / .9)); k = (1 - np.exp(-z / 95))[..., None] * .75; c = c * (1 - k * .55) + fog * k * dark
        c = np.maximum(cv2.resize(c, (W, H), interpolation=cv2.INTER_LANCZOS4), 0); z = cv2.resize(z, (W, H), interpolation=cv2.INTER_LINEAR); c = np.maximum(c + .55 * (c - G(c, 1.3)) * np.minimum(1, 1.2 / (c.max(-1, keepdims=True) + .6)), 0)
        s = t - TF
        if 0 <= s < .5:                                      # the front leaves the lens at the speed of sound, bending what it passes
            d = 2 + 330 * s * .55; b = np.exp(-(((np.log(z + 1) - np.log(d + 1)) / .20) ** 2)) * (1 - s / .5); m = b * 26; n = rad + 1e-3
            c = cv2.remap(c,np.asarray(xx + ux / n * m,np.float32),np.asarray(yy + uy / n * m,np.float32),cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); c += (b[..., None] * np.float32([.35, .62, 1.]) * .55 * (1 - s / .5)); c *= 1 + 2.2 * np.exp(-s * 26)
        q = cv2.resize(c, (W // 4, H // 4), interpolation=cv2.INTER_AREA); br = q * sm((q.max(-1, keepdims=True) - .8) / 1.6); br = np.minimum(br, 14); bl = .055 * G(br, 2.5) + .045 * G(br, 9) + .035 * G(br, 28); st = cv2.GaussianBlur(br, (0, 0), 40, sigmaY=.8) * np.float32([.5, .75, 1.]) * .05
        c = c + cv2.resize(bl + st, (W, H), interpolation=cv2.INTER_CUBIC); c = np.maximum(c, 0) * (1.18 if live else 1.32) * vig; r, g, b = c[..., 0], c[..., 1], c[..., 2]; L = (c @ np.float32([.25, .65, .10]))[..., None]
        amber = sm((r - 1.55 * b) / (r + .02) * 2.0) * sm((r - g * 1.12) / (r + .02) * 7); amber = G(amber.astype(np.float32), 1.5)[..., None]
        if cold > 0: keep = amber * sm((t - 5.6) / 2.2); cc = (L + (c - L) * .62) * np.float32([.80, 1.0, 1.20]); c = c * (1 - cold) + (cc * (1 - keep) + (L + (c - L) * 1.18) * np.float32([1.16, 1.0, .86]) * keep) * cold
        else: c = (L + (c - L) * 1.08) * np.float32([1.07, 1., .93])
        im = curve(np.maximum(c, 0) * .92); im = im + np.float32([-.004, .002, .012]) * (1 - im) * (1 - L.clip(0, 1)) * dark
        rng = np.random.default_rng(i // 1); n = G(rng.standard_normal((H, W)).astype(np.float32), .7); im = im + (n * .024 * (.35 + .65 * np.sqrt(np.clip(im.mean(-1), 0, 1)) ) * max(dark, .12))[..., None]
    if not a.clean:
        o = cv2.imread(f'{a.cap}/{i:04d}.png', cv2.IMREAD_UNCHANGED)
        if o is not None: al = o[..., 3:].astype(np.float32) / 255; im = im * (1 - al) + o[..., 2::-1].astype(np.float32) / 255 * al
    return (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)
if a.frames:
    T = [cv2.resize(dev(int(x)), (432, 768), interpolation=cv2.INTER_AREA) if a.sheet else dev(int(x)) for x in a.frames.split(',')]
    if a.sheet: k = 5; T += [np.zeros_like(T[0])] * (-len(T) % k); cv2.imwrite(a.sheet, np.vstack([np.hstack(T[j:j + k]) for j in range(0, len(T), k)])[..., ::-1])
    else: [cv2.imwrite(a.out % int(x), im[..., ::-1]) for x, im in zip(a.frames.split(','), T)]
    sys.exit()
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', *(['-i', a.wav] if a.wav != 'none' else []), '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(a.n / 30), a.out], stdin=subprocess.PIPE)
with ThreadPoolExecutor(3) as ex:
    for k in range(0, a.n, 12):
        for im in ex.map(dev, range(k, min(a.n, k + 12))): ff.stdin.write(im.tobytes())
ff.stdin.close(); ff.wait(); print(a.out)

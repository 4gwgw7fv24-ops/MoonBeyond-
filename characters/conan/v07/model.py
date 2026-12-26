"""CONAN V07 model: every part is a formula (signed distance), measured from the V05 sheet, turned into a mesh with bone weights.
   Units are V05 sheet pixels: he stands 440 tall, feet at y 0, facing +z, his LEFT is +x. Run: python model.py out.bin
   The right side is always the mirror of the left, so a hand can never be the wrong hand."""
import sys, json, numpy as np
from skimage.measure import marching_cubes
V = lambda *a: np.array(a, float)
S2 = 2 ** -.5
# ---------- skeleton: rest pose is an A-pose. name: (parent, position) ----------
J = {}
def j(n, p, *xyz): J[n] = (p, V(*xyz))
j('hips', None, 0, 203, -3); j('sp1', 'hips', 0, 228, -5); j('sp2', 'sp1', 0, 262, -6); j('chest', 'sp2', 0, 296, -6); j('neck', 'chest', 0, 336, -4); j('head', 'neck', 0, 358, -1); j('cap', 'head', 0, 398, -2)
SX, SY = 45.5, 312.
SH, EL, WR = V(SX, SY, -5), V(SX + 60 * S2, SY - 60 * S2, -5), V(SX + 116 * S2, SY - 116 * S2, -5)
j('clavL', 'chest', 12, 326, -4); j('armL', 'clavL', *SH); j('elbL', 'armL', *EL); j('foreL', 'elbL', *EL); j('twiL', 'foreL', *((EL + WR) / 2)); j('handL', 'twiL', *WR)
AX, AY, AZ = V(S2, -S2, 0), V(S2, S2, 0), V(0, 0, 1)          # hand axes: along the fingers, back of the hand, thumb side
H = lambda x, y, z: WR + x * AX + y * AY + z * AZ
FING = {'i': [(25, .5, 8.8), (35.6, 0, 12.4), (43.8, -.6, 15.2), (50.2, -1.4, 17.3)], 'm': [(26.5, 1, 1.8), (38.5, .6, 3), (47.5, 0, 3.8), (54.4, -.8, 4.4)], 'r': [(25, .5, -5), (35.8, 0, -7.7), (44.2, -.6, -9.8), (50.8, -1.4, -11.4)], 'p': [(21.6, -.6, -11), (29.4, -1, -15), (35.6, -1.6, -18.2), (40.8, -2.2, -20.8)], 't': [(6, -2.5, 7), (16, -4.4, 16), (24.6, -5, 21.5), (32, -5, 25)]}
FR = {'i': (4.4, 4.0, 3.7, 3.2), 'm': (4.5, 4.1, 3.8, 3.3), 'r': (4.3, 3.9, 3.6, 3.1), 'p': (3.9, 3.5, 3.2, 2.9), 't': (5.8, 5.1, 4.6, 3.8)}
for f, P in FING.items():
    for k in range(3): j(f'{f}{k}L', 'handL' if k == 0 else f'{f}{k-1}L', *H(*P[k]))
j('legL', 'hips', 22, 194, -3); j('kneL', 'legL', 27, 108, -5); j('shiL', 'kneL', 27, 108, -5); j('footL', 'shiL', 30, 29, -13); j('toeL', 'footL', 30, 8, 22)
for n in [k for k in J if k.endswith('L')]:
    p, x = J[n]; J[n[:-1] + 'R'] = (p[:-1] + 'R' if p.endswith('L') else p, x * V(-1, 1, 1))
NAMES = list(J); ID = {n: i for i, n in enumerate(NAMES)}
# ---------- distance helpers ----------
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def ell(P, c, r): q = (P - V(*c)) / V(*r); l = np.linalg.norm(q, axis=-1); g = np.linalg.norm(q / V(*r), axis=-1) + 1e-9; return l * (l - 1) / g
def cone(P, a, b, ra, rb):
    a, b = V(*a), V(*b); d = b - a; L2 = d @ d; t = np.clip(((P - a) @ d) / L2, 0, 1); return np.linalg.norm(P - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
def bend(P, pts, rs, k=1.2):                                      # a curved, tapering tube
    d = None
    for a, b, r, s in zip(pts, pts[1:], rs, rs[1:]): e = cone(P, a, b, r, s); d = e if d is None else np.minimum(d, e)
    return d
def loft(P, rows, n=2.4):                                         # rows: y, half width, front z, back z
    R = np.array(sorted(rows, key=lambda q: q[0]), float); y = P[..., 1]; f = lambda i: np.interp(y, R[:, 0], R[:, i]); hw, zf, zb = f(1), f(2), f(3); hd = (zf - zb) / 2; zc = (zf + zb) / 2
    e = (np.abs(P[..., 0] / hw) ** n + np.abs((P[..., 2] - zc) / hd) ** n) ** (1 / n); d = (e - 1) * np.minimum(hw, hd) * .92; return np.maximum(d, np.maximum(R[0, 0] - y, y - R[-1, 0]))
def smooth_rows(rows, step=2.):                                   # round the corners of a profile
    from scipy.interpolate import PchipInterpolator as C
    R = np.array(sorted(rows), float); y = np.arange(R[0, 0], R[-1, 0] + step, step); y[-1] = R[-1, 0]; return np.c_[y, *[C(R[:, 0], R[:, i])(y) for i in range(1, R.shape[1])]]
SG = lambda P: np.where(P[..., :1] < 0, np.array([-1, 1, 1.]), 1.)
mir = lambda P: P * np.array([-1, 1, 1.])
# ---------- parts ----------
T_ROWS = smooth_rows([(204, 40.5, 28, -31), (214, 41.5, 29, -32), (220, 45.5, 32.5, -35), (230, 46, 33, -36), (250, 43.5, 31.5, -35), (275, 42.5, 30, -36), (300, 45, 27.5, -37.5), (316, 47, 21.5, -35), (327, 41, 14.5, -30), (335, 32, 10, -25), (343, 21, 6, -19)])
def neckline(P): return np.hypot(P[..., 0] / 20.6, (P[..., 2] + 3) / 19), 335 - np.where(P[..., 2] > -3, .5, .2) * (P[..., 2] + 3) - P[..., 1]   # round the neck, and how far below its plane: a low crew neck, as on the V05 sheet
def torso(P):
    d = loft(P, T_ROWS, 2.35); x = np.abs(P[..., 0]); top = P[..., 1] - (341 - .5 * np.maximum(0, x - 18) - .006 * np.maximum(0, x - 24) ** 2); d = smax(d, top * .85, 9); Q = np.stack([x, P[..., 1], P[..., 2]], -1); d = smin(d, cone(Q, (15, 325, -7), (44, 312, -6), 9.5, 13), 9); r, y = neckline(P); d = smax(d, -np.maximum((r - 1.1) * 18.5, y + 1.5), 1.2); return smax(d, 208.5 - P[..., 1], 3)
def along(P): d1 = EL - SH; L = 116.; t = (P - SH) @ AX; return t, np.linalg.norm(P - SH - np.clip(t, 0, L)[..., None] * AX, axis=-1)
def sleeve(P): t, r = along(P); R = np.interp(t, [-6, 10, 38, 60, 78, 92, 100, 104], [13.6, 15.6, 16.2, 16, 16, 17.4, 15.5, 12]); d = r - R; return smax(d, t - 102, 5)
def jumper(P): return smin(torso(P), sleeve(P * SG(P)), 9)
def cuff(P): t, r = along(P); return smax(r - np.interp(t, [96, 102, 117], [12.4, 12.9, 12.0]), np.maximum(98 - t, t - 117), 2.4)
def hem(P): return smax(loft(P, [(196, 42.4, 30.6, -33), (208, 43.2, 31, -33.6), (216, 43.4, 31, -33.6)], 2.35), np.maximum(200 - P[..., 1], P[..., 1] - 213), 3)
def collar(P): r, y = neckline(P); return np.hypot((r - 1.08) * 18.5, y * .8) - 2.6
def pelvis(P): return smax(loft(P, [(160, 42, 24, -33), (182, 44, 27, -34), (200, 42.5, 28.5, -31.5), (212, 40, 27, -30)], 2.3), P[..., 1] - 208, 3)
KN, AN, HP = J['kneL'][1], J['footL'][1], J['legL'][1]
def legd(P):
    y = P[..., 1]; cx = np.interp(y, [29, 108, 194], [30, 27.5, 22.5]); hw = np.interp(y, [28, 34, 42, 52, 70, 100, 125, 160, 194], [14.4, 14.4, 16.6, 17.4, 17, 18, 19.4, 21, 21.6]); zf = np.interp(y, [28, 40, 48, 70, 100, 112, 130, 160, 195], [3, 4.5, 5.5, 5, 9.5, 12, 16.5, 22, 26.5]); zb = np.interp(y, [28, 40, 52, 80, 104, 130, 160, 195], [-28, -29.5, -31.5, -32, -28.5, -26, -28, -32])
    hd = (zf - zb) / 2; zc = (zf + zb) / 2; e = (np.abs((P[..., 0] - cx) / hw) ** 2.2 + np.abs((P[..., 2] - zc) / hd) ** 2.2) ** (1 / 2.2); d = (e - 1) * np.minimum(hw, hd) * .95; return smax(smax(d, y - 196, 6), 39 - y, 4)
def trousers(P): d = smin(legd(P), legd(mir(P)), 1.5); up = smin(pelvis(P), d, 7); crotch = 172 - .0 * P[..., 0] - P[..., 1]; return np.where(P[..., 1] > 150, smin(d, smax(pelvis(P), crotch, 6), 6), d)
def tcuff(P): y = P[..., 1]; r = np.hypot((P[..., 0] - 30) / 13.6, (P[..., 2] + 12.6) / 15.2); return smax((r - 1) * 14, np.maximum(28 - y, y - 41), 2)
def shoe_prof(P): z = P[..., 2]; x = P[..., 0] - 30 - np.interp(z, [-34, 5, 44], [0, .6, -2.2]); hw = np.interp(z, [-34, -30, -15, 5, 22, 34, 41, 44], [7, 10.5, 12.2, 13, 14.6, 13.4, 9, 4]); return z, x, hw
def shoe(P):
    z, x, hw = shoe_prof(P); y = P[..., 1]; top = np.interp(z, [-34, -29, -14, -2, 6, 18, 30, 40, 44], [28, 33.5, 34, 33.5, 29, 21.5, 17, 13.5, 9]); d = np.maximum(np.abs(x) - hw * np.clip(1.06 - np.maximum(0, y - 12) / 95, .6, 1.1), np.maximum(-34 - z, z - 43.5)); e = (np.abs(x / hw) ** 2.3 + np.clip((y - 4) / np.maximum(top - 4, 1), 0, None) ** 2.6) ** (1 / 2.45); return smax(smax((e - 1) * np.minimum(hw, 12) * .8, 9 - y, 1.5), np.maximum(-33 - z, z - 43), 6)
def sole(P): z, x, hw = shoe_prof(P); y = P[..., 1]; zz = np.maximum(-35.5 - z, z - 45.5); return smax(smax(np.abs(x) - hw - 1.3, zz, 9), np.maximum(-y, y - 9.6), 2)
def seg_hand(P): return {f: bend(P, [H(*q) for q in FING[f]], FR[f]) for f in FING}
def handL(P):
    q = P - WR; X, Y, Z = q @ AX, q @ AY, q @ AZ; w = np.interp(X, [-6, 4, 14, 24, 30], [9, 10.4, 13, 13.8, 12.6]); zc = np.interp(X, [0, 28], [0, -1.2]); th = np.interp(X, [-6, 5, 16, 30], [7, 6.8, 6.4, 5])
    e = (np.abs((Z - zc) / w) ** 2.5 + np.abs((Y + .8) / th) ** 2.3) ** (1 / 2.4); palm = smax((e - 1) * 6, np.maximum(-8 - X, X - 29.5), 3.5); palm = smin(palm, ell(P, H(13, -4.2, 7), (11, 5.4, 6.4)), 3); D = seg_hand(P); d = palm
    for f in 'imrp': d = smin(d, D[f], 1.6 if f != 'p' else 2)
    d = smin(d, D['t'], 3); n = [D[a] for a in 'imrp']; return d
HEAD = smooth_rows([(349.6, 3, 30, 24), (351, 8.5, 32.4, 18), (354.5, 13.8, 34, 8), (360, 18.4, 34.6, -2), (367, 22.2, 34.4, -12), (376, 25, 34, -22), (386, 26.4, 33.6, -28), (396, 27, 34, -31), (406, 27, 33.8, -32), (416, 25.6, 30.6, -30), (426, 20.5, 22.5, -23.5), (433, 12, 12, -14), (436.5, 3, 2, -5)], 1.)
def headd(P, ears=True):
    x = np.abs(P[..., 0]); d = loft(P, HEAD, 2.25)
    if not ears: return d
    d = smin(d, bend(P, [(0, 391, 31.4), (0, 383, 34), (0, 376.6, 36.6)], (3.1, 3.4, 4.5)), 3.4); d = smin(d, ell(P, (0, 375, 35), (5.8, 3.6, 5)), 2)
    Q = np.stack([x, P[..., 1], P[..., 2]], -1); c, s = np.cos(.42), np.sin(.42); q = Q - V(29.6, 379.6, -6.4); q = np.stack([q[..., 0] * c + q[..., 2] * s, q[..., 1], -q[..., 0] * s + q[..., 2] * c], -1); ear = ell(q, (0, 0, 0), (3.5, 10.6, 8.2)); ear = smax(ear, -ell(q, (4.4, .6, .6), (3.2, 7.2, 5)), 1.4); return smin(d, ear, 1.6)
def neck(P): return smax(cone(P, (0, 322, -6), (0, 366, -1), 15.2, 13.4), P[..., 1] - 368, 2)
# cap: crown shell cut by a tilted rim, plus a curved brim. RIM is shared with the hair and the shader
RIM = (397.5, .36); CR = ((0, 399, -.5), (33, 39.6, 35))
def rim_y(P): return RIM[0] + RIM[1] * P[..., 2] - .002 * P[..., 0] ** 2
def crown(P): d = ell(P, *CR); inner = ell(P, CR[0], [r - 2.6 for r in CR[1]]); return smax(smax(d, (rim_y(P) - P[..., 1]) * .92, 1.6), -inner, 1)
def brim(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; y0 = 415.8 + .03 * (z - 31) - .0098 * x * x - .0016 * np.maximum(0, z - 30) ** 2; plan = (np.hypot(x / 30.5, (z - 22) / 33.5) - 1) * 27; d = smax(np.abs(y - y0) * .95 - 1.7, plan, 2.2); return smax(d, -(ell(P, CR[0], [r - 1.4 for r in CR[1]])), 1)
def button(P): return ell(P, (0, 438.4, -1.5), (4.2, 1.9, 4.2))
def tuft(P, a, b, c, r):                                          # a lock of hair: fat root, bent middle, sharp end
    a, b, c = V(*a), V(*b), V(*c); q = [(1 - t) ** 2 * a + 2 * t * (1 - t) * ((a + b) / 2 + c * 2) + t * t * b for t in (0, .3, .6, .82, 1)]; return bend(P, q, (r, r * .92, r * .66, r * .36, .3))
LOW = [((26.5, 390, -5), (39.5, 394, -10), (1.5, -3, 0), 4.6), ((26, 386, -13), (33, 386, -22), (2, -1, -1), 5), ((23, 381, -19), (23, 371, -31), (1.5, -1, -2), 6.2), ((13, 377, -21), (15, 361, -22), (.6, 0, -2), 7), ((5, 375, -23), (5, 357.5, -25), (0, 0, -3), 7.6), ((-4, 374, -22), (-9, 359.5, -26), (0, 0, -2), 7), ((26, 404, 9), (26.2, 379, 8.6), (1, 0, .8), 5.4), ((26.4, 402, 1), (28, 389, 1), (1, 0, 0), 6)]
def hair_low(P):
    x = np.abs(P[..., 0]); Q = np.stack([x, P[..., 1], P[..., 2]], -1); y, z = P[..., 1], P[..., 2]; sh = loft(P, HEAD, 2.25) - 3.6; line = np.interp(z, [-40, -22, -12, -2, 7, 12, 30, 36], [360, 366, 378, 388, 389, 398, 407, 409]); sh = smax(sh, (line - y) * .8, 3)
    for k, (a, b, c, r) in enumerate(LOW): sh = smin(sh, tuft(Q if k != 5 else P, a, b, c, r), 3.4)
    for a, b, c, r in [((-7, 415, 32), (-3.4, 404.6, 35.6), (-3.4, -.6, 1.5), 3.6), ((-10.5, 415, 31), (-9.5, 407.6, 34.6), (-1.6, 0, .8), 3)]: sh = np.minimum(sh, tuft(P, a, b, c, r))
    return sh
def hair_on(P): return smax(hair_low(P), P[..., 1] - rim_y(P) - 2.2, 1)                     # ends under the rim: there is no hair above it to poke through
UP = [((-8, 432, -6), (-31, 440, 2), (-3, 3, 3), 8.5), ((-6, 433, 2), (-16, 446.5, 14), (-1, 3, 4), 9), ((2, 433, 2), (9, 448, 14), (0, 3, 3), 9), ((8, 432, -4), (31, 441, 4), (2, 4, 3), 8.5), ((-14, 426, -8), (-37.5, 425, -14), (-3, 4, 0), 8.6), ((14, 426, -8), (37.5, 427, -14), (3, 4, 0), 8.6), ((-14, 418, -18), (-35, 410, -27), (-3, 3, -2), 8.6), ((14, 418, -18), (34, 408, -29), (3, 3, -2), 8.6), ((0, 432, -12), (-16, 439, -29), (-1, 4, -4), 9), ((3, 431, -12), (15, 437, -31), (1, 4, -4), 9), ((-5, 424, -24), (-9, 413, -42), (0, 4, -3), 9), ((8, 420, -26), (12, 402, -41), (0, 4, -3), 9), ((-18, 404, -22), (-28, 390, -32), (-2, 2, -2), 7.6), ((18, 402, -24), (26, 387, -34), (2, 2, -2), 7.6),
      ((-13, 430, 10), (-26, 404, 29), (-3, 5, 5), 8), ((-5, 432, 13), (-15, 403.5, 37.4), (-2, 5, 7), 8.4), ((3, 432, 14), (-4, 400.5, 39.4), (0, 5, 8), 8.6), ((9, 431, 13), (9, 407, 38), (2, 5, 7), 8.6), ((15, 428, 10), (21.5, 406, 33), (3, 5, 5), 8.2), ((18, 424, 6), (29, 402, 22), (3, 4, 3), 7.6)]
def hair_bed(P):
    d = hair_low(P); top = smax(loft(P, HEAD, 2.25) - 4.6, (np.interp(P[..., 2], [-40, 5, 22, 36], [380, 398, 414, 421]) - P[..., 1]) * .8, 3); d = smin(d, top, 3)
    for a, b, c, r in UP: d = smin(d, tuft(P, a, b, c, r), 2)
    return d
# ---------- weights: {bone: field} ----------
def spine_w(P):
    y = P[..., 1]; e = [212, 246, 282, 338]; a = [ss(q - 17, q + 17, y) for q in e]; return {'hips': 1 - a[0], 'sp1': a[0] * (1 - a[1]), 'sp2': a[1] * (1 - a[2]), 'chest': a[2]}
def arm_w(P): t, _ = along(P); m1, m2 = ss(43, 60, t), ss(60, 77, t); tw = ss(82, 108, t); return {'armL': 1 - m1, 'elbL': m1 * (1 - m2), 'foreL': m2 * (1 - tw), 'twiL': m2 * tw}
def jumper_w(P):
    W = spine_w(P); L = P[..., 0] > 0; Q = np.where(L[..., None], P, mir(P)); t, _ = along(Q); a = ss(-7, 7, torso(Q) - sleeve(Q)) * ss(-12, 16, t); a = np.maximum(a, ss(30, 44, t) * (sleeve(Q) < torso(Q))); cl = ss(14, 44, Q[..., 0]) * ss(292, 318, Q[..., 1]) * (1 - a) * .7; A = arm_w(Q); out = {k: v * (1 - a - cl) for k, v in W.items()}
    for sd, m in (('L', L), ('R', ~L)):
        out['clav' + sd] = cl * m
        for k, v in A.items(): out[k[:-1] + sd] = v * a * m
    return out
def leg_w(P):
    y = P[..., 1]; h = ss(170, 204, y + .12 * P[..., 2]); m1, m2 = ss(126, 108, y), ss(108, 90, y); L = ss(-5, 5, P[..., 0]) if True else 0; near = ss(150, 184, y); L = np.where(near > 0, L, (P[..., 0] > 0) * 1.); out = {'hips': h}
    for sd, s in (('L', L), ('R', 1 - L)): out['leg' + sd] = (1 - h) * (1 - m1) * s; out['kne' + sd] = (1 - h) * m1 * (1 - m2) * s; out['shi' + sd] = (1 - h) * m2 * s
    return out
def hand_w(P):
    D = seg_hand(P); q = P - WR; X = q @ AX; F = np.stack([D[f] for f in 'imrpt'], -1); k = np.argmin(F, -1); out = {'handL': np.zeros(P.shape[:-1])}; one = np.ones(P.shape[:-1])
    for i, f in enumerate('imrpt'):
        pts = [H(*c) for c in FING[f]]; m = (k == i) * 1.; prev = one
        for b in range(3):
            d = pts[b + 1] - pts[b]; L = np.linalg.norm(d); t = ((P - pts[b]) @ d) / L; w = ss(-3.2, 3.2, t) if b else ss(-4, 4.5, t)
            if b == 0: out['handL'] = out['handL'] + m * (1 - w)
            else: out[f'{f}{b-1}L'] = m * prev * (1 - w)
            prev = prev * w
        out[f'{f}2L'] = m * prev
    return out
rigid = lambda n: lambda P: {n: np.ones(P.shape[:-1])}
def neck_w(P): y = P[..., 1]; a, b = ss(330, 342, y), ss(346, 362, y); return {'chest': 1 - a, 'neck': a * (1 - b), 'head': a * b}
def shoe_w(P): t = ss(14, 30, P[..., 2]); return {'footL': 1 - t, 'toeL': t}
def coll_w(P): return {'chest': np.full(P.shape[:-1], .6), 'neck': np.full(P.shape[:-1], .4)}
A = lambda n: lambda P: {n: np.ones(P.shape[:-1])}
PARTS = [  # name, material, distance, box, grid step, weights, make a mirrored right-hand copy
    ('jumper', 'jump', jumper, ((-150, 196, -44), (150, 352, 40)), 1.5, jumper_w, 0), ('hem', 'rib', hem, ((-50, 196, -42), (50, 218, 40)), 1.3, spine_w, 0), ('collar', 'rib', collar, ((-30, 328, -28), (30, 354, 22)), .9, coll_w, 0), ('cuff', 'rib', cuff, ((98, 204, -24), (150, 262, 14)), .9, lambda P: {'twiL': np.full(P.shape[:-1], .8), 'handL': np.full(P.shape[:-1], .2)}, 1),
    ('trousers', 'trous', trousers, ((-54, 32, -42), (54, 214, 36)), 1.5, leg_w, 0), ('tcuff', 'trous', tcuff, ((12, 24, -34), (48, 46, 8)), .9, lambda P: {'shiL': np.full(P.shape[:-1], .6), 'footL': np.full(P.shape[:-1], .4)}, 1), ('shoe', 'shoe', shoe, ((10, 4, -40), (50, 40, 50)), .9, shoe_w, 1), ('sole', 'sole', sole, ((10, -4, -42), (50, 14, 52)), .8, shoe_w, 1),
    ('hand', 'hand', handL, ((100, 156, -36), (186, 254, 34)), .5, hand_w, 1), ('neck', 'neck', neck, ((-20, 318, -26), (20, 372, 18)), 1, neck_w, 0), ('head', 'skin', headd, ((-40, 344, -38), (40, 442, 48)), .52, A('head'), 0),
    ('hairOn', 'hair', hair_on, ((-48, 350, -44), (48, 418, 46)), .6, A('head'), 0), ('hairBed', 'hair', hair_bed, ((-50, 350, -52), (50, 462, 46)), .7, A('head'), 0), ('crown', 'cap', crown, ((-38, 376, -40), (38, 444, 40)), .75, A('cap'), 0), ('brim', 'cap', brim, ((-36, 398, 4), (36, 424, 60)), .7, A('cap'), 0), ('button', 'cap', button, ((-6, 434, -8), (6, 443, 5)), .6, A('cap'), 0)]
def mesh(fn, box, h):
    lo, hi = V(*box[0]), V(*box[1]); h = h * 1.55; ax = [np.arange(a, b + h, h) for a, b in zip(lo, hi)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1); f = fn(G); v, t, _, _ = marching_cubes(f, 0, spacing=(h, h, h)); v = v + lo; e = h * .7; n = np.stack([fn(v + V(*(e * (np.arange(3) == i)))) - fn(v - V(*(e * (np.arange(3) == i)))) for i in range(3)], -1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; fl = (np.cross(b - a, c - a) * n[t[:, 0]]).sum(1) < 0
    if fl.mean() > .5: t = t[:, ::-1]
    return v, n, t
def pack(W, N):
    M = np.zeros((N, len(NAMES)))
    for k, v in W.items(): M[:, ID[k]] += v
    ix = np.argsort(-M, 1)[:, :4]; w = np.take_along_axis(M, ix, 1); w /= w.sum(1, keepdims=True) + 1e-12; q = np.round(w * 255).astype(int); q[:, 0] += 255 - q.sum(1); return ix.astype('u1'), q.astype('u1')
def build(parts=PARTS):
    from concurrent.futures import ProcessPoolExecutor
    out, blob = [], bytearray()
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(work, [p[0] for p in parts]))
    for p, (v, n, t, ix, w) in zip(parts, R):
        for mirror in ([0, 1] if p[6] else [0]):
            if mirror:
                v, n, t = v * V(-1, 1, 1), n * V(-1, 1, 1), t[:, ::-1]; swap = np.array([ID[k[:-1] + 'R'] if k.endswith('L') else ID[k] for k in NAMES]); ix = swap[ix].astype('u1')
            e = {'name': p[0] + ('LR'[mirror] if p[6] else ''), 'mat': p[1], 'nv': len(v), 'nt': len(t), 'at': len(blob)}
            for a in (np.round(v * 64).astype('<i2'), np.c_[np.round(n * 127), np.zeros(len(n))].astype('i1'), ix, w): b = np.pad(a, ((0, 0), (0, 1))).tobytes() if a.shape[1] == 3 else a.tobytes(); blob += b
            blob += t.astype('<u4').tobytes(); out.append(e)
    return out, bytes(blob)
def work(name):
    p = next(q for q in PARTS if q[0] == name); v, n, t = mesh(p[2], p[3], p[4]); return v, n, t.astype(int), *pack(p[5](v), len(v))
if __name__ == '__main__':
    parts, blob = build(); import base64; head = {'joints': [[n, NAMES.index(J[n][0]) if J[n][0] else -1, *map(float, J[n][1])] for n in NAMES], 'parts': parts, 'rim': RIM, 'crown': CR}
    open(sys.argv[1], 'w').write('/* made by model.py: do not edit */\nconst CONAN7 = ' + json.dumps(head) + ';\nCONAN7.bin = "' + base64.b64encode(blob).decode() + '";\n'); print(sum(p['nv'] for p in parts), 'points', sum(p['nt'] for p in parts), 'faces', len(blob) // 1024, 'KB')

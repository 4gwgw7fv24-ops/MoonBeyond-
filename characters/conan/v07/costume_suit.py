"""Costume: MoonBeyond spacesuit. A costume is only a list of formulas laid over the same skeleton, so every performance fits it. Run: python costume_suit.py suit.js"""
import sys, json, base64, numpy as np, model as M
from model import *
def torso_s(P): return smin(torso(P) - 6.5, sleeve(P * SG(P)) - 3.6 - .9 * np.cos(np.clip(along(P * SG(P))[0], 20, 96) * .33), 9)
def legs_s(P):
    y = P[..., 1]; r = 1.0 * np.cos(np.clip(y, 50, 160) * .3); d = smin(legd(P) - 3.6 - r, legd(mir(P)) - 3.6 - r, 1.5); up = smin(pelvis(P) - 5.6, d, 8); return np.where(y > 150, up, d)
def belt(P): return smax(loft(P, [(196, 51.5, 39.5, -43), (222, 52.5, 40.5, -44)], 2.35), np.abs(P[..., 1] - 209) - 6.5, 3)
def neckring(P): y = 339 - .2 * (P[..., 2] + 3) - P[..., 1]; r = np.hypot(P[..., 0] / 33, (P[..., 2] + 1) / 30); return np.hypot((r - 1) * 31, y * .8) - 5.6
def wrist(P): t, r = along(P); return smax(r - 15.8, np.maximum(94 - t, t - 108), 3)
def glove(P): t, r = along(P); return smin(handL(P) - 1.5, smax(r - np.interp(t, [100, 112, 124], [13.4, 13, 11]), np.maximum(104 - t, t - 122), 2), 2)
def ankle(P): y = P[..., 1]; r = np.hypot((P[..., 0] - 30) / 21.4, (P[..., 2] + 12.4) / 23.4); return smax((r - 1) * 19, np.maximum(40 - y, y - 52), 3)
def boot(P): z, x, hw = shoe_prof(P); y = P[..., 1]; lo = shoe(P * V(1, .94, 1)) - 2.6; sh = np.hypot((P[..., 0] - 30) / 17.2, (P[..., 2] + 12) / 19); return smax(smin(lo, smax((sh - 1) * 17, np.maximum(16 - y, y - 44), 3), 6), 6 - y, 2)
def bsole(P): z, x, hw = shoe_prof(P); y = P[..., 1]; return smax(smax(np.abs(x) - hw - 3.6, np.maximum(-38.5 - z, z - 48.5), 9), np.maximum(-y, y - 11.5), 2)
def rbox(P, c, h, r): q = np.abs(P - V(*c)) - (V(*h) - r); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
def pack_front(P): return rbox(P, (0, 281, 39), (24, 17, 8), 4)
def pack_back(P): return smin(rbox(P, (0, 282, -52), (33, 47, 15), 9), rbox(P, (0, 322, -50), (22, 14, 11), 7), 6)
C0, R0 = (0, 394, 1), 63
def helmet(P): d = np.abs(np.linalg.norm((P - V(*C0)) / V(1, 1.02, 1), axis=-1) - R0 + 1.6) - 1.6; face = np.hypot(P[..., 0] / 51, (P[..., 1] - 393) / 46) - 1; hole = np.where(P[..., 2] > 0, face * 40, 40); dome = smax(smax(d, -hole, 2), 347 - P[..., 1], 2); y0 = P[..., 1] + .12 * P[..., 2]; seal = smax(np.abs(np.hypot(P[..., 0], P[..., 2] + 2) - np.interp(P[..., 1], [334, 352], [37, 41])) - 1.8, np.abs(y0 - 344) - 10, 1.5); return smin(dome, seal, 2)
def visor_rim(P): a = np.hypot(P[..., 0] / 51, (P[..., 1] - 393) / 46); s = np.linalg.norm((P - V(*C0)) / V(1, 1.02, 1), axis=-1) - R0; return np.where(P[..., 2] > 0, np.hypot((a - 1) * 44, s) - 3.4, 9)
def legs_w(P): return leg_w(P)
B = ((-160, 190, -52), (160, 360, 50))
SUIT = [('sTop', 'suit', torso_s, B, 1.6, jumper_w, 0), ('sLegs', 'suit', legs_s, ((-62, 36, -50), (62, 216, 44)), 1.6, legs_w, 0), ('sBelt', 'sring', belt, ((-60, 198, -50), (60, 220, 48)), 1.3, spine_w, 0), ('sNeck', 'sring', neckring, ((-44, 322, -40), (44, 356, 36)), 1.2, lambda P: {'chest': np.full(P.shape[:-1], .85), 'neck': np.full(P.shape[:-1], .15)}, 0),
    ('sWrist', 'sring', wrist, ((92, 200, -26), (150, 266, 16)), 1, lambda P: {'twiL': np.full(P.shape[:-1], .9), 'handL': np.full(P.shape[:-1], .1)}, 1), ('sGlove', 'glove', glove, ((94, 150, -40), (190, 258, 38)), .62, hand_w, 1), ('sAnkle', 'sring', ankle, ((4, 34, -42), (56, 58, 18)), 1, A('shiL'), 1), ('sBoot', 'boot', boot, ((6, 2, -44), (54, 52, 54)), 1, shoe_w, 1), ('sSole', 'sole', bsole, ((6, -4, -46), (54, 16, 56)), 1, shoe_w, 1),
    ('sFront', 'spack', pack_front, ((-30, 258, 24), (30, 304, 54)), .9, A('chest'), 0), ('sBack', 'spack', pack_back, ((-40, 228, -74), (40, 342, -30)), 1.5, A('chest'), 0), ('sHelm', 'helm', helmet, ((-70, 328, -70), (70, 464, 70)), 1.2, A('chest'), 0), ('sRim', 'sring', visor_rim, ((-62, 338, -4), (62, 450, 72)), 1, A('chest'), 0)]
if __name__ == '__main__':
    M.PARTS = SUIT; parts, blob = M.build(SUIT); open(sys.argv[1], 'w').write('/* made by costume_suit.py: do not edit */\nconst SUIT7 = ' + json.dumps({'parts': parts}) + ';\nSUIT7.bin = "' + base64.b64encode(blob).decode() + '";\n'); print(sum(p['nv'] for p in parts), 'points', len(blob) // 1024, 'KB')

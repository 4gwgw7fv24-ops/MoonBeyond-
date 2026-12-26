"""CONAN V08: V07's skeleton and formulas with the owner's V4 refinements. Same joints, so every V07 movement, costume and pose still fits.
   Changed: sloping shoulders and a tapered waist (less box), real folds in the cloth, a short soft neck, fuller hair, tapered fingers and a fleshier thumb. Head size lives in HEAD_K below. Run: python model.py out.js"""
import os, sys; V7 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../v07/model.py')
exec(compile(open(V7).read().split("if __name__ == '__main__':")[0], V7, 'exec'))
HEAD_K, HEAD_AT = 1.085, (0, -5.5, 1.5)                       # head, hair and cap grow about the top of the neck, then sit lower on it
bump = lambda x, c, w: np.exp(-((x - c) / w) ** 2)
# ---- jumper: shoulders slope into the sleeve, chest over a gathered waist, folds where cloth really bunches
T_ROWS = smooth_rows([(204, 36.6, 27, -30), (213, 37.8, 28, -31), (220, 42, 32.4, -34.6), (230, 42.8, 33, -35.4), (250, 40, 30.6, -33.6), (272, 41.4, 30.2, -35.4), (294, 46.2, 29, -37.4), (310, 47, 24.4, -36), (322, 41.5, 17.5, -32), (333, 31.5, 11, -26), (343, 20.5, 6.4, -19)])
def folds_t(P):                                               # height of the cloth above the plain body
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; a = np.arctan2(x, z + 3); ax = np.abs(x)
    return .95 * bump(y, 229, 9) * np.sin(a * 7 + y * .16) + .8 * bump(y, 246, 12) * np.maximum(0, np.sin(a * 3.3 + y * .2 + 1.2)) + 1.0 * bump((y - 292) - (ax - 34) * 1.1, 0, 3.4) * bump(ax, 36, 13) + .8 * bump((y - 276) - (ax - 34) * .9, 0, 3.2) * bump(ax, 38, 11)
def torso(P):
    d = loft(P, T_ROWS, 2.12); x = np.abs(P[..., 0]); top = P[..., 1] - (340.5 - .52 * np.maximum(0, x - 17) - .0085 * np.maximum(0, x - 22) ** 2); d = smax(d, top * .85, 10); Q = np.stack([x, P[..., 1], P[..., 2]], -1); d = smin(d, cone(Q, (14, 326, -7), (43, 311.5, -6), 9, 12.6), 10); d = d - folds_t(P); r, y = neckline(P); d = smax(d, -np.maximum((r - 1.1) * 18.5, y + 1.5), 1.2); return smax(d, 208.5 - P[..., 1], 3)
def sleeve(P):
    t, r = along(P); q = P - SH; az = np.arctan2(q[..., 2], q @ AY); R = np.interp(t, [-6, 10, 34, 58, 76, 90, 99, 104], [12.8, 15.4, 16.4, 15.4, 15.8, 17.8, 15.6, 12])
    R = R + .95 * bump(t, 92, 9) * np.sin(t * .78 + 1.6 * np.sin(az)) + .85 * bump(t, 59, 10) * np.sin(t * .72 + az) * ss(-1, .8, np.sin(az) - .3 * np.cos(az)) + .5 * bump(t, 24, 9) * np.sin(t * .62 + az * 2); return smax(r - R, t - 102, 5)
def hem(P): return smax(loft(P, [(196, 39.4, 29.6, -32), (208, 39.8, 29.8, -32.4), (216, 40, 30, -32.6)], 2.2), np.maximum(200 - P[..., 1], P[..., 1] - 213), 3)
def pelvis(P): return smax(loft(P, [(160, 41.5, 24, -33), (182, 43, 27, -33.6), (200, 38.8, 27.6, -30.6), (212, 36.6, 26.2, -29.2)], 2.25), P[..., 1] - 208, 3)
_legd = legd
def legd(P):
    x, y, z = P[..., 0] - 28, P[..., 1], P[..., 2] + 6; a = np.arctan2(x, z)
    return _legd(P) - .8 * bump(y, 112, 13) * np.sin(y * .62 + a * 1.4) * ss(-.3, .8, np.cos(a)) - .95 * bump(y, 51, 8.5) * np.sin(y * .74 + a * 1.6) - .7 * bump((y - 168) - x * .8, 0, 3.4) * bump(x, -4, 12) * (z > 0)
# ---- neck: short, round, wider where it meets the shoulders
def neck(P):
    y = P[..., 1]; r = np.interp(y, [316, 326, 334, 342, 352, 368], [19, 15.4, 13.8, 12.8, 12.5, 13]); c = np.interp(y, [320, 368], [-5.5, -1.5]); return smax((np.hypot(P[..., 0], (P[..., 2] - c) * 1.04) - r) * .9, np.maximum(y - 369, 318 - y), 2)
# ---- hands: fingers taper, the thumb has a real base, the palm is wedge-shaped
FR = {'i': (4.7, 4.1, 3.6, 2.75), 'm': (4.8, 4.2, 3.7, 2.85), 'r': (4.6, 4.0, 3.5, 2.7), 'p': (4.1, 3.5, 3.05, 2.4), 't': (6.6, 5.6, 4.7, 3.4)}
def handL(P):
    q = P - WR; X, Y, Z = q @ AX, q @ AY, q @ AZ; w = np.interp(X, [-6, 3, 12, 22, 30], [8.6, 9.6, 12.8, 14.4, 13]); zc = np.interp(X, [0, 28], [0, -1.2]); th = np.interp(X, [-6, 5, 16, 30], [7, 7.1, 6.8, 5.1])
    e = (np.abs((Z - zc) / w) ** 2.4 + np.abs((Y + .8) / th) ** 2.2) ** (1 / 2.3); palm = smax((e - 1) * 6, np.maximum(-8 - X, X - 29.5), 3.5); palm = smin(palm, ell(P, H(12.5, -4.6, 7.4), (12, 6.2, 7)), 3); palm = smin(palm, ell(P, H(12, -4, -8.4), (10.5, 4.6, 4.8)), 3)
    for k, z in enumerate((8.4, 1.8, -4.8, -10.6)): palm = smin(palm, ell(P, H(24.6, 2.4 - .5 * (k == 3), z), (4.6, 3.2, 3.4)), 2)          # knuckles
    D = seg_hand(P); d = palm
    for f in 'imrp': d = smin(d, D[f], 1.7)
    return smin(d, D['t'], 3.4)
# ---- hair: thicker curls at the ear and nape, as on the V05 sheet
LOW = [((26.5, 390, -4), (41.4, 395.5, -9), (1.5, -4, 0), 5.2), ((26, 387, -11), (37.4, 384.5, -19), (2, -2, -1), 5.8), ((24.5, 382, -18), (30.4, 370.5, -28), (2.4, -1, -1), 6.6), ((13, 377, -21), (18, 359.5, -25), (1.2, 0, -2), 7.4), ((5, 375, -23), (6, 355.5, -28), (0, 0, -3), 7.8), ((-4, 374, -22), (-10.5, 357.5, -28), (0, 0, -2), 7.4), ((26, 404, 9), (27.4, 377.5, 9.4), (1.2, 0, .8), 5.6), ((26.4, 402, 1), (29.4, 388, 1.4), (1.4, 0, 0), 6.2)]
_low = hair_low
def hair_low(P):
    d = _low(P)
    for a, b, c, r in [((8, 416, 31.5), (14.6, 405.8, 33.4), (2.4, -.4, 1.6), 3.4), ((-15, 414, 29), (-17.4, 404.6, 31.4), (-1.8, 0, .8), 3)]: d = np.minimum(d, tuft(P, a, b, c, r))
    return d
NEW = {'jumper': jumper, 'hem': hem, 'neck': neck, 'hand': handL, 'trousers': trousers, 'hairOn': hair_on, 'hairBed': hair_bed}
BOX = {'neck': ((-26, 312, -32), (26, 374, 24)), 'hairOn': ((-50, 344, -46), (50, 420, 48)), 'hairBed': ((-52, 344, -54), (52, 462, 48)), 'jumper': ((-152, 196, -46), (152, 352, 42))}
PARTS = [(p[0], p[1], NEW.get(p[0], p[2]), BOX.get(p[0], p[3]), {'jumper': 1.25, 'trousers': 1.3}.get(p[0], p[4]), *p[5:]) for p in PARTS]
if __name__ == '__main__':
    parts, blob = build(); import base64; head = {'joints': [[n, NAMES.index(J[n][0]) if J[n][0] else -1, *map(float, J[n][1])] for n in NAMES], 'parts': parts, 'rim': RIM, 'crown': CR, 'headK': HEAD_K, 'headAt': HEAD_AT, 'version': 'V08'}
    open(sys.argv[1], 'w').write('/* made by v08/model.py: do not edit */\nconst CONAN7 = ' + json.dumps(head) + ';\nCONAN7.bin = "' + base64.b64encode(blob).decode() + '";\n'); print(sum(p['nv'] for p in parts), 'points', sum(p['nt'] for p in parts), 'faces', len(blob) // 1024, 'KB')

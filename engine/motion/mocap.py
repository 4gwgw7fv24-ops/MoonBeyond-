"""MOTION BAKER. Turns CMU motion-capture clips (BVH) into 30 fps performances for a V07-style skeleton.
   python mocap.py scan clip.bvh ...                       -> what happens when (speed, height, heading, footfalls)
   python mocap.py bake MODEL.js TAKES.json BVHDIR out.js   -> takes joined, feet planted, ready to play
A take is a list of clip pieces. Each piece is turned and moved so it carries on from the one before, blended over `mix` seconds with the feet's plants kept, then every planted foot is pinned to the floor.
Data: CMU Graphics Lab Motion Capture Database (free for commercial use), BVH conversion by B. Hahne. See licences/ASSET-LIBRARY.md."""
import sys, json, re, base64, numpy as np
from scipy.spatial.transform import Rotation as Ro, Slerp
from scipy.ndimage import gaussian_filter1d as gs
from pathlib import Path
def load(f):
    L = Path(f).read_text().replace('\r', '').split('\n'); names, par, off, st, i = [], [], [], [], 0; skip = False
    while not L[i].startswith('MOTION'):
        w = L[i].split(); i += 1
        if not w: continue
        if w[0] in ('ROOT', 'JOINT'): names.append(w[1]); par.append(st[-1] if st else -1); off.append([0, 0, 0]); cur = len(names) - 1
        elif w[0] == 'End': cur = -2
        elif w[0] == '{': st.append(cur)
        elif w[0] == '}': st.pop(); cur = st[-1] if st else -1
        elif w[0] == 'OFFSET' and st[-1] >= 0: off[st[-1]] = list(map(float, w[1:4]))
    D = np.array([list(map(float, l.split())) for l in L[i + 3:] if l.strip()]); n = len(names); R = Ro.from_euler('ZYX', D[:, 3:].reshape(-1, 3), degrees=True).as_quat().reshape(len(D), n, 4)
    G, P = [None] * n, [None] * n; off = np.array(off)
    for k in range(n):
        r = Ro.from_quat(R[:, k]); a = par[k]
        if a < 0: G[k], P[k] = r, D[:, :3] + off[k]
        else: G[k], P[k] = G[a] * r, P[a] + G[a].apply(off[k])
    return names, {n_: g for n_, g in zip(names, G)}, {n_: p for n_, p in zip(names, P)}
def yaw_of(r): f = r.apply([0, 0, 1.]); return np.arctan2(f[..., 0], f[..., 2])
def scan(f):
    n, G, P = load(f); h = P['Hips'][1:]; y = np.unwrap(yaw_of(G['Hips'][1:])); v = gs(np.gradient(h, axis=0), 6, axis=0) * 120; s = 1 / .45 * 2.54 / 100; T = len(h) / 120; print(f'{Path(f).stem}: {T:.2f} s'); fl = min(P['LeftToeBase'][1:, 1].min(), P['RightToeBase'][1:, 1].min())
    for t in np.arange(0, T, .25 if T < 6 else T / 26):
        i = min(int(t * 120), len(h) - 1); print(f'  {t:5.2f} v {np.hypot(v[i, 0], v[i, 2]) * s:4.1f} m/s hip {h[i, 1] * s:4.2f} yaw {np.degrees(y[i] - y[0]):5.0f} drift {np.degrees(np.arctan2(v[i, 0], v[i, 2]) - y[i] + np.pi) % 360 - 180:5.0f} feet {(P["LeftToeBase"][i + 1, 1] - fl) * s:4.2f} {(P["RightToeBase"][i + 1, 1] - fl) * s:4.2f} hands {(P["LeftHand"][i + 1, 1] - fl) * s:4.2f} {(P["RightHand"][i + 1, 1] - fl) * s:4.2f}')
SRC = {'hips': 'Hips', 'sp1': 'LowerBack', 'sp2': 'Spine', 'chest': 'Spine1', 'neck': 'Neck1', 'head': 'Head'}
for s, S in (('L', 'Left'), ('R', 'Right')): SRC.update({'clav' + s: S + 'Shoulder', 'arm' + s: S + 'Arm', 'fore' + s: S + 'ForeArm', 'hand' + s: S + 'Hand', 'leg' + s: S + 'UpLeg', 'shi' + s: S + 'Leg', 'foot' + s: S + 'Foot', 'toe' + s: S + 'ToeBase'})
S_ = lambda s: 'Left' if s == 'L' else 'Right'
KEYS = ['hips', 'sp1', 'sp2', 'chest', 'neck', 'head', 'clavL', 'armL', 'foreL', 'handL', 'clavR', 'armR', 'foreR', 'handR', 'legL', 'shiL', 'footL', 'toeL', 'legR', 'shiR', 'footR', 'toeR']
PAR = dict(zip(KEYS, [None, 'hips', 'sp1', 'sp2', 'chest', 'neck', 'chest', 'clavL', 'armL', 'foreL', 'chest', 'clavR', 'armR', 'foreR', 'hips', 'legL', 'shiL', 'footL', 'hips', 'legR', 'shiR', 'footR']))
def arc(a, b): a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); c = np.cross(a, b); s = np.linalg.norm(c); return Ro.identity() if s < 1e-9 else Ro.from_rotvec(c / s * np.arctan2(s, a @ b))
class Body:
    def __init__(b, js):
        J = json.loads(re.search(r'const \w+ = (\{.*?\});', Path(js).read_text()[:20000], re.S).group(1))['joints'] if False else json.loads(re.search(r'"joints": (\[\[.*?\]\])', Path(js).read_text()[:40000], re.S).group(1)); b.P = {q[0]: np.array(q[2:]) for q in J}
        b.leg = np.linalg.norm(b.P['shiL'] - b.P['legL']) + np.linalg.norm(b.P['footL'] - b.P['shiL']); b.hip = b.P['hips'][1]
def retarget(f, B, amp=1.0):
    n, G, P = load(f); T0 = {k: arc(B.P[c] - B.P[k], (P[SRC[c]] - P[SRC[k]])[0]) for k, c in [(a + s, b_ + s) for s in 'LR' for a, b_ in (('arm', 'fore'), ('fore', 'hand'), ('leg', 'shi'), ('shi', 'foot'))]}
    for s in 'LR': T0['hand' + s] = T0['fore' + s]
    q, idx = {}, np.arange(1, len(P['Hips']), 4)
    for k in KEYS:
        g = G[SRC[k]]; w = g[idx] * g[0].inv() * T0.get(k, Ro.identity()); q[k] = w
    sl = np.linalg.norm((P['LeftLeg'] - P['LeftUpLeg'])[0]) + np.linalg.norm((P['LeftFoot'] - P['LeftLeg'])[0]); k = B.leg / sl; root = P['Hips'][idx] * k; fl = np.percentile(np.minimum(P['LeftToeBase'][idx, 1], P['RightToeBase'][idx, 1]), 6) * k; root[:, 1] += B.P['toeL'][1] - fl - 2
    root[:, 1] += (B.P['hips'][1] - B.P['legL'][1]) - (P['Hips'][0, 1] - P['LeftUpLeg'][0, 1]) * k
    ex = []                                                                # stand as tall as the source actor: match how straight the supporting leg gets
    for s in 'LR':
        an = P[S_(s) + 'Foot'][idx] * k; hp = P[S_(s) + 'UpLeg'][idx] * k; d = np.linalg.norm(an - hp, axis=1) / B.leg; low = P[S_(s) + 'ToeBase'][idx, 1] * k < fl + 6; hj = root + q['hips'].apply(B.P['leg' + s] - B.P['hips']); ax = an + [0, B.P['foot' + s][1] - np.percentile(an[:, 1], 8), 0]; w = np.flatnonzero(low)
        if len(w) > 4: hz = np.hypot(ax[w, 0] - hj[w, 0], ax[w, 2] - hj[w, 2]); want = np.minimum(d[w], .993) * B.leg; ex.append(ax[w, 1] + np.sqrt(np.maximum(want ** 2 - hz ** 2, 1)) - hj[w, 1])
    root[:, 1] += np.median(np.concatenate(ex))
    loc = {k_: (q[k_] if PAR[k_] is None else q[PAR[k_]].inv() * q[k_]) for k_ in KEYS}; Q = np.stack([loc[k_].as_quat() for k_ in KEYS], 1); return root, Q
def fk(B, root, Q):
    G, P = {}, {}
    for i, k in enumerate(KEYS):
        r = Ro.from_quat(Q[:, i]); a = PAR[k]
        if a is None: G[k], P[k] = r, root
        else: G[k] = G[a] * r; P[k] = P[a] + G[a].apply(B.P[k] - B.P[a])
    return G, P
def hemi(Q):
    Q = Q.copy()
    for i in range(1, len(Q)): Q[i] *= np.where((Q[i] * Q[i - 1]).sum(-1, keepdims=True) < 0, -1, 1)
    return Q
def turn(root, Q, a, pivot):
    r = Ro.from_rotvec([0, a, 0]); R = r.apply(root - pivot) + pivot; Q = Q.copy(); Q[:, 0] = (r * Ro.from_quat(Q[:, 0])).as_quat(); return R, Q
def nlerp(a, b, u): b = b * np.where((a * b).sum(-1, keepdims=True) < 0, -1, 1); q = a + (b - a) * u; return q / np.linalg.norm(q, axis=-1, keepdims=True)
ease = lambda u: u * u * u * (u * (6 * u - 15) + 10)
def bake_take(B, spec, D):
    root = Q = None; marks = []
    for c in spec['clips']:
        r, q = retarget(D / (c['src'] + '.bvh'), B); a, b = int(c.get('from', 0) * 30), int(c['to'] * 30) if 'to' in c else len(r); r, q = r[a:b].copy(), hemi(q[a:b])
        if c.get('mirror'): r[:, 0] *= -1; q = q[:, [KEYS.index(k[:-1] + ('R' if k[-1] == 'L' else 'L')) if k[-1] in 'LR' and k not in ('chest',) else i for i, k in enumerate(KEYS)]] * np.array([1, -1, -1, 1])
        if c.get('speed', 1) != 1:
            m = int(len(r) / c['speed']); u = np.linspace(0, len(r) - 1, m); i = np.minimum(u.astype(int), len(r) - 2); f = (u - i)[:, None]; r = r[i] + (r[i + 1] - r[i]) * f; q = nlerp(q[i], q[i + 1], f[..., None])
        if 'drift' in c: r[:, [0, 2]] = r[0, [0, 2]] + (r[:, [0, 2]] - r[0, [0, 2]]) * c['drift']
        if root is None:
            y = yaw_of(Ro.from_quat(q[0, 0])); r, q = turn(r, q, np.radians(c.get('yaw', 0)) - y, r[0]); r[:, [0, 2]] -= r[0, [0, 2]]; root, Q = r, q; marks.append([c['src'], 0]); continue
        m = int(c.get('mix', .3) * 30); y0, y1 = yaw_of(Ro.from_quat(Q[-m, 0])), yaw_of(Ro.from_quat(q[0, 0])); r, q = turn(r, q, y0 - y1 + np.radians(c.get('yaw', 0)), r[0]); r[:, [0, 2]] += root[-m, [0, 2]] - r[0, [0, 2]]; u = ease(np.linspace(0, 1, m + 2)[1:-1])
        w = root[-m:] + (r[:m] - root[-m:]) * u[:, None]; z = nlerp(Q[-m:], q[:m], u[:, None, None]); marks.append([c['src'], (len(root) - m) / 30]); root = np.concatenate([root[:-m], w, r[m:]]); Q = np.concatenate([Q[:-m], z, q[m:]])
    Q = hemi(Q); A = spec.get('amp', {})
    for ks, k in A.items():                                                # push a pose away from its own average: bigger acting without new keys
        for i, n in enumerate(KEYS):
            if n.rstrip('LR') == ks: m = Ro.from_quat(Q[:, i]).mean(); Q[:, i] = (m * Ro.from_rotvec((m.inv() * Ro.from_quat(Q[:, i])).as_rotvec() * k)).as_quat()
    for n, e in spec.get('add', {}).items(): i = KEYS.index(n); Q[:, i] = (Ro.from_quat(Q[:, i]) * Ro.from_euler('XYZ', e)).as_quat()
    sm = spec.get('smooth', .8); Q = hemi(Q); Q = gs(Q, sm, axis=0); Q /= np.linalg.norm(Q, axis=-1, keepdims=True); root = gs(root, sm, axis=0); G, P = fk(B, root, Q); N = len(root); out = {}
    for s in 'LR':                                                          # plant the feet
        an, toe = P['foot' + s], P['toe' + s]; ty = B.P['toe' + s][1]; Fq = G['foot' + s]; hl = an + Fq.apply(np.array([0, -B.P['foot' + s][1], -14.])); tp = an + Fq.apply(np.array([B.P['toe' + s][0] - B.P['foot' + s][0], -B.P['foot' + s][1], 26.])); 
        vt = np.linalg.norm(np.gradient(gs(toe, 1, axis=0), axis=0)[:, [0, 2]], axis=1) * 30; vh = np.linalg.norm(np.gradient(gs(hl, 1, axis=0), axis=0)[:, [0, 2]], axis=1) * 30; low = toe[:, 1] - ty < spec.get('high', 11); C = low & (np.minimum(vt, vh) < spec.get('slow', 105)); C = np.convolve(np.pad(C, 2, 'edge').astype(float), np.ones(5) / 5, 'valid') > .5
        for a, b in runs(C):
            if b - a < 3: C[a:b] = 0
        out[s] = dict(C=C, an=an.copy(), Fq=Fq, toe=toe, st=[])
        for a, b in runs(C):                                               # one fixed spot per plant: where the toe joint rests
            mid = toe[a:b]; w = np.exp(-(np.gradient(gs(mid, 1, axis=0), axis=0)[:, [0, 2]] ** 2).sum(1) * .2) + 1e-3 if b - a > 2 else np.ones(b - a); xz = (mid[:, [0, 2]] * w[:, None]).sum(0) / w.sum(); f = Fq[a:b].apply([0, 0, 1.]); y = np.arctan2((f[:, 0] * w).sum(), (f[:, 2] * w).sum()); out[s]['st'].append((a, b, xz, y))
    feet = {}
    for s in 'LR':
        o = out[s]; C, toe, Fq = o['C'], o['toe'], o['Fq']; ty = B.P['toe' + s][1]; T, Y, W = toe.copy(), yaw_of(Fq).copy(), np.zeros(N); off = B.P['foot' + s] - B.P['toe' + s]; dx, dy = np.zeros((N, 3)), np.zeros(N); ks = []
        for a, b, xz, y in o['st']:
            for i in range(a, b): dx[i] = [xz[0] - toe[i, 0], ty - toe[i, 1], xz[1] - toe[i, 2]]; dy[i] = (y - Y[i] + np.pi) % (2 * np.pi) - np.pi
            W[a:b] = 1
        ix = np.flatnonzero(W)
        for i in np.flatnonzero(W == 0):                                   # in the air: the correction fades from one plant to the next
            p, n_ = ix[ix < i], ix[ix > i]; 
            if len(p) and len(n_): u = ease((i - p[-1]) / (n_[0] - p[-1])); dx[i] = dx[p[-1]] * (1 - u) + dx[n_[0]] * u; dy[i] = dy[p[-1]] * (1 - u) + dy[n_[0]] * u
            elif len(p): u = ease(min(1, (i - p[-1]) / 10)); dx[i] = dx[p[-1]] * (1 - u); dy[i] = dy[p[-1]] * (1 - u)
            elif len(n_): u = ease(min(1, (n_[0] - i) / 10)); dx[i] = dx[n_[0]] * (1 - u); dy[i] = dy[n_[0]] * (1 - u)
        T = toe + dx
        for a, b in runs(W == 0):                                          # a travelling foot clears the ground, it never skims it
            if a > 0 and b < N and b - a > 3: far = np.hypot(*(T[b][[0, 2]] - T[a - 1][[0, 2]])); u = (np.arange(a, b) - a + 1) / (b - a + 1); T[a:b, 1] = np.maximum(T[a:b, 1], ty + min(8, far * .16) * np.sin(np.pi * u) ** .8)
        F2 = Ro.from_rotvec(np.stack([np.zeros(N), dy, np.zeros(N)], 1)) * Fq; e = F2.as_euler('YXZ')    # yaw, pitch, roll: soles flatten on the floor
        pl = gs(W, 1.2); hgt = np.clip((T[:, 1] - ty) / 14, 0, 1); pit = e[:, 1]; pit = np.where(pit < 0, pit * np.clip(hgt * 1.0 + .0 + (1 - pl) * .75 + .1, 0, 1), pit); rol = e[:, 2] * (1 - .8 * pl)
        F3 = Ro.from_euler('YXZ', np.stack([e[:, 0], pit, rol], 1)); A_ = T + F3.apply(off); heel = A_ + F3.apply([0, -B.P['foot' + s][1], -20.]); lift = np.maximum(0, -heel[:, 1]); A_[:, 1] += gs(lift, .6); tl = -np.clip(pit, 0, 1.0) * pl; A_ = gs(A_, 1.3, axis=0) * (1 - pl[:, None]) + A_ * pl[:, None]; feet[s] = (A_, hemi(F3.as_quat()), tl, o['C'])
    # hips never ask a leg to be longer than it is; keep a soft knee
    hj = {s: P['leg' + s] - root for s in 'LR'}; mx = B.leg * .992; drop = np.zeros(N)
    for s in 'LR':
        h = root + hj[s]; d = feet[s][0] - h; hz = np.hypot(d[:, 0], d[:, 2]); need = -d[:, 1] - np.sqrt(np.maximum(1, mx * mx - hz * hz)); drop = np.maximum(drop, np.where(feet[s][3] | (np.linalg.norm(d, axis=1) > mx * 1.02), np.clip(need, 0, 40), 0))
    root[:, 1] -= gs(np.maximum(gs(drop, 2), drop * .9), 1.2)
    slide = max(np.ptp(feet[s][0][a:b][:, [0, 2]] - 0 * feet[s][0][a:b][:, [0, 2]], axis=0).max() if b - a > 1 else 0 for s in 'LR' for a, b, *_ in out[s]['st'])
    return root, hemi(Q), feet, marks, {s: [(int(a), int(b)) for a, b, *_ in out[s]['st']] for s in 'LR'}
def runs(C): d = np.diff(np.concatenate([[0], C.astype(int), [0]])); return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))
def main():
    if sys.argv[1] == 'scan': [scan(f) for f in sys.argv[2:]]; return
    B, S, D = Body(sys.argv[2]), json.loads(Path(sys.argv[3]).read_text()), Path(sys.argv[4]); js = ['/* made by engine/motion/mocap.py: do not edit. Motion data: CMU Graphics Lab Motion Capture Database, mocap.cs.cmu.edu, created with funding from NSF EIA-0196217 */', 'const CLIPS7 = {};', f'CLIPS7.keys = {json.dumps(KEYS)};']
    for n, sp in S.items():
        r, Q, F, mk, st = bake_take(B, sp, D); N = len(r); rows = np.concatenate([r * 8, (Q * 32000).reshape(N, -1)] + [np.concatenate([F[s][0] * 8, F[s][1] * 32000, F[s][2][:, None] * 8000, F[s][3][:, None]], 1) for s in 'LR'], 1).round().astype('<i2'); js.append(f'CLIPS7.{n} = ' + json.dumps({'n': N, 'w': rows.shape[1], 'marks': mk, 'plants': st, 'data': base64.b64encode(rows.tobytes()).decode()}) + ';'); print(f'{n}: {N / 30:.2f} s, {mk}, plants L {len(st["L"])} R {len(st["R"])}, end x {r[-1, 0]:.0f} z {r[-1, 2]:.0f}')
    Path(sys.argv[5]).write_text('\n'.join(js) + '\n'); print(f'{Path(sys.argv[5]).stat().st_size / 1024:.0f} KB')
main()

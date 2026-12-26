"""Pipeline B: the same body and the same motion rendered inside Blender (Cycles on the processor, flat two-tone shading, inverted-hull ink).  usage: cmp_b.py model.js frames.json OUTDIR FROM STEP"""
import sys, json, re, base64, io, time, os, numpy as np, bpy, math
mj, fj, out, frm, step = sys.argv[1:6]; s = open(mj).read(); M = json.JSONDecoder().raw_decode(s[s.index('{'):])[0]; b = base64.b64decode(s[s.index('.bin = "') + 8:s.rindex('"')]); F = json.load(open(fj)); J = M['joints']; RP = np.array([q[2:5] for q in J], float); os.makedirs(out, exist_ok=True)
MAT = {'jump': ('#302D2D', (.66, .66, .68), .16), 'rib': ('#2B2828', (.7, .7, .72), .16), 'trous': ('#4B4745', (.7, .69, .7), .16), 'shoe': ('#2B2A29', (.62, .62, .64), .16), 'hand': ('#F2BA8B', (.86, .74, .66), .02), 'neck': ('#F2BA8B', (.84, .72, .64), .05), 'skin': ('#F2BA8B', (.88, .77, .69), -.12), 'hair': ('#402D22', (.68, .66, .64), .12), 'cap': ('#363333', (.74, .74, .76), .1), 'sole': ('#5C5A5A', (.76, .76, .78), .16)}
lin = lambda c: tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c); hx = lambda h: [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; img = bpy.data.images.new('face', 1024, 1024, alpha=True)
def mat(n, hull):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = lambda k: t.nodes.new('ShaderNode' + k); L = t.links.new; o = N('OutputMaterial'); e = N('Emission'); g = N('NewGeometry')
    if hull: tr = N('BsdfTransparent'); mx = N('MixShader'); e.inputs[0].default_value = (.002, .002, .002, 1); L(g.outputs['Backfacing'], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); return m
    c, sh, th = MAT[n]; d = N('VectorMath'); d.operation = 'DOT_PRODUCT'; d.inputs[1].default_value = (-.52, -.62, .645); L(g.outputs['Normal'], d.inputs[0]); gt = N('Math'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = th; L(d.outputs['Value'], gt.inputs[0]); base = hx(c); mk = N('Mix'); mk.data_type = 'RGBA'; mk.inputs[6].default_value = (*lin([a * b for a, b in zip(base, sh)]), 1); mk.inputs[7].default_value = (*lin(base), 1); L(gt.outputs[0], mk.inputs[0]); last = mk.outputs[2]
    if n == 'skin': im = N('TexImage'); im.image = img; im.extension = 'CLIP'; uv = N('UVMap'); L(uv.outputs[0], im.inputs[0]); w = N('Mix'); w.data_type = 'RGBA'; L(im.outputs['Alpha'], w.inputs[0]); L(last, w.inputs[6]); L(im.outputs['Color'], w.inputs[7]); last = w.outputs[2]
    L(last, e.inputs[0]); L(e.outputs[0], o.inputs[0]); return m
O = []
for q in M['parts']:
    if q['name'] == 'hairBed': continue
    a, n = q['at'], q['nv']; g = lambda T, k, sz: (np.frombuffer(b, T, n * k, a).reshape(n, k), a + n * k * sz); p, a = g('<i2', 4, 2); nn, a = g('i1', 4, 1); si, a = g('u1', 4, 1); sw, a = g('u1', 4, 1); tri = np.frombuffer(b, '<u4', q['nt'] * 3, a).reshape(-1, 3).astype(int); p = p[:, :3] / 64.; nn = nn[:, :3] / 127.; sw = sw / np.maximum(1, sw.sum(1, keepdims=True)); ob = []
    for h in (0, 1):
        me = bpy.data.meshes.new(q['name']); me.from_pydata(np.zeros((n, 3)), [], tri.tolist()); me.materials.append(mat(q['mat'], h)); me.polygons.foreach_set('use_smooth', [True] * len(tri)); o = bpy.data.objects.new(q['name'], me); sc.collection.objects.link(o); ob.append(o)
        if q['mat'] == 'skin' and not h: uv = me.uv_layers.new(); r = p[tri.ravel()]; z = (r[:, 2] > 4) & (np.abs(r[:, 0]) < 33); uv.data.foreach_set('uv', np.stack([np.where(z, (r[:, 0] + 34) / 68, 2), 1 - (412 - r[:, 1]) / 68], 1).ravel().astype(np.float32))
    O.append((q, p, nn, si, sw, ob))
def rot(q): x, y, z, w = q; return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)], [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)], [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co; cam.type = 'PERSP'; cam.sensor_fit = 'VERTICAL'; D = 15.; S2 = 2.72 / .95; Hh = 1920 / S2 / 100; cam.angle = 2 * math.atan(Hh / 2 / D); co.location = (0, -D, 0); co.rotation_euler = (math.pi / 2, 0, 0); cam.shift_y = (1600 - 960) / 1920
sc.render.engine = 'CYCLES'; sc.cycles.samples = 6; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.cycles.transparent_max_bounces = 12; sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.use_persistent_data = True
yw, pt = .32, .05; V = np.array([[1, 0, 0], [0, math.cos(pt), -math.sin(pt)], [0, math.sin(pt), math.cos(pt)]]) @ np.array([[math.cos(yw), 0, -math.sin(yw)], [0, 1, 0], [math.sin(yw), 0, math.cos(yw)]]); Z = lambda P: np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1); T = []
for k in range(int(frm), len(F), int(step)):
    t0 = time.time(); X = F[k]; G = np.array([rot(q) for q in X['G']]); P = np.array(X['P'], float); open(f'{out}/f{k}.png', 'wb').write(base64.b64decode(X['face'])); im = bpy.data.images.load(f'{out}/f{k}.png'); a = np.empty(1024 * 1024 * 4, np.float32); im.pixels.foreach_get(a); img.pixels.foreach_set(a); img.update(); bpy.data.images.remove(im); os.remove(f'{out}/f{k}.png')
    for q, p, nn, si, sw, ob in O:
        pp = p
        if q['mat'] == 'hair': c = np.array([0, 399., -.5]); e = (p - c) / [33, 39.6, 35]; rim = 394.5 + .43 * p[:, 2] - .0035 * p[:, 0] ** 2; up = np.clip((p[:, 1] - rim + 4) / 8, 0, 1); l = np.linalg.norm(e, axis=1); kk = np.minimum(1, .87 / np.maximum(l, .001)); t = c + (p - c) * kk[:, None]; t[:, 1] = np.maximum(t[:, 1], np.minimum(p[:, 1], rim + 1)); pp = p + (t - p) * (up * np.clip((1.7 - l) / .25, 0, 1))[:, None]
        v = np.zeros_like(pp); w = np.zeros_like(pp)
        for i in range(4): R = G[si[:, i]]; v += sw[:, i:i + 1] * (np.einsum('nij,nj->ni', R, pp - RP[si[:, i]]) + P[si[:, i]]); w += sw[:, i:i + 1] * np.einsum('nij,nj->ni', R, nn)
        v = Z((v - X['at']) @ V.T) / 100; w = Z(w @ V.T); w /= np.linalg.norm(w, axis=1, keepdims=True) + 1e-9
        for h, o in enumerate(ob): me = o.data; me.vertices.foreach_set('co', (v + w * (.0145 if h else 0)).ravel().astype(np.float32)); me.update()
    sc.render.filepath = f'{out}/{k:04d}.png'; bpy.ops.render.render(write_still=True); T.append(time.time() - t0); print('frame', k, round(T[-1], 2), flush=True)
print('mean seconds a frame', np.mean(T[1:]))

"""Inked background plates for the cartoon engine. Build a set from simple solids, light it with a real sun in Cycles, then draw his ink line over it from the
object-id, normal and depth passes. Output: RGBA WebP + a line in plates.json (origin and pixels per unit).
usage: plate.py sets.py NAME OUTDIR [--spp 24] [--k 1.0]       sets.py defines functions NAME(P). Coordinates are film pixels: x right, z up, y away from the lens."""
import bpy, sys, os, math, json, random, numpy as np, cv2
from mathutils import Vector
U = .01; HERE = os.path.dirname(os.path.abspath(__file__)); FONT = HERE + '/../fonts/bricolage.ttf'
def lin(h): c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)
class Plate:
    def __init__(s): bpy.ops.wm.read_factory_settings(use_empty=True); s.M = {}; s.i = 1; s.hold = 0; s.q = 0; s.sun = (-.55, 1., -.95); s.energy = 3.6; s.sky = ('#CFE6FF', 1.0); s.top = False; s.lights = []; s.ink = 4.6; s.r = random.Random(5)
    # --- materials: flat paint with a little hand-made variation; brick, plank and plaster add their own drawing
    def mat(s, c, kind='paint', rough=.85, emit=0, c2=None, sc=1., amt=.10):
        key = (c, kind, rough, emit, c2, sc)
        if key in s.M: return s.M[key]
        m = bpy.data.materials.new(str(key)); m.use_nodes = True; t = m.node_tree; n, l = t.nodes, t.links; b = n['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .25; col = lin(c); tc = n.new('ShaderNodeTexCoord'); out = None
        def noise(scale, detail=3): q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = scale; q.inputs['Detail'].default_value = detail; l.new(tc.outputs['Object'], q.inputs['Vector']); return q
        def mix(f, a, bb, blend='MIX'): q = n.new('ShaderNodeMix'); q.data_type = 'RGBA'; q.blend_type = blend; (l.new(f, q.inputs[0]) if hasattr(f, 'links') else setattr(q.inputs[0], 'default_value', f)); [(l.new(v, q.inputs[k]) if hasattr(v, 'links') else setattr(q.inputs[k], 'default_value', (*v, 1))) for k, v in ((6, a), (7, bb))]; return q.outputs[2]
        dk = tuple(x * (1 - amt * 2.4) for x in col); base = mix(noise(.55 * sc).outputs[0], dk, tuple(min(1, x * (1 + amt)) for x in col))
        if kind == 'brick': q = n.new('ShaderNodeTexBrick'); q.inputs['Scale'].default_value = 1.; q.inputs['Brick Width'].default_value = .62 * sc; q.inputs['Row Height'].default_value = .24 * sc; q.inputs['Mortar Size'].default_value = .016 * sc; q.inputs['Mortar Smooth'].default_value = .2; q.inputs['Color1'].default_value = (*col, 1); q.inputs['Color2'].default_value = (*[x * .84 for x in col], 1); q.inputs['Mortar'].default_value = (*lin(c2 or '#7A5548'), 1); mp = n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (math.pi / 2, 0, 0); l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], q.inputs['Vector']); base = mix(.75, base, q.outputs[0])
        if kind == 'wood': q = n.new('ShaderNodeTexWave'); q.inputs['Scale'].default_value = .5 * sc; q.inputs['Distortion'].default_value = 5; q.inputs['Detail'].default_value = 2; q.inputs['Detail Scale'].default_value = .7; q.bands_direction = 'Z'; mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.12, .12, 1.8); l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], q.inputs['Vector']); rp = n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .82; rp.color_ramp.elements[1].position = .9; l.new(q.outputs[1], rp.inputs[0]); base = mix(rp.outputs[0], base, tuple(x * .66 for x in col))
        l.new(base, b.inputs['Base Color'])
        if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
        s.M[key] = m; return m
    def _add(s, o, m, bevel=0, smooth=False):
        bpy.context.collection.objects.link(o) if o.name not in bpy.context.collection.objects else None; o.data.materials.clear(); o.data.materials.append(m if not isinstance(m, str) else s.mat(m)); 
        if not s.hold: s.i += 1
        o.pass_index = s.i + s.q
        if bevel: q = o.modifiers.new('b', 'BEVEL'); q.width = bevel * U; q.segments = 3; q.limit_method = 'ANGLE'
        if smooth: o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
        return o
    def quiet(s, on=True): s.q = 5000 if on else 0                                  # quiet parts are painted, not outlined (lettering, wallpaper, louvres)
    def one(s): s.i += 1; s.hold += 1; return s
    def __enter__(s): return s
    def __exit__(s, *a): s.hold -= 1
    def mesh(s, v, f, m, bevel=0, smooth=False): me = bpy.data.meshes.new('m'); me.from_pydata([[q * U for q in p] for p in v], [], f); me.update(); return s._add(bpy.data.objects.new('o', me), m, bevel, smooth)
    def box(s, x0, x1, z0, z1, m, y0=-10, y1=0, bevel=0): v = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]; return s.mesh(v, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], m, bevel)
    def poly(s, p, m, y0=-10, y1=0, bevel=0): n = len(p); v = [(x, y0, z) for x, z in p] + [(x, y1, z) for x, z in p]; A = sum(p[i][0] * p[(i + 1) % n][1] - p[(i + 1) % n][0] * p[i][1] for i in range(n)); f = [tuple(range(n)) if A > 0 else tuple(range(n))[::-1], tuple(range(n, 2 * n))[::-1] if A > 0 else tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::-1 if A > 0 else 1] for i in range(n)]; return s.mesh(v, f, m, bevel)
    def disc(s, x, z, r, m, y0=-10, y1=0, n=40, rz=None, bevel=0): return s.poly([(x + r * math.cos(math.tau * i / n), z + (rz or r) * math.sin(math.tau * i / n)) for i in range(n)], m, y0, y1, bevel)
    def lathe(s, x, y, prof, m, n=36): v = [(x + r * math.cos(math.tau * i / n), y + r * math.sin(math.tau * i / n), z) for r, z in prof for i in range(n)]; f = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(prof) - 1) for i in range(n)]; f += [tuple(range(n))[::-1], tuple(range((len(prof) - 1) * n, len(prof) * n))]; o = s.mesh(v, f, m); [setattr(q, 'use_smooth', len(q.vertices) == 4) for q in o.data.polygons]; return o
    def ball(s, x, y, z, r, m, sz=1): return s.lathe(x, y, [(max(.5, r * math.sin(a)), z - r * sz * math.cos(a)) for a in [math.pi * i / 14 for i in range(15)]], m)
    def tube(s, pts, r, m, n=12):
        cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r * U; cu.bevel_resolution = 4; sp = cu.splines.new('NURBS' if len(pts) > 2 else 'POLY'); sp.points.add(len(pts) - 1)
        for q, p in zip(sp.points, pts): q.co = (*[c * U for c in p], 1)
        if len(pts) > 2: sp.use_endpoint_u = True; sp.order_u = 3
        o = bpy.data.objects.new('c', cu); bpy.context.collection.objects.link(o); o.data.materials.append(s.mat(m) if isinstance(m, str) else m); s.i += 0 if s.hold else 1; o.pass_index = s.i; return o
    def text(s, t, x, z, size, m, y=-14, d=5, w=None, rot=0):
        cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = s.M.setdefault('font', None) or bpy.data.fonts.load(FONT); s.M['font'] = cu.font; cu.size = size * U; cu.extrude = d * U / 2; cu.offset = size * U * .012; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; o = bpy.data.objects.new('t', cu); bpy.context.collection.objects.link(o); bpy.context.view_layer.update()
        if w and o.dimensions.x > w * U: cu.size *= w * U / o.dimensions.x
        o.rotation_euler = (math.pi / 2, rot, 0); o.location = (x * U, y * U, z * U); o.data.materials.append(s.mat(m) if isinstance(m, str) else m); s.i += 1; o.pass_index = s.i + 5000; return o
    def lamp(s, x, y, z, w, c, r=20): L = bpy.data.lights.new('p', 'POINT'); L.energy = w; L.color = lin(c); L.shadow_soft_size = r * U; o = bpy.data.objects.new('p', L); o.location = (x * U, y * U, z * U); bpy.context.collection.objects.link(o)
    def render(s, name, x0, x1, z0, z1, out, k=1., spp=24):
        sc = bpy.context.scene; W, H = round((x1 - x0) * k), round((z1 - z0) * k); r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = W, H; r.film_transparent = True; c = sc.cycles; c.samples = spp; c.use_denoising = True; c.device = 'CPU'; c.max_bounces = 4; c.use_adaptive_sampling = True
        sc.view_settings.view_transform = 'Standard'; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*lin(s.sky[0]), 1); w.node_tree.nodes['Background'].inputs[1].default_value = s.sky[1]
        if s.energy: L = bpy.data.lights.new('sun', 'SUN'); L.energy = s.energy; L.angle = .012; L.color = lin('#FFEBC4'); o = bpy.data.objects.new('sun', L); o.rotation_euler = Vector(s.sun).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
        cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = max(x1 - x0, z1 - z0) * U; cam.clip_end = 500; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); sc.camera = co
        if s.top: co.location = ((x0 + x1) / 2 * U, (z0 + z1) / 2 * U, 60)
        else: co.location = ((x0 + x1) / 2 * U, -60, (z0 + z1) / 2 * U); co.rotation_euler = (math.pi / 2, 0, 0)
        v = sc.view_layers[0]; v.use_pass_z = v.use_pass_normal = v.use_pass_object_index = True; im = r.image_settings
        try: im.media_type = 'MULTI_LAYER_IMAGE'
        except Exception: pass
        im.file_format = 'OPEN_EXR_MULTILAYER'; im.color_depth = '16'; r.use_compositing = False; tmp = f'{out}/_{name}.exr'; r.filepath = tmp; bpy.ops.render.render(write_still=True); ink(tmp, f'{out}/{name}.webp', s.ink * k); os.remove(tmp)
        J = f'{out}/plates.json'; import fcntl; lk = open(out + '/.lock', 'w'); fcntl.flock(lk, fcntl.LOCK_EX); d = json.load(open(J)) if os.path.exists(J) else {}; d[name] = dict(x=x0, y=-z1 if not s.top else -z1, w=x1 - x0, h=z1 - z0, k=k); json.dump(d, open(J, 'w'), indent=0); lk.close(); os.remove(out + '/.lock'); print('plate', name, W, H)
def ink(p, out, w):
    import OpenEXR; f = OpenEXR.File(p); ch = {}
    for q in f.parts: ch.update({n.split('.', 1)[-1]: c.pixels for n, c in q.channels.items()})
    g = lambda *n: next(np.nan_to_num(np.asarray(ch[a], np.float32)) for a in ch for m in n if a.startswith(m)); C = g('Combined'); N = g('Normal') if any(q.endswith('Normal') for q in ch) else np.stack([np.nan_to_num(ch[f'Normal.{c}']) for c in 'XYZ'], -1).astype(np.float32); Z = np.minimum(g('Depth'), 200).squeeze(); I = g('Object Index', 'IndexOB', 'Index').squeeze(); a = np.clip(C[..., 3], 0, 1); I = np.round(I)
    def edge(dx, dy): s = lambda x: np.roll(np.roll(x, -dy, 0), -dx, 1); return ~(((I >= 5000) | (s(I) >= 5000)) & (np.abs(s(Z) - Z) < .13)) & ((s(I) != I) | ((s(N) * N).sum(-1) < .55) & (np.abs(I) > 0) | (np.abs(s(Z) - Z) > .22) & (np.abs(I) > 0))
    e = edge(1, 0) | edge(0, 1); e[-2:] = 0; e[:, -2:] = 0; e = e.astype(np.float32); e = cv2.resize(e, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST); d = cv2.distanceTransform((e < .5).astype(np.uint8), cv2.DIST_L2, 5); wob = cv2.resize(cv2.GaussianBlur(np.random.default_rng(3).standard_normal((e.shape[0] // 40 + 2, e.shape[1] // 40 + 2)).astype(np.float32), (0, 0), 1.2), (e.shape[1], e.shape[0])); L = np.clip(w * (1 + wob * .9) - d + .5, 0, 1); L = cv2.resize(L, (I.shape[1], I.shape[0]), interpolation=cv2.INTER_AREA)[..., None]
    c = np.clip(C[..., :3] / np.maximum(a[..., None], 1e-4), 0, None); c = np.where(c <= .0031308, c * 12.92, 1.055 * np.power(np.clip(c, 1e-6, None), 1 / 2.4) - .055); c = np.clip(c, 0, 1); m = c.mean(-1, keepdims=True); c = np.clip(m + (c - m) * 1.12, 0, 1); soft = cv2.GaussianBlur(c, (0, 0), 3); ln = soft * .22 + np.float32([.045, .02, .03]); c = c * (1 - L) + ln * L; a = np.maximum(a, (L[..., 0] * (cv2.dilate((I > 0).astype(np.uint8), np.ones((3, 3))) > 0)))
    cv2.imwrite(out, (np.dstack([c[..., ::-1], a]) * 255 + .5).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 90])
if __name__ == '__main__':
    a = sys.argv[1:]; o = lambda n, d: float(a[a.index(n) + 1]) if n in a else d; g = {'math': math, 'random': random, 'bpy': bpy}; exec(compile(open(a[0]).read(), a[0], 'exec'), g); os.makedirs(a[2], exist_ok=True); P = Plate(); v = g[a[1]](P); P.render(a[1], *v[:4], a[2], k=(v[4] if len(v) > 4 else 1.) * o('--k', 1.), spp=int(o('--spp', 24)))

/* LIFE 3D: the cartoon layer on top of any performance (recorded or keyed). Everything is still a pure function of time.
   follow(t, pose)   cloth and hair that trail, swing past and settle: looks back over the last third of a second of the same performance
   eyesOn(X, target) eye directions that really point at something in the scene
   squash(k)         volume-keeping squash (+) and stretch (-)
   fingers(p, t)     every finger drifts on its own clock
   settle(t, t0)     recovery wobble after a stop or a landing */
const L3 = (() => {
  const N = 10, D = 1 / 30, KW = [...Array(N).keys()].map(i => { const u = (i + 1) * D; return Math.exp(-7.5 * u) * Math.sin(17 * u + .25); }), KS = KW.reduce((a, b) => a + Math.max(0, b), 0), lim = (v, m) => { const l = vlen(v); return l < 1e-6 ? v : vmul(v, m * Math.tanh(l / m) / l); };
  const chain = p => { let G = p.q.hips || Q1, c = p.root; const R = M3.REST, ch = ['hips', 'sp1', 'sp2', 'chest', 'neck', 'head'], out = { hips: c }; for (let i = 1; i < 6; i++) { c = vadd(c, qrot(G, vsub(R[ch[i]], R[ch[i - 1]]))); G = qmul(G, p.q[ch[i]] || Q1); } out.head = vadd(c, qrot(G, [0, 40, -8])); out.G = G; return out; };
  function follow(t, fn, o = {}) { const now = chain(fn(t)), A = [0, 0, 0], B = [0, 0, 0]; let pv = now; for (let i = 0; i < N; i++) { const q = chain(fn(Math.max(o.from ?? 0, t - (i + 1) * D))); for (let k = 0; k < 3; k++) { A[k] -= (pv.hips[k] - q.hips[k]) * KW[i]; B[k] -= (pv.head[k] - q.head[k]) * KW[i]; } pv = q; } const g = o.k ?? 1, c = lim(vmul(A, 2.2 * g / KS * 2), 7), h = lim(vmul(B, 1.5 * g / KS * 2), 6.5); c[1] *= .55; h[1] *= .8; return { cloth: c, hair: h }; }
  function eyesOn(X, target, k = 1) { const h = RG3.IX.head, d = qrot(qinv(X.G[h]), vsub(target, vadd(X.P[h], qrot(X.G[h], [0, 22, 24])))), f = Math.max(12, d[2]); return { lx: clamp(d[0] / f * 1.25 * k, -1, 1), ly: clamp(-d[1] / f * 1.35 * k, -1, 1) }; }
  const squash = k => [1 + k * .62, 1 - k, 1 + k * .62];
  const fingers = (p, t, k = 1) => { const fing = {}; for (const [s, q] of [['L', 0], ['R', 5]]) { const f = (p.fing && p.fing[s]) || HANDS3.relaxed; if (f.j) { fing[s] = f; continue; } fing[s] = { ...f, c: f.c.map((x, i) => clamp(x + k * (.05 * Math.sin(t * (1.1 + .23 * i) + i * 1.9 + q) + .025 * Math.sin(t * 2.7 + i * 2.3 + q)), -.05, 1.02)), t: [f.t[0], f.t[1] + k * .05 * Math.sin(t * 1.3 + q), f.t[2]] }; } return { ...p, fing }; };
  const settle = (t, t0, a = .1, f = 3.4, d = 6) => t < t0 ? 0 : a * Math.exp(-(t - t0) * d) * Math.sin((t - t0) * f * 6.2832);
  /* one brow higher, one eye a touch narrower: faces stop being mirror images */
  const uneven = (f, t, k = 1, s = 0) => ({ ...f, brL: (f.brL || 0) + k * (1.2 + Math.sin(t * .7 + s)), brR: (f.brR || 0) - k * (.9 + .8 * Math.sin(t * .53 + s + 1)), as: (f.as || 0) + k * .12 * Math.sin(t * .61 + s + 2) });
  return { follow, eyesOn, squash, fingers, settle, uneven, chain };
})();
/* the usual call: perform(t, time => pose, state, options). Adds breath, idle life, loose fingers, trailing cloth and hair, tracked eyes */
function perform(t, fn, s, o = {}) { let p = fn(t); if (o.life !== 0) p = L3.fingers(p, t, o.life ?? 1); if (o.follow !== 0) s = { ...s, sway: L3.follow(t, fn, { k: o.follow ?? 1, from: o.from }) }; if (o.eyes) { const X = RG3.solve(p), e = L3.eyesOn(X, o.eyes.at || o.eyes, o.eyes.k), w = o.eyes.w ?? 1; s = { ...s, face: { ...s.face, lx: lerp(s.face.lx || 0, e.lx, w), ly: lerp(s.face.ly || 0, e.ly, w) } }; } if (o.uneven !== 0 && s.face) s = { ...s, face: L3.uneven(s.face, t, o.uneven ?? 1, o.seed || 0) }; return hero(p, s, o); }

/* GRIP: hands that really hold things. Each finger joint is bent until the finger touches the surface of the object, worked out from the shape of the object and the length and thickness of his fingers.
   Everything is written in hand space, measured from the wrist: [f, p, z] = along the fingers, out of the palm, towards the thumb.
   GRIP.handle | bar | straw | ring | brim | cup        ready-made holds, solved once on first use: { c, y, z, fing, err }
   GRIP.fit({ sdf, c, y, z, tips, ... })           solve a new one
   GRIP.reach(side, grip, at, q)                   the wrist target (for p.hand) that puts the held object at `at`, turned by q
   GRIP.aim(side, grip, at, axis, palm)            the same for round things: only the long axis and roughly where the palm faces are given
   GRIP.held(X, side, grip)                        where the held object really is once the arm is solved: { at, q } for p.prop or p.capW
   GRIP.blend(a, b, u), GRIP.touch(X, side)        move between two wrist targets; where finger tips and palm are
   Load after rig3.js and motion3.js. */
const GRIP = (() => {
  const TIP = [[50.2, 1.4, 17.3], [54.4, .8, 4.4], [50.8, 1.4, -11.4], [40.8, 2.2, -20.8], [32, 5, 25]], RAD = [[4.7, 4.1, 3.6, 2.75], [4.8, 4.2, 3.7, 2.85], [4.6, 4, 3.5, 2.7], [4.1, 3.5, 3.05, 2.4], [6.6, 5.6, 4.7, 3.4]], FN = ['i', 'm', 'r', 'p', 't'], h2m = (s, v) => [(s === 'L' ? 1 : -1) * .7071068 * (v[0] - v[1]), -.7071068 * (v[0] + v[1]), v[2]], m2h = v => [.7071068 * (v[0] - v[1]), -.7071068 * (v[0] + v[1]), v[2]];
  const H0 = () => M3.REST.handL, bones = (() => { let B; return () => B || (B = FN.map((f, i) => { const J = [0, 1, 2].map(k => vsub(M3.REST[f + k + 'L'], H0())); return [...J, h2m('L', TIP[i])]; })); })();
  /* the same turning rules as rig3.js, for the left hand; the right hand is its mirror */
  function chain(i, e, s) { const B = bones()[i], A = RG3.AR.L, out = [B[0]]; let q; if (i < 4) { const an = SPLAY[i], ax = vnorm(vadd([0, 0, Math.cos(an)], vmul(A.u0, -Math.sin(an)))); q = qax(A.h0, an * (1 - s) * .86); for (let k = 0; k < 3; k++) { q = qmul(q, qax(ax, -e[k])); out.push(vadd(out[k], qrot(q, vsub(B[k + 1], B[k])))); } } else { q = qmul(qax(A.u0, e[0] * 1.15), qax(A.h0, -e[2] * .6)); out.push(vadd(out[0], qrot(q, vsub(B[1], B[0])))); for (const k of [1, 2]) { q = qmul(q, qax(A.h0, e[1] * [.75, .95][k - 1])); out.push(vadd(out[k], qrot(q, vsub(B[k + 1], B[k])))); } } return out.map(m2h); }
  const segGap = (sdf, P, R, k) => { let g = 1e9; for (let j = 0; j <= 5; j++) { const u = j / 5; g = Math.min(g, sdf(vlerp(P[k], P[k + 1], u)) - lerp(R[k], R[k + 1], u)); } return g; };
  const descend = (cost, x, lo, hi, st) => { let b = cost(x), s = st.slice(); for (let n = 0; n < 90 && Math.max(...s) > .004; n++) { let hit = 0; for (let i = 0; i < x.length; i++) for (const d of [1, -1]) { const y = x.slice(); y[i] = clamp(y[i] + d * s[i], lo[i], hi[i]); const c = cost(y); if (c < b - 1e-7) { b = c; x = y; hit = 1; break; } } if (!hit) s = s.map(v => v * .55); } return [x, b]; };
  /* W[i] = how much each part of finger i should touch: [near, middle, tip]; 0 = only keep out of it. rest = angles it would like otherwise */
  function fit(o) { const sp = o.s ?? .15, W = o.touch, soft = o.soft ?? .5, J = [], placed = [], err = []; for (const i of [0, 1, 2, 3, 4]) { const th = i === 4, w = W[i], R = RAD[i], like = (o.like && o.like[i]) || (th ? [.8, .3, 0] : [.5, .6, .35]);
      const cost = e => { const P = chain(i, e, sp); let c = 0; for (let k = 0; k < 3; k++) { const g = segGap(o.sdf, P, R, k) + soft; c += g < 0 ? 30 * g * g : w[k] * g * g; } for (const [Q, r] of placed) for (let k = th ? 1 : 0; k < 3; k++) for (let m = 0; m < 3; m++) { let d = 1e9; for (let a = 0; a <= 3; a++) for (let b = 0; b <= 3; b++) d = Math.min(d, vlen(vsub(vlerp(P[k], P[k + 1], a / 3), vlerp(Q[m], Q[m + 1], b / 3))) - lerp(R[k], R[k + 1], a / 3) - lerp(r[m], r[m + 1], b / 3)); if (d < -1.2) c += (th ? 12 : 4) * (d + 1.2) ** 2; } if (th && o.thumb) { const q = o.thumb; c += (q.w ?? .06) * vdot(vsub(P[3], q.at), vsub(P[3], q.at)); } for (let k = 0; k < 3; k++) c += .35 * (e[k] - like[k]) ** 2; if (!th) c += .5 * Math.max(0, e[2] - e[1] * 1.05 - .1) ** 2 * 6; return c; };
      const lo = th ? [-.1, -.35, -.8] : [-.25, 0, 0], hi = th ? [1.75, 1.1, .9] : [1.5, 1.85, 1.2]; let best = null; for (const k of [0, .35, .7, 1.05]) for (const m of th ? [-.4, 0, .4] : [0]) { const x0 = th ? [.3 + k * 1.2, .1 + k * .4, m] : [k * 1.1, k * 1.3, k * .7], r = descend(cost, x0.map((v, q) => clamp(v, lo[q], hi[q])), lo, hi, [.25, .25, .25]); if (!best || r[1] < best[1]) best = r; }
      const P = chain(i, best[0], sp); placed.push([P, R]); J.push(best[0]); err.push([0, 1, 2].map(k => +segGap(o.sdf, P, R, k).toFixed(2))); }
    return { c: o.c, y: o.y, z: o.z, fing: { c: J.slice(0, 4).map(e => e[0] / 1.45), t: J[4], s: sp, j: J.slice(0, 4), hold: 1 }, err, pts: placed.map(q => q[0]) }; }
  const cyl = (c, y, r) => v => { const d = vsub(v, c), a = vdot(d, y); return vlen(vsub(d, vmul(y, a))) - r; };
  const torus = (c, n, R, r) => v => { const d = vsub(v, c), a = vdot(d, n), b = vlen(vsub(d, vmul(n, a))); return Math.hypot(b - R, a) - r; };
  const once = f => { let v; return () => v || (v = f()); }, fr = (y, z) => { y = vnorm(y); z = vnorm(vsub(z, vmul(y, vdot(y, z)))); return [y, z]; };
  const lib = {
    /* power grip: the handle lies across the palm, four fingers close round it, the thumb closes over the front */
    handle: once(() => { const [y, z] = fr([.2, .02, 1], [0, 1, 0]), c = [22.5, 11.2, 0]; return fit({ sdf: cyl(c, y, 4.8), c, y, z, touch: [[1, 1, 1], [1, 1, 1], [1, 1, 1], [.6, 1, 1], [0, .5, 1]], like: [[1, 1.3, .8], [1, 1.3, .8], [1, 1.3, .8], [1, 1.3, .8], [1, .5, 0]], thumb: { at: [30, 19, 15], w: .02 }, s: .1 }); }),
    /* the same for something thicker, like a torch */
    bar: once(() => { const [y, z] = fr([.12, .02, 1], [0, 1, 0]), c = [24, 13.4, 0]; return fit({ sdf: cyl(c, y, 7), c, y, z, touch: [[1, 1, 1], [1, 1, 1], [1, 1, 1], [.6, 1, 1], [0, .5, 1]], like: [[.8, 1.2, .7], [.8, 1.2, .7], [.8, 1.2, .7], [.8, 1.2, .7], [1, .5, 0]], thumb: { at: [32, 23, 13], w: .02 }, s: .1 }); }),
    /* tripod: thumb against index and middle, the way anyone holds a straw or a pencil */
    straw: once(() => { const [y, z] = fr([.28, -.1, 1], [0, 1, 0]), c = [41, 19, 10]; return fit({ sdf: cyl(c, y, 2.1), c, y, z, touch: [[0, 0, 2], [0, 0, 2], [0, 0, 0], [0, 0, 0], [0, 0, 2]], like: [[.62, .6, .3], [.66, .62, .3], [.8, .9, .5], [.85, 1, .55], [.7, .15, 0]], thumb: { at: [39, 25, 15], w: .03 }, s: .35 }); }),
    /* a ring held by its edge: fingers on one face, thumb on the other */
    ring: once(() => { const [z, y] = fr([.1, 1, .25], [1, 0, .5]), c = [55, 17, 9]; return fit({ sdf: torus(c, z, 12, 6.4), c, y, z, touch: [[0, 0, 2], [0, 0, 2], [0, 0, 1.4], [0, 0, 0], [0, 0, 2]], like: [[.2, .3, .2], [.2, .3, .2], [.35, .4, .25], [.5, .5, .3], [.8, .1, 0]], thumb: { at: [40, 27, 14], w: .02 }, s: .35 }); }),
    /* a flat edge, like the brim of a cap: fingers underneath, thumb on top */
    brim: once(() => { const [y, z] = fr([0, 1, .12], [1, 0, 0]), c = [44, 16, 8]; return fit({ sdf: v => Math.max(Math.abs(vdot(vsub(v, c), y)) - 1.5, 33 - v[0]), c, y, z, touch: [[0, 0, 2], [0, 0, 2], [0, 0, 2], [0, 0, 1], [0, 0, 2]], like: [[.3, .3, .2], [.3, .3, .2], [.32, .32, .2], [.35, .35, .2], [.7, .1, 0]], thumb: { at: [42, 21, 14], w: .02 }, s: .3 }); }),
  };
  const q0 = (s, g) => qfrom([0, 1, 0], [0, 0, 1], h2m(s, g.y), h2m(s, g.z)), wrist = (s, g, at, G) => { const A = RG3.AR[s]; return { at: vsub(at, qrot(G, h2m(s, g.c))), dir: qrot(G, A.u0), palm: vmul(qrot(G, A.h0), s === 'L' ? -1 : 1) }; };
  const reach = (s, g, at, q) => wrist(s, g, at, qmul(q, qinv(q0(s, g))));
  const aim = (s, g, at, axis, palm) => { const y = vnorm(axis), pm = h2m(s, [0, 1, 0]), ym = h2m(s, g.y); return wrist(s, g, at, qfrom(ym, pm, y, vnorm(vsub(palm, vmul(y, vdot(palm, y)))))); };
  const held = (X, s, g) => { const k = RG3.IX['hand' + s]; return { at: vadd(X.P[k], qrot(X.G[k], h2m(s, g.c))), q: qmul(X.G[k], q0(s, g)) }; };
  /* bring a wrist target to another one, u = 0..1 */
  const blend = (a, b, u) => u <= 0 || !b ? a : u >= 1 || !a ? b : { ...b, at: vlerp(a.at, b.at, u), dir: vnorm(vlerp(a.dir, b.dir, u)), palm: vnorm(vlerp(a.palm, b.palm, u)) };
  /* world positions of the finger tips (index to thumb) and three points on the palm, for contact patches and props */
  const touch = (X, s) => { const sg = v => s === 'L' ? v : [-v[0], v[1], v[2]], o = (n, h) => { const j = RG3.IX[n + s], r = vadd(M3.REST.handL, h2m('L', h)); return vadd(X.P[j], qrot(X.G[j], sg(vsub(r, M3.REST[n + 'L'])))); }; return { tips: FN.map((f, i) => o(f + 2, [TIP[i][0] - 1, TIP[i][1] + RAD[i][3], TIP[i][2]])), palm: [[8, 7, 8], [8, 6.5, -7], [24, 6, -1]].map(h => o('hand', h)) }; };
  return { ...lib, fit, reach, aim, held, blend, touch, h2m, chain, RAD, cyl, torus };
})();

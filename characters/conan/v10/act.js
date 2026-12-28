/* CONAN V10 acting: the small things that keep a still face alive. Load after engine/stage/perform7.js. The calls stay the same; P10.on = 0 gives the V9 performance back.
   eyes    a held look is never frozen: every .5 to 1.8 s the eyes make a tiny jump, as they do when a person looks at something. A deadpan switches it off: still: [[from, to], ...], per shot or for the whole film in P10.still
   lids    go with the eyes: lower when he looks down, wider when he looks up
   smile   pushes the cheeks up under the lower lids
   breath  the chest fills forwards and sideways, not only the shoulders up
   feet    where a shoe meets the ground there is a small dark spot that fades as the foot leaves it (skip it with contact: 0)
   cap     trails a degree or two behind a quick move of the head, then settles */
const P10 = { on: 1, eyes: .05, cap: .0075,
  /* a soft dark spot, w and h are half sizes */
  spot: (x, y, w, h, a = .3) => { if (a <= 0) return; const g = ctx.createRadialGradient(0, 0, 0, 0, 0, 1); g.addColorStop(0, `rgba(20,10,14,${a})`); g.addColorStop(.55, `rgba(20,10,14,${a * .6})`); g.addColorStop(1, 'rgba(20,10,14,0)'); ctx.save(); ctx.translate(x, y); ctx.scale(w, h); ctx.fillStyle = g; ctx.fillRect(-1, -1, 2, 2); ctx.restore(); } };
{ const breath = (t, s, k) => { const P = 3.7, n = Math.floor(t / P + s * .37), u = ((t / P + s * .37) % 1 + 1) % 1, a = .8 + .35 * hash(n + s); return k * a * (u < .36 ? P7.q5(u / .36) : u < .84 ? 1 - P7.q5((u - .36) / .48) : 0); };      // the same breath as P7.idle
  const jump = (t, s) => { const per = 1.17, n = Math.floor(t / per), v = i => [(hash(i * 5.3 + s) - .5) * 2, (hash(i * 8.9 + s * 2.1) - .5) * 1.3], a = v(n), b = v(n + 1), u = P7.q5(clamp((t - (n + .12 + .74 * hash(n * 3.1 + s * 1.7)) * per) / .055)); return [lerp(a[0], b[0], u), lerp(a[1], b[1], u)]; };
  const hero_ = hero; hero = function (p, s, o = {}) { if (!P10.on || !s.face || s.face.blank) return hero_(p, s, o); const t = s.t || 0, F = { ...s.face }, sd = o.seed || 0;
    if (!(o.still || P10.still || []).some(([a, b]) => t > a && t < b)) { const e = jump(t, sd + 1), k = P10.eyes * (o.eyeLife ?? 1); F.lx = clamp((F.lx || 0) + e[0] * k, -1.05, 1.05); F.ly = clamp((F.ly || 0) + e[1] * k, -1.05, 1.05); }
    const dn = clamp(F.ly || 0, -1, 1), lid = F.lid || 0; if (dn > 0) F.lid = lid + (1 - lid) * .2 * dn; else F.eye = (F.eye ?? 1) * (1 - .05 * dn);
    const sm = clamp(((F.sm ?? .5) - .5) / .4) * (F.grit ? 0 : 1); F.cheek = Math.max(F.cheek || 0, sm); F.low = Math.max(F.low || 0, .17 * sm);
    const h = s.sway && s.sway.hair; if (h && !s.noCap && !s.suit && P10.cap && !(p.q && p.q.cap)) p = { ...p, q: { ...p.q, cap: qe(h[2] * P10.cap - Math.abs(h[1]) * P10.cap * .5, 0, -h[0] * P10.cap) } };
    const under = o.shadow === 0 || o.contact === 0 ? o.under : (X, pr) => { screenSpace(); for (const k of ['footL', 'footR']) { const q = X.P[RG3.IX[k]], up = Math.max(0, q[1] - M3.REST[k][1]), j = pr.pt([q[0], 0, q[2] + 9]); P10.spot(j[0], j[1], 25 * s.s * (1 + up * .012), 6.5 * s.s, .62 * clamp(1 - up / 34)); } if (o.under) o.under(X, pr); };
    return hero_(p, { ...s, face: F }, { ...o, under }); };
  const perform_ = perform7; perform7 = function (t, fn, s, o = {}) { return perform_(t, fn, { t, breath: breath(t, o.seed || 0, o.idle ?? 1), ...s }, o); }; }

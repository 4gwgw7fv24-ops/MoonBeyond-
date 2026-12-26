/* Scene 5 test, 10 s. One idea per shot.
   A 0-2.3 sunlight hits an apple, the red part bounces to his eye   B 2.3-4.5 inside the eye: the image lands upside down on the retina
   C 4.5-7.0 side by side: normal, and time stopped                  D 7.0-10 what he sees (nothing), what we see (him, waving at nothing) */
const rc = (x, y, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(x, y, w, h); };
const T0 = 4.72, RED = '#FF4B3A', SUNL = '#FFD84D', LEAF = '#59C257', NAVY = '#0E1B2E';
const pathAt = (P, u) => { let L = 0; const d = P.slice(1).map((q, i) => hypot(q[0] - P[i][0], q[1] - P[i][1])); const T = d.reduce((a, b) => a + b, 0); let s = clamp(u) * T; for (let i = 0; i < d.length; i++) { if (s <= d[i] || i === d.length - 1) { const k = s / d[i]; return [lerp(P[i][0], P[i + 1][0], k), lerp(P[i][1], P[i + 1][1], k), atan2(P[i + 1][1] - P[i][1], P[i + 1][0] - P[i][0])]; } s -= d[i]; } };
/* a photon: one drawn packet, always the same shape, so it is recognised in every shot */
function photon(x, y, c, k = 1, a = 0) { glow(x, y, 46 * k, c, .75); at(x, y, a, k, () => { const P = new Path2D(); for (let i = -20; i <= 20; i++) { const q = i / 20, y_ = sin(q * PI * 2.6) * 11 * cos(q * PI / 2); i === -20 ? P.moveTo(q * 30, y_) : P.lineTo(q * 30, y_); } line(P, '#0A0706', 13); line(P, c, 7); line(P, '#FFFFFFB0', 2.4); }); }
function stream(P, t, o) { /* o: c, n per path, v path/sec, t0 start, hold time, k */ const m = min(t, o.hold ?? 99), h = (m - o.t0) * o.v; for (let i = 0; i < 60; i++) { const u = h - i / o.n; if (u < 0) break; if (u > 1) continue; const p = pathAt(P, u); ctx.globalAlpha = clamp(u * 14) * clamp((1 - u) * 14); photon(p[0], p[1], o.c, o.k || 1, p[2]); ctx.globalAlpha = 1; } }
function apple(x, y, k, dark = 0) { at(x, y, 0, k, () => { const B = smooth([[0, -62], [44, -78], [88, -46], [84, 24], [44, 80], [0, 72], [-44, 80], [-84, 24], [-88, -46], [-44, -78]]); shade(B, '#E8402F', '#B02A22', -14, -14, '#FF8A6B', 6, 6); line(B, '#0A0706', 8); fill(smooth([[-58, -40], [-34, -56], [-30, -30], [-52, -8]]), '#FFC2AC'); line(smooth([[2, -58], [6, -88], [18, -112]], false), '#0A0706', 17); line(smooth([[2, -58], [6, -88], [18, -112]], false), '#7A4A2B', 9); const L = smooth([[16, -92], [40, -128], [88, -132], [72, -98], [40, -84]]); ink(L, LEAF, 6); }); }
function tag(s, x, y, size = 50, c = '#FFFFFF', bg = '#0A0706', al = 'center', a = 1) { if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.font = `800 ${size}px "Bricolage Grotesque"`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; const w = ctx.measureText(s).width + size * .9, X = al === 'left' ? x + w / 2 : al === 'right' ? x - w / 2 : x, z = .9 + .1 * E.out(clamp(a)); ctx.translate(X, y); ctx.scale(z, z); fill(rr(-w / 2, -size * .72, w, size * 1.44, size * .34), bg); ctx.fillStyle = c; ctx.fillText(s, 0, size * .05); ctx.restore(); }
const lead = (x0, y0, x1, y1, a) => { if (a <= 0) return; const P = new Path2D(`M${x0},${y0} L${lerp(x0, x1, a)},${lerp(y0, y1, a)}`); line(P, '#0A0706', 11); line(P, '#FFFFFF', 5); if (a > .95) { ink(ell(x1, y1, 10), '#FFFFFF', 5); } };
/* ---------------- A: the kitchen counter ---------------- */
const EYE = [752, 694]; /* measured: his leading pupil at this pose */
const lk = actor({ x: 848, y: 2170, s: 3.9, seed: 8, init: { yaw: -.62, hyaw: -.86, lx: -.75, ly: .35 } }); lk.noAuto().blink(.55).face(0, 'curious').look(1.38, -.8, .5).k('hp', [1.4, .2, .2]).face(1.5, 'delighted', .16).k('op', [1.56, 5, .1]);
const LK = lk.build(0, 3);
const SUNP = [[150, 250], [300, 1130]];
function shotA(t) {
  const z = seg(t, 1.9, 2.32, E.in), cx = lerp(540, EYE[0], seg(t, 1.86, 2.2, E.io)), cy = lerp(930, EYE[1], seg(t, 1.86, 2.2, E.io)), k = 1 + .04 * t + pow(z, 2) * 16;
  screenSpace(); ctx.translate(540, 960); ctx.scale(k, k); ctx.translate(-cx, -cy);
  rc(-300, -300, 1700, 2600, '#F6D08F'); for (let i = 0; i < 12; i++) rc(-260 + i * 150, -300, 60, 1650, '#F1C47C');
  ink(rr(-60, 60, 440, 560, 10), '#8FD0EC', 9); fill(ell(150, 250, 84), '#FFF9DC'); glow(150, 250, 330, '#FFE27A', .9); rc(-60, 500, 440, 116, '#8CC173'); rc(154, 380, 12, 240, '#FFF7E2'); rc(-60, 372, 440, 12, '#FFF7E2'); line(rr(-60, 60, 440, 560, 10), '#0A0706', 9); ink(rr(-90, 612, 500, 30, 6), '#FFF1D0', 7);
  ctx.globalAlpha = .5; fill(ptsPoly([[60, 640], [330, 640], [470, 1230], [130, 1230]]), '#FFF0B8'); ctx.globalAlpha = 1;
  const p = LK(t); at(0, 0, 0, 1, () => lit(() => conan(p), { rim: [['#FFF1C4', -9, 5, .4]] }));
  rc(-300, 1236, 1700, 900, '#C98A55'); rc(-300, 1228, 1700, 12, '#0A0706'); rc(-300, 1290, 1700, 9, '#A66C3D'); ctx.globalAlpha = .3; fill(ell(330, 1246, 150, 16), '#4A2A1A'); ctx.globalAlpha = 1; apple(300, 1160, 1.02);
  stream(SUNP, t, { c: SUNL, n: 3.2, v: 1.9, t0: .12, k: 1.25 }); if (t > .64) stream([[322, 1100], EYE], t, { c: RED, n: 2.2, v: 1.75, t0: .66, k: 1.25 });
  burst(312, 1104, t, .64, 7, 40, 120, RED, 11, .3); burst(EYE[0], EYE[1], t, 1.24, 8, 34, 92, RED, 9, .26);
  screenSpace(); const b = seg(t, 2.1, 2.3, E.in); if (b > 0) { ctx.globalAlpha = 1; fill(ell(540, 960, b * 1250), '#0A0C14'); }
}
/* ---------------- the eye, cut in half. Local units: eyeball radius 200, light enters from the left ---------------- */
const APX = -600, NOD = -118, RX = 176, IMG = y => -y * (RX - NOD) / (NOD - APX) * 1.12;
function eyeCut(x, y, k, t, o) {
  const fz = o.freeze ?? 99, ft = t > fz, dec = ft ? exp(-(t - fz) * 3.4) : 1, arr = seg(t, o.t0 + .62, o.t0 + .95), I = arr * dec;
  at(x, y, 0, k, () => {
    const ball = ell(0, 0, 200), cor = smooth([[-172, -104], [-216, -58], [-232, 0], [-216, 58], [-172, 104], [-140, 0]]);
    /* optic nerve */ const N = ribbon(smoothPts([[176, 60], [240, 96], [330, 110]]), u => 34 - u * 6); line(N, '#0A0706', 16); fill(N, '#E7B36B'); if (I > .05 && !ft) for (let i = 0; i < 3; i++) { const u = (t * 2.4 + i / 3) % 1; glow(lerp(190, 330, u), lerp(68, 110, u), 34, '#FFF2A8', .9 * I); }
    ink(cor, '#CDEBF6', 9); fill(ball, '#0A0706'); fill(ell(0, 0, 191), '#F5EFE4'); const IN = ell(0, 0, 170); fill(IN, ft ? '#17223A' : '#2A3B5E'); 
    /* the retina is a lining, lit only where light lands */ const RP = new Path2D(); RP.arc(0, 0, 176, -1.25, 1.25); line(RP, '#C9584E', 17); ctx.globalAlpha = .8 * I; const RG = new Path2D(); RG.arc(0, 0, 176, -.42, .42); line(RG, '#FFD9A0', 17); ctx.globalAlpha = 1;
    /* pupil gap between two iris blocks */ fill(ell(-176, 0, 30, 52), '#FFFFFF00'); for (const e of [-1, 1]) ink(rr(-172, e > 0 ? 42 : -108, 26, 66, 10), '#2F83D6', 6); ink(ell(-122, 0, 26, 62), '#BFE6F7', 6); fill(ell(-128, -16, 8, 24), '#FFFFFF');
    /* rays: top of the apple goes to the bottom of the image, and the other way round */
    const top = -112, bot = 74; if (o.rays) for (const [y0, c] of [[top, LEAF], [bot, RED]]) { const y1 = IMG(y0), P = [[APX + (y0 < 0 ? 60 : 40), y0], [NOD, y0 * .13], [RX - 10, y1]]; ctx.globalAlpha = .4; line(ptsLine(P), c, 6); ctx.globalAlpha = 1; stream(P, t, { c, n: 4.2, v: .95, t0: o.t0, hold: fz, k: .95 }); }
    /* the image */ if (I > .02) { ctx.save(); ctx.globalAlpha = I; glow(RX - 40, 6, 120, '#FFB37A', .55 * I); ctx.translate(RX - 46, (IMG(top) + IMG(bot)) / 2 + 8); ctx.scale(.52, -.62); apple(0, 0, 1); ctx.restore(); }
    apple(APX, 0, 1); });
}
const smoothPts = p => { const o = []; for (let i = 0; i <= 14; i++) { const u = i / 14, a = [lerp(p[0][0], p[1][0], u), lerp(p[0][1], p[1][1], u)], b = [lerp(p[1][0], p[2][0], u), lerp(p[1][1], p[2][1], u)]; o.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u)]); } return o; };
const camE = kamera([760, 620, 1.32], [[2.9, 600, 640, 1.06, .6], [3.98, 540, 960, 1, .5]], { f: 2.6, z: .9, guncang: [[T0, 14, 8]], sampai: 8 });
function shotBC(t) {
  const cam = camE(t); screenSpace(); rc(0, 0, W, H, NAVY);
  layer(cam, 1, [540, 960], () => {
    rc(-400, -400, 1900, 1320, '#1B3352'); rc(-400, 920, 1900, 1440, '#101C30'); rc(-400, 912, 1900, 16, '#0A0706');
    eyeCut(700, 590, .98, t, { t0: 1.7, rays: 1 }); const lo = seg(t, 4.1, 4.4); if (lo > 0) eyeCut(700, 1270, .98 * (.9 + .1 * E.out(lo)), t, { t0: 1.7, rays: 1, freeze: T0 }); if (lo < 1) { ctx.globalAlpha = 1 - lo; rc(-400, 928, 1900, 1440, '#101C30'); ctx.globalAlpha = 1; }
    const la = seg(t, 2.75, 3.0, E.out), lb = seg(t, 3.15, 3.4, E.out), out = 1 - seg(t, 3.95, 4.12); if (out > 0) { ctx.globalAlpha = out; lead(570, 838, 580, 672, la * out); tag('LENS', 570, 846, 52, '#0A0706', '#BFE6F7', 'center', la * out); lead(880, 300, 852, 500, lb * out); tag('RETINA', 860, 282, 52, '#FFFFFF', '#C9483E', 'center', lb * out); ctx.globalAlpha = 1; }
    const hd = seg(t, 4.45, 4.7, E.out); tag('NORMAL', 540, 330, 66, '#0A0706', '#FFD84D', 'center', hd); tag('TIME STOPPED', 540, 1010, 66, '#0A0706', '#9CD4F5', 'center', seg(t, T0, T0 + .12, E.out));
    const nx = seg(t, 5.95, 6.2, E.out); tag('IMAGE LANDS', 700, 846, 46, '#FFFFFF', '#2F8F4E', 'center', nx); tag('NOTHING LANDS', 700, 1522, 46, '#FFFFFF', '#C9483E', 'center', nx); ctx.globalAlpha = nx * .8; if (nx > 0) text('thought experiment', 540, 1608, 40, '#9FB6CC'); ctx.globalAlpha = 1;
  });
  /* frost flash on the lower half at the stop */ const q = (t - T0) / .3; if (q > 0 && q < 1) { screenSpace(); ctx.globalAlpha = .6 * (1 - q); rc(0, 920, W, 1000, '#DFF3FF'); ctx.globalAlpha = 1; }
  if (t < 2.5) { screenSpace(); const P = new Path2D(); P.rect(0, 0, W, H); P.addPath(ell(540, 960, max(.1, seg(t, 2.3, 2.5, E.out) * 1200))); ctx.fillStyle = '#0A0C14'; ctx.fill(P, 'evenodd'); }
  /* the dark spreads out of the unlit eye */ const d = seg(t, 6.75, 7.1, E.in); if (d > 0) { screenSpace(); fill(ell(860, 1270, d * 1750), '#020308'); }
}
/* ---------------- D: in the dark ---------------- */
const dk = actor({ x: 540, y: 2330, s: 4.3, seed: 9 }); dk.noAuto().blink(8.12, 9.62).face(7, 'confused').look(7.95, -.9, .1).look(8.15, .8, -.2).look(8.42, .3, .1).hand('R', 8.28, 46, -44, 'buka', .22, { z: 2 }).k('hRx', [8.55, 22, .11], [8.72, 58, .11], [8.89, 22, .11], [9.06, 50, .11]).k('rR', [8.55, -.3, .1], [8.72, .3, .1], [8.89, -.3, .1], [9.06, 0, .1]).face(9.12, 'shocked', .1).k('op', [9.2, 6, .1]).look(9.12, 0, 0).face(9.42, 'deadpan', .14).look(9.42, 0, 0).drop('R', 9.3, .3);
const DK = dk.build(6.8, 10.1);
function shotD(t) { screenSpace(); rc(0, 0, W, H, '#020308'); const p = DK(t), vis = seg(t, 8.0, 8.35);
  if (vis > 0) { glow(540, 900, 800, '#16304F', .55 * vis); }
  ctx.save(); if (t >= 7.94) { screenSpace(); ctx.globalAlpha = 1; lit(() => conan(p), { tint: ['#081A33', 1 - .14 * vis], rim: [['#8CCBFA', -9, 6, .95 * vis]] }); const h = CONAN_PT.whead; screenSpace(); if (h) { const K = 4.3, ey = h[1] - 34.6 * K, ex = h[0]; const cl = new Path2D(); for (const e of [-1, 1]) cl.addPath(ell(ex + e * 11.7 * K + p.hyaw * 20, ey, 9.4 * K, 7.4 * K)); const hand_ = CONAN_PT.whR && p.hR; ctx.save(); ctx.clip(cl); if (hand_) { const n = new Path2D(); n.rect(-999, -999, 3999, 3999); n.addPath(ell(CONAN_PT.whR[0] + cos(CONAN_PT.aR) * 100, CONAN_PT.whR[1] + sin(CONAN_PT.aR) * 100, 112, 112)); ctx.clip(n, 'evenodd'); } conan({ ...p, hR: null }); ctx.restore(); } } ctx.restore();
  tag('WHAT HE SEES', 540, 420, 64, '#FFFFFF', '#1A2436', 'center', seg(t, 7.12, 7.26, E.out) * (1 - seg(t, 7.86, 7.98))); tag('WHAT WE SEE', 540, 420, 64, '#0A0706', '#9CD4F5', 'center', seg(t, 8.0, 8.14, E.out)); }
const capY = t => t > 4 ? 200 : 1500;
function lightTest(t) { if (t < 2.3) shotA(t); else if (t < 7.1) shotBC(t); else shotD(t); vignette(.18); }

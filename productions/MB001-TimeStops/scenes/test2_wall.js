/* TEST 2, immovable air. Side view for the run and the hit; then the camera is on the other side of the air he hit. */
const G2 = 1560, WX = 836;
const c2 = actor({ x: 330, y: G2, s: 1.72, seed: 9, fL: -26, fR: 24, dL: .7, dR: 1, xf: t => t < 2.24 ? 330 : t < 2.86 ? lerp(330, 836 - 198, pow((t - 2.24) / .62, 1.3)) : lerp(836 - 198, 836 - 84, E.out(clamp((t - 2.86) / .06))), init: { yaw: .75, hyaw: .1 } }); c2.noAuto().blink(.55);
c2.face(0, 'smug').look(0, 0, 0).hand('L', -.5, -54, 104, 'genggam', .1, { z: 1, r: -.5 }).hand('R', -.5, 50, 104, 'genggam', .1, { z: .5, r: .5 });
/* he looks at us, then at where he is going */
/* limbers up from the first frame: neck left, neck right, shoulders */ c2.k('hr', [.02, -.15, .16], [.26, .15, .18], [.5, 0, .16]).k('py', [.02, -3, .14], [.2, 1, .12], [.34, -3, .12], [.5, 1, .14]).k('chest', [.04, .03, .16], [.28, -.03, .18], [.5, 0, .14]);
c2.turn(.72, .95, 0, 1).face(.86, 'determined', .16).k('baL', [1.0, .36, .1]).k('baR', [1.0, .36, .1]);
/* anticipation: foot scrapes back, weight goes back and down, a second little dig */
c2.foot('L', 1.12, 1.5, -92, { h: 5, dir: .85, r: .38 }).k('py', [1.12, -30, .34], [1.86, -22, .1], [1.98, -38, .16]).k('px', [1.12, -26, .36], [1.98, -36, .16]).k('chest', [1.14, .3, .34], [1.98, .38, .16]).k('hip', [1.14, .08, .3]);
c2.hand('L', 1.14, 44, 66, 'genggam', .34, { z: 1 }).hand('R', 1.18, -52, 84, 'genggam', .34, { z: 0 }).k('hr', [1.2, -.12, .3]).k('hp', [1.2, .15, .3]);
c2.foot('R', 1.72, 1.9, 26, { h: 9, dir: 1 }).cap(1.9, 2, 0);
/* launch: three strides, body well ahead of the feet */
const LA_ = 2.24, HIT = 2.86, X1 = WX - 168;
c2.k('py', [LA_, 2, .1]).k('px', [LA_, 14, .14]).k('chest', [LA_, .34, .12]).k('hip', [LA_, .16, .12]);
c2.foot('L', LA_ - .02, LA_ + .2, 100, { h: 34, dir: .9 }).foot('R', LA_ + .12, LA_ + .4, 196, { h: 36, dir: 1 }).foot('L', LA_ + .32, HIT + .02, 236, { h: 34, dir: .9 });
c2.hand('L', LA_, -58, 74, 'genggam', .14, { z: 1 }).hand('R', LA_, 62, 58, 'genggam', .14, { z: 0 }).hand('L', LA_ + .2, 60, 56, 'genggam', .16, { z: 1 }).hand('R', LA_ + .2, -54, 76, 'genggam', .16, { z: 0 }).hand('L', LA_ + .4, -40, 70, 'genggam', .16, { z: 1 }).hand('R', LA_ + .4, 58, 60, 'genggam', .14, { z: 0 });
/* hit: face first, then chest, then arms and legs arrive late. The cap keeps going a little, then remembers the air is there */
c2.k('chest', [HIT, -.06, .05]).k('hip', [HIT, .1, .06]).k('px', [HIT, 0, .05]).k('hr', [HIT, -.03, .04]).k('hsx', [HIT, .74, .04], [HIT + .2, .82, .12]).k('hsy', [HIT, 1.17, .04], [HIT + .2, 1.1, .12]).k('kx', [HIT, .84, .05], [HIT + .22, .9, .14]).k('ky', [HIT, 1.07, .05], [HIT + .22, 1.03, .14]).face(HIT, 'shocked', .04, 0).k('lid', [HIT, .8, .03], [HIT + .22, 0, .1]).k('capX', [HIT, 10, .05], [HIT + .16, 0, .2]).k('capY', [HIT, 16, .07], [HIT + .2, 0, .14]).k('capR', [HIT, .3, .05], [HIT + .2, 0, .14]);
c2.hand('L', HIT + .02, 6, -26, 'palm', .07, { z: 1 }).hand('R', HIT + .03, 10, 26, 'palm', .07, { z: 0 }).foot('R', HIT, HIT + .16, 232, { h: 60, dir: 1, r: -.5, y: -46 });
const P2 = c2.build(0, 4);
/* the other side of the air */
const c3 = actor({ x: 540, y: 3080, s: 6.2, seed: 4, init: { press: 1, sm: -.2, w: 10, op: 8, tw: 1, mx: 8, my: 3, eye: 1.12, mr: .16 } }); c3.noAuto().blink(6.98, 8.72);
c3.k('hr', [3.2, .1, .1]).hand('L', 3.1, -74, -66, 'palm', .05, { z: 2, v: -1 }).hand('R', 3.1, 77, -34, 'palm', .05, { z: 2, v: -1 });
c3.k('brL', [3.2, 6, .1]).k('brR', [3.2, 2, .1]).k('baL', [3.2, -.25, .1]).k('baR', [3.2, -.2, .1]).look(3.2, -.5, -.6).look(3.78, .8, .1, .05).look(4.2, 0, .0, .06).k('pup', [3.2, .7, .1]);
/* slides down in little sticks and slips, out of frame */
const SL = [[4.62, 3210, .16], [4.92, 3260, .1], [5.12, 3480, .24], [5.46, 3540, .12], [5.66, 4500, .42]]; c3.k('y', ...SL).k('hr', [4.6, .14, .3], [5.1, .2, .3]).k('lid', [4.6, .4, .3]).look(4.9, 0, -.8, .3);
/* back up: eyes first. No longer pressed. Then the cap comes home */
c3.k('press', [6.1, 0, .05]).k('hr', [6.1, 0, .05]).face(6.12, 'deadpan', .05).k('w', [6.2, 12, .05]).k('mx', [6.12, 0, .05]).k('my', [6.12, 0, .05]).k('mr', [6.12, 0, .05]).k('y', [6.4, 3560, .5], [7.42, 3190, .34]).k('lid', [6.2, .1, .1], [7.7, .46, .16]).look(6.4, 0, 0, .1).look(6.72, .1, -1, .06).look(7.3, 0, 0, .08).drop('L', 5.9, .1).drop('R', 5.9, .1);
c3.k('hsy', [7.2, .9, .04], [7.27, 1.04, .08], [7.4, 1, .12]).k('hsx', [7.2, 1.06, .04], [7.4, 1, .12]).k('py', [7.2, -8, .05], [7.32, 0, .2]);
/* checks. Tink, tink. Yes, still there */
c3.look(8.0, .6, .2, .06).hand('R', 7.98, 68, -30, 'tunjuk', .3, { z: 2, r: .6, v: 1 }).k('hRy', [8.34, -46, .07], [8.43, -30, .09], [8.58, -46, .07], [8.67, -30, .09]).look(8.86, 0, 0, .06).face(8.95, 'resigned', .2).look(8.98, 0, .02, .05).k('py', [9.0, -7, .4]).drop('R', 9.1, .5).k('hp', [9.05, .15, .4]);
const P3 = c3.build(3, 10.2, null), CAPT = [4.62, 6.98, 7.2];
/* air: rows of paired molecules that never move. Only drawn near him, and only while it matters */
const AIR2 = [...Array(150).keys()].map(i => [(i % 5) * 60 + (floor(i / 5) % 2) * 30 + (hash(i) - .5) * 16, floor(i / 5) * 58 + (hash(i * 3) - .5) * 14, hash(i * 7) * PI, hash(i * 5) > .79]);
function side2(t) {
  screenSpace(); ctx.fillStyle = vgrad(0, 1600, '#F7C873', '#FCE9BE'); ctx.fillRect(0, 0, W, H); const h = t > HIT ? exp(-(t - HIT) * 7) * 22 : 0, cz = 1.2 + .08 * seg(t, 1.1, 2.1, E.sine), cx = lerp(480, 660, seg(t, 1.9, 2.8, E.sine));
  ctx.translate(540 + wob(t, 3, 14) * h, 1000 + wob(t, 5, 16) * h); ctx.scale(cz, cz); ctx.translate(-cx, -1130);
  /* a plain street line-up, flat and pale so he reads in silhouette */
  for (const [x, w, y, c] of [[-260, 330, 640, '#F2B65E'], [70, 280, 820, '#EFAE58'], [350, 360, 560, '#F2B65E'], [710, 300, 760, '#EFAE58'], [1010, 360, 600, '#F2B65E']]) { fill(rr(x, y, w, 1000, 8), c); for (let i = 0; i < 3; i++) for (let j = 0; j < 5; j++) fill(rr(x + 40 + i * (w - 110) / 2, y + 60 + j * 150, 36, 78, 6), '#FBE0A6'); }
  rect2(-600, G2 - 6, 2400, 700, '#D98F4A'); rect2(-600, G2 - 6, 2400, 12, '#0A0706'); for (let i = 0; i < 9; i++) rect2(-500 + i * 260, G2 + 90, 150, 12, '#E9A960');
  const p = P2(t); fill(ell(p.x + 20, G2 + 8, 150, 18), '#B06E33');
  for (let i = 0; i < 3; i++) { const q = (t - [1.32, 1.5, LA_ + .02][i]) / .42; if (q > 0 && q < 1) for (let j = 0; j < 4; j++) fill(ell(p0x(i) - q * (60 + j * 30), G2 - 10 - j * 10 * q, 22 * (1 - q) + 3), '#F6D59A'); }
  lit(() => conan(p), { rim: [['#FFF3CE', 6, 5, .25]] });
  if (t > HIT) { const q = t - HIT, vis = 1 - seg(t, HIT + .5, HIT + .66); ctx.save(); ctx.globalAlpha = vis; AIR2.forEach(([x, y, r, o], i) => { const X = WX + 26 + x, Y = 470 + y, d = hypot(X - WX, Y - 960), a = clamp((q * 2900 - d) / 160) * clamp(1.25 - d / 620); if (a <= 0 || Y > G2 - 20) return; ctx.globalAlpha = vis * a; molecule(X, Y, 19, r, o ? '#F08A7A' : '#8EC7E8'); }); ctx.globalAlpha = vis * .8 * exp(-q * 3); line(new Path2D(`M${WX},${470} L${WX},${G2 - 10}`), '#FFFFFF', 10); ctx.restore(); burst(WX - 10, 880, t, HIT, 9, 70, 260, '#0A0706', 13, .3, .2); }
}
const p0x = i => [250, 200, 380][i], rect2 = (x, y, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(x, y, w, h); };
function front2(t) {
  screenSpace(); ctx.fillStyle = vgrad(0, H, '#FBE3AE', '#F0B765'); ctx.fillRect(0, 0, W, H); for (const [x, w, y, c] of [[-60, 330, 420, '#F0B258'], [250, 240, 640, '#F5C578'], [640, 220, 560, '#F5C578'], [830, 330, 380, '#F0B258']]) { fill(rr(x, y, w, 1700, 8), c); for (let i = 0; i < 2; i++) for (let j = 0; j < 7; j++) fill(rr(x + 48 + i * (w - 150), y + 70 + j * 180, 52, 104, 8), '#FBE3AE'); }
  const p = P3(t), pr = clamp(p.press), away = t > CAPT[0] && t < CAPT[2];
  /* the smear his face leaves on the air */
  const top = 790, yn = (p.y - 3080) + 800; if (t > 4.6 && t < 8.2) { ctx.globalAlpha = .5 * (1 - seg(t, 7, 8.2)); for (const [x, w] of [[350, 110], [552, 130], [752, 104]]) { const yb = min(yn - 20, 1900); if (yb > top) fill(rr(x - w / 2, top, w, yb - top, w / 2), '#FFFFFF66'); } ctx.globalAlpha = 1; }
  if (away) p.capOff = 1;
  lit(() => conan(p), { rim: [['#FFF3CE', 9, 8, .25]] });
  /* the cap stays where the air is, thinks about it, and follows */
  if (away) { const q = seg(t, CAPT[1], CAPT[2], E.in), hd = CONAN_PT.head, y0 = 3080 - (196 + 128 + 13) * 6.2 - 84 * HK * 6.2, y1 = p.y + (hd[1] - 84 * HK) * p.s; at(lerp(540, p.x + hd[0] * p.s, q), t < CAPT[1] ? y0 + max(0, sin((t - 6.7) * 40)) * (t > 6.7 ? 3 : 0) : lerp(y0, y1, q), .04 * (1 - q), p.s * HK, () => { ctx.translate(0, 84); cap({}, n => HD[n][0], 0, 1); }); }
  /* the contact sheen: this is the only thing that tells you there is a surface */
  if (pr > .1) { ctx.globalAlpha = .34 * pr; for (const [x, w] of [[120, 70], [230, 24], [820, 110]]) fill(ptsPoly([[x, 200], [x + w, 200], [x + w - 420, 1750], [x - 420, 1750]]), '#FFFFFF'); ctx.globalAlpha = 1; }
  for (const T0 of [8.36, 8.6]) { const q = (t - T0) / .5; if (q > 0 && q < 1) { const w = CONAN_PT.whR; ctx.globalAlpha = 1 - q; line(ell(w[0] + cos(CONAN_PT.aR) * 300 + 100, w[1] + sin(CONAN_PT.aR) * 300 - 90, 24 + q * 110), '#FFFFFF', 9 * (1 - q) + 1); ctx.globalAlpha = 1; } }
  if (t < 3.42) { ctx.globalAlpha = 1 - inv(3.3, 3.42, t); rect2(0, 0, W, H, '#FFFFFF'); ctx.globalAlpha = 1; }
}
function test2(t) { t < 3.3 ? side2(t) : front2(t); vignette(.14); }

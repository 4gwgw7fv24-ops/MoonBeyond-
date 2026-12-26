/* TEST 1, performance. Silent story: he feels great, something enormous is about to land on him, it is tiny. Nothing is explained. */
const c1 = actor({ x: 540, y: 1790, s: 3.05, seed: 5, init: { hyaw: 0 } }); c1.noAuto().blink(.72, 2.02, 4.55, 9.02);
c1.k('st', [0, 1, .1]).face(0, 'neutral');
/* curious glance round: eyes, head, trunk */
c1.turn(.35, -.62, 0, .3).turn(1.22, .7, -.05, .35).face(1.3, 'curious');
/* back to us, pleased with himself: brow goes first, then the smirk, then the hand to the cap */
c1.turn(2.05, .12, .05, .1).face(2.2, 'smug', .22, .12).k('hr', [2.35, -.09, .3]).k('chest', [2.3, -.05, .35]).k('shL', [2.35, -.02, .3]);
c1.hand('R', 2.62, 66, -56, 'jepit', .34, { z: 2, v: 1, r: .2, anti: .12 }).k('capR', [2.98, -.1, .12], [3.2, .07, .14], [3.42, 0, .12]).k('hRx', [2.98, 61, .1], [3.2, 70, .12], [3.42, 66, .12]);
c1.k('brR', [3.3, 9, .1], [3.5, 4, .16]); c1.drop('R', 3.72, .42);
/* a shadow arrives. Eyes find it before anything else moves */
c1.look(4.28, .2, -1, .08).face(4.42, 'suspicious', .14).look(4.46, .1, -1).k('hr', [4.42, 0, .3]).k('hp', [4.62, -.75, .5]).k('hyaw', [4.62, .25, .4]).k('chest', [4.7, -.05, .4]);
c1.k('lid', [5.0, .1, .5]).k('eye', [5.0, 1.12, .6]).k('brL', [5.05, 3, .5]).k('brR', [5.0, 5, .5]).k('baL', [5.05, -.1, .5]).k('baR', [5.0, -.15, .5]).k('low', [5.0, 0, .4]).k('w', [5.1, 9, .4]).k('op', [5.15, 5, .4]);
/* panic: a dip, then everything opens at once; hands up, body away */
c1.k('py', [5.62, -8, .1], [5.74, 6, .1], [5.95, -26, .3]).k('hsy', [5.62, .93, .08], [5.72, 1.1, .08], [5.92, 1, .2]).k('hsx', [5.62, 1.05, .08], [5.72, .94, .08], [5.92, 1, .2]).face(5.7, 'shocked', .08, .02).look(5.7, .15, -1, .05).cap(5.72, 15, .1);
c1.hand('L', 5.7, -66, 4, 'palm', .16, { z: 1, anti: .2 }).hand('R', 5.74, 74, -6, 'palm', .17, { z: 1, anti: .2 }).k('chest', [5.72, -.14, .16]).k('px', [5.72, -8, .2]).k('yaw', [5.72, .1, .2]);
c1.face(6.3, 'terrified', .12).look(6.3, .3, -.1, .08).k('hp', [6.32, .15, .16]).k('hyaw', [6.32, 0, .16]).look(6.62, 0, -1, .05).look(6.95, .1, .1, .05);
/* folds himself up and waits for it */
c1.k('py', [6.95, -46, .22]).k('chest', [6.95, .1, .22]).k('hp', [7.0, .7, .2]).hand('L', 6.95, -34, -70, 'rebah', .2, { z: 2 }).hand('R', 6.98, 36, -74, 'rebah', .2, { z: 2 }).k('lid', [7.02, .92, .1]).k('low', [7.02, .22, .1]).k('hy', [7.0, -8, .2]);
/* tink. Hold. One eye. */
c1.k('hsy', [7.62, .95, .04], [7.7, 1, .12]).cap(7.63, 5, .04);
c1.k('lid', [8.02, .1, .2]).k('low', [8.02, .1, .2]).look(7.98, -.6, .3, .05).look(8.2, .6, .3, .06).face(8.32, 'neutral', .2).k('sm', [8.34, -.1, .1]);
c1.drop('L', 8.34, .5).drop('R', 8.4, .52).k('py', [8.34, 0, .5]).k('chest', [8.36, 0, .5]).k('px', [8.36, 0, .4]).k('hp', [8.36, 0, .4]).k('hy', [8.36, 0, .3]).k('yaw', [8.4, 0, .4]);
c1.face(8.72, 'deadpan', .22, .0).look(8.6, 0, .05, .08);
const P1 = c1.build(0, 10.2);
const PEB = t => { const T0 = 7.62, a = t - T0; if (a < 0) { const u = a + .9; return u < 0 ? null : [548, lerp(-300, 640, pow(clamp(u / .9), 2)), u * 7]; } const x = 548 + a * 210, y = 640 - 520 * a + 1500 * a * a; if (y > 1750) { const b = clamp((a - 1.02) / .3); return [548 + 1.02 * 210 + 50 * b, 1748 - sin(b * PI) * 40, 9 + b * 3]; } return [x, y, 6 + a * 4]; };
function test1(t) {
  studio(t); const p = P1(t), sh = seg(t, 4.2, 7.3, E.in) * (1 - seg(t, 7.5, 7.62, E.out)), z = 1.62 - .22 * seg(t, 4.6, 5.7) + .02 * seg(t, 5.7, 5.8) + .62 * seg(t, 8.55, 9.5, E.io), fy_ = lerp(690, 610, seg(t, 8.55, 9.5));
  screenSpace(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-540, -fy_);
  fill(ell(p.x, 1812, 250, 30), '#6E8C9A');
  lit(() => conan(p), { rim: [['#FFF6DA', 7, 7, .22, 'screen']] });
  /* the shadow: huge, closing in, then gone the instant the thing turns out to be a pebble */
  if (sh > 0) { screenSpace(); const g = ctx.createRadialGradient(540, 900, 0, 540, 900, 1300); g.addColorStop(0, '#101B2A'); g.addColorStop(1, '#101B2A'); ctx.globalAlpha = .62 * sh; ctx.fillStyle = g; const P = new Path2D(); P.ellipse(540, lerp(-900, 900, sh), lerp(900, 1500, sh), lerp(700, 1500, sh), 0, 0, TAU); ctx.fill(P); ctx.globalAlpha = 1; }
  const b = PEB(t); if (b) { screenSpace(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-540, -fy_); at(b[0], b[1], b[2], 1.5, () => { const P = smooth([[-13, -5], [-4, -13], [9, -10], [14, 2], [6, 12], [-9, 10]]); shade(P, '#B9B4A6', '#8B8678', -4, -4); line(P, '#0A0706', 3.6); }); burst(548, 636, t, 7.62, 5, 26, 78, '#0A0706', 7, .26, -PI * .9); }
  vignette(.12);
}

/* One example scene: his room, one gesture, one definition. Copy it, rename it, change it. */
const EX = (() => {
  const A = B7.open, X0 = 1230, FY = 1744, K0 = 1.95, RX = 'relaxed', DN = { L: H4(68, 212, 22, [.12, -.9, .3], [-.9, -.2, .1], RX), R: H4(-68, 212, 22, [-.12, -.9, .3], [.9, -.2, .1], RX) };
  const st = (o = {}) => ({ fL: { at: [21, 2], yaw: .24 }, fR: { at: [-21, 0], yaw: -.24 }, ...DN, ...o });
  /* poses: [starts at, takes, pose]. Faces: [at, face]. Camera: [at, [x, y, zoom]] */
  const POSES = [[A - 2, .1, st({ hd: [.02, .1, 0] })], [B7.point, .7, st({ sp: [-.02, .14, 0], hd: [-.04, .4, .04], L: H4(118, 330, 60, [.8, .35, .3], [0, -.3, 1], 'point') })], [B7.react, .7, st({ hd: [.05, 0, .06] })]];
  const FACES = [[A - 2, { base: 'neutral', lx: .3 }], [B7.point - .15, { base: 'curious', lx: .8, ly: -.1 }], [B7.react, { base: 'suspicious', lx: 0 }]];
  const camera = t => cam7(t, [[A, [X0 + 60, 1230, 1.0]], [B7.name, [X0 + 80, 1200, 1.1]], [DUR, [X0 + 60, 1190, 1.16]]]);
  function draw(t) { const c = camera(t); HOME.back(c, 60 + t, { lab: 0 }); HOME.dust(c, t, 22);
    perform7(t, q => act7(q, POSES), { ...HOME.actor(c, X0, FY, K0), t, cam: { yaw: -.04, pitch: .03 }, face: faceK(t, FACES, { seed: 3 }), hide: NOP }, { shadow: .32, from: A - 2, shift: 0 });
    screenSpace(); TEACH.define('NEW WORD', ['What it means,', 'in one breath.'], 540, 260, fade(t, B7.name, B7.name + .25, DUR - .4, DUR - .2)); }
  return { draw, A };
})();

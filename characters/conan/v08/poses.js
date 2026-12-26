/* CONAN V08 pose library for M3.act. Reusable: spread one and change what you need, e.g. { ...POSE.sit(92), hd: [0, .4, 0] }.
   h = seat height in model units (he stands 440 tall). Feet stay on the floor. */
const HD8 = (x, y, z, d, p, f, o = {}) => ({ at: [x, y, z], dir: d, palm: p, f, ...o });
const POSE = {
  /* hips leave the feet: hips rest height is 203, thighs about 86 long */
  sit: (h = 100, o = {}) => ({ at: [0, h + 14 - 203, -58], hip: [.04, 0, 0], sp: [.08, 0, 0], hd: [-.04, 0, 0], fL: { at: [30, 34], yaw: .2 }, fR: { at: [-30, 30], yaw: -.2 }, L: HD8(46, 240, 70, [-.1, -.3, .95], [-.15, -1, -.25], 'flat'), R: HD8(-46, 240, 70, [.1, -.3, .95], [.15, -1, -.25], 'flat'), ...o }),
  crouch: (o = {}) => ({ at: [0, -88, -26], hip: [.42, 0, .02], sp: [.26, 0, 0], hd: [-.5, 0, 0], fL: { at: [26, 26], yaw: .32 }, fR: { at: [-24, -14], yaw: -.25, tip: .3 }, L: HD8(44, 258, 84, [-.2, -.3, .9], [-.2, -.95, -.2], 'relaxed'), R: HD8(-46, 262, 84, [.2, -.3, .9], [.2, -.95, -.2], 'relaxed'), ...o }),
  shrug: (o = {}) => ({ at: [0, -2, 0], sp: [-.03, 0, .03], hd: [.05, 0, .2], sh: [.62, .62], L: HD8(82, 268, 46, [.8, .15, .55], [.1, .95, .3], 'open'), R: HD8(-82, 268, 46, [-.8, .15, .55], [-.1, .95, .3], 'open'), ...o }),
  hips: (o = {}) => ({ hip: [0, 0, .05], sp: [-.06, 0, -.05], L: HD8(58, 226, 14, [-.75, -.45, .45], [-.3, -.75, -.6], 'fist'), R: HD8(-58, 226, 14, [.75, -.45, .45], [.3, -.75, -.6], 'fist'), ...o }),
  crossed: (o = {}) => ({ sp: [-.03, 0, 0], sh: [.1, .1], L: HD8(-4, 282, 50, [-.95, .3, -.1], [0, -.2, -1], 'relaxed'), R: HD8(4, 264, 56, [.95, .3, -.1], [0, -.2, -1], 'relaxed'), ...o }),
};
/* arms hang clear of the body, so the waist reads */
M3.hang.L.at = [65, 194, 10]; M3.hang.R.at = [-65, 194, 10];

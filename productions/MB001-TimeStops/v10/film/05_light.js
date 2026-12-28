/* V10 light. One idea: the light on him comes from the same place as the light in the picture.
   His room is lit by the window, high on the left: every shadow the furniture throws falls to the right. Up to V9 he was lit from the right, so he looked pasted in.
   d = towards the light, c = its colour, k = strength of the edge, w = its width, up = lighter tops, down = colour coming back off the floor */
const LT = {
  room: { d: [-.75, .66], c: [.95, .84, .62], k: .62, w: .34, up: .1, down: [.05, .03, .012] },
  roomStill: { d: [-.75, .66], c: [.55, .76, 1], k: .6, w: .34, up: .08, down: [0, .012, .03] },
  street: { d: [-.6, .8], c: [.96, .86, .68], k: .6, w: .34, up: .1, down: [.04, .03, .02] },
  streetStill: { d: [-.6, .8], c: [.55, .76, 1], k: .6, w: .34, up: .08, down: [0, .012, .03] },
  lab: { d: [-.6, .8], c: [.8, .9, 1], k: .4, w: .3, up: .06, down: [0, 0, 0] },
  /* on board: blue Earthlight from the window behind him, a little green from the panels below */
  ship: { d: [-.5, .86], c: [.45, .72, 1], k: .7, w: .4, up: .05, down: [.0, .03, .035] },
  cabin: { d: [-.8, .6], c: [.95, .92, .8], k: .55, w: .32, up: .08, down: [.03, .02, .01] },
};
const litBy = (a, b = null, u = 0) => { const q = clamp(u); LIGHT7.now = !b || q <= 0 ? a : { d: a.d.map((v, i) => lerp(v, b.d[i], q)), c: a.c.map((v, i) => lerp(v, b.c[i], q)), k: lerp(a.k, b.k, q), w: lerp(a.w, b.w, q), up: lerp(a.up, b.up, q), down: a.down.map((v, i) => lerp(v, b.down[i], q)) }; };
{ const a_ = HOME.actor; HOME.actor = (c, x, y, k) => ({ ...a_(c, x, y, k), light: [-.5, .7, .55] }); }
/* what each part of the film is lit by, and what that light turns into when the world stops */
const LIT = { S1: ['room', 'roomStill'], S1b: ['room', 'roomStill'], S2: ['room', 'roomStill'], S3: ['room', 'roomStill'], S4: ['room', 'roomStill'], S5: ['street', 'streetStill'], S6: ['ship'], S7: ['ship'], S8: ['cabin'], S9: ['room'], S10: ['room'] };
let LIT_ = [LT.room, LT.roomStill];

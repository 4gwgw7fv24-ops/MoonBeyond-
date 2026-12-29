/* The edit: [starts at, draw, 'NAME what it is']. NAME also picks the light: see LT in engine/episode/kit/05_light.js */
const SHOTS = [[0, EX.draw, 'EX example']];
LIT.EX = ['room', 'roomStill'];
for (let i = 1; i < SHOTS.length; i++) if (SHOTS[i][0] < SHOTS[i - 1][0]) throw new Error('shot order: ' + SHOTS[i][2]);
window.SHOTS7 = SHOTS.map(q => [q[0], q[2]]); window.IMPACTS = HIT7; window.CUTAT = [...SHOTS.map(q => q[0]), ...CUT7].sort((a, b) => a - b); window.FASTOK = OK7; window.BLUR = BL7;
P10.still = [];      // [from, to] while a deadpan lasts: not even his eyes move
function render(t) { let f = SHOTS[0]; for (const q of SHOTS) if (t >= q[0] - 1e-6) f = q; LIT_ = LIT[f[2].split(' ')[0]].map(k => LT[k]); litBy(LIT_[0]); f[1](t); screenSpace(); vignette(.16); }   /* captions are a separate layer, never drawn into the picture */

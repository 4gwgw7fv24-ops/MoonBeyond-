/* MB001 V5. One film, sixty seconds. Each scene keeps its own clock; 99_film.js cuts between them and maps film time onto each scene's clock. */
const TF = 1.80;                                               // the slap: everything except him stops here
const H4 = (x, y, z, d, p, f, o = {}) => ({ at: [x, y, z], dir: d, palm: p, f, ...o });
/* the look of a stopped world: everything that is frozen goes blue, he keeps his own colours. Call after the set is drawn and before he is. */
const frozen = (a = 1) => { if (a <= 0) return; screenSpace(); ctx.globalCompositeOperation = 'saturation'; ctx.globalAlpha = .5 * a; ctx.fillStyle = '#6F7F97'; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .62 * a; ctx.fillStyle = '#7EA6E6'; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1; };
/* time stops from one point outwards: blue inside the front, still warm outside, and the picture bends where the front is passing */
const stopWave = (x, y, t, t0, d = .7) => { const u = (t - t0) / d; if (u <= 0) return; if (u >= 1) return frozen(1); const r = 60 + 1750 * Math.pow(u, .8), P = ell(x, y, r); screenSpace(); ctx.save(); ctx.clip(P); frozen(1); ctx.restore(); const cv_ = ctx.canvas, w = 120 * (1 - u) + 50, Rg = new Path2D(); Rg.arc(x, y, r, 0, TAU); Rg.moveTo(x + Math.max(1, r - w), y); Rg.arc(x, y, Math.max(1, r - w), 0, TAU, true); screenSpace(); ctx.save(); ctx.clip(Rg); ctx.translate(x, y); ctx.scale(1.07, 1.07); ctx.translate(-x, -y); ctx.drawImage(cv_, 0, 0, W, H); ctx.restore(); screenSpace(); ctx.globalAlpha = .95 * (1 - u * .6); line(ell(x, y, r), '#FFFFFF', 12 * (1 - u) + 4); ctx.globalAlpha = .5 * (1 - u); line(ell(x, y, Math.max(1, r - w)), '#BFE3FA', 10); line(ell(x, y, r + 46), '#FFF3C4', 5); ctx.globalAlpha = 1; };
const bone4 = (X, j, p) => vadd(X.P[RG3.IX[j]], qrot(X.G[RG3.IX[j]], vsub(p, M3.REST[j])));
const live = (p, t, k = 1, r = .3) => M3.add(M3.add(p, M3.breath(t, k, r)), M3.alive(t, k));
const cold = a => { if (a <= 0) return; screenSpace(); ctx.globalAlpha = .26 * a; ctx.fillStyle = '#27457F'; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; };
const ringWave = (x, y, t, t0, d = .6, r1 = 1500, c = '#FFFFFF') => { const u = (t - t0) / d; if (u <= 0 || u >= 1) return; screenSpace(); ctx.globalAlpha = (1 - u) * .9; line(ell(x, y, 40 + r1 * E.out(u)), c, 34 * (1 - u) + 3); ctx.globalAlpha = (1 - u) * .4; line(ell(x, y, 20 + r1 * .8 * E.out(u)), c, 16 * (1 - u) + 2); ctx.globalAlpha = 1; };
if (PLATES.facade4) PLATES.facade = PLATES.facade4;            // V4 shop signs on the same buildings
/* where a held thing sits, measured from the wrist: f along the fingers, p out of the palm, z towards the thumb */
const inHand = (s, f, p, z = 0) => [(s === 'L' ? 1 : -1) * .7071 * (f - p), -.7071 * (f + p), z];
const arc4 = (r, a0, a1, n = 34) => [...Array(n + 1)].map((_, i) => { const a = a0 + (a1 - a0) * i / n; return [Math.cos(a) * r, Math.sin(a) * r, 0]; });
T3.addProp('ringA', 'pA', mesh3.tube(arc4(12, 0, TAU3), 6.4, 14), { c: '#E2A25E', s: [.76, .62, .56] }); T3.addProp('iceA', 'pA', mesh3.move(mesh3.tube(arc4(12, 0, TAU3), 5.4, 14), [0, 0, 1.9]), { c: '#F39ABF', s: [.82, .66, .74] });
T3.addProp('ringB', 'pA', mesh3.tube(arc4(12, 1.0, TAU3 - .15), 6.4, 14), { c: '#E2A25E', s: [.76, .62, .56] }); T3.addProp('iceB', 'pA', mesh3.move(mesh3.tube(arc4(12, 1.06, TAU3 - .2), 5.4, 14), [0, 0, 1.9]), { c: '#F39ABF', s: [.82, .66, .74] });
T3.addProp('torch', 'pB', mesh3.move(mesh3.lathe([[0, -30], [7, -30], [7.4, -28], [7.4, 8], [12, 18], [12.6, 28], [11, 28], [0, 25]]), [0, 0, 0]), { c: '#C8352A', s: [.6, .55, .62] });
const NOP = { ringA: 1, iceA: 1, ringB: 1, iceB: 1, torch: 1 };                       // props stay hidden unless a shot shows them
const show = (...n) => { const h = { ...NOP }; for (const k of n) delete h[k]; return h; };

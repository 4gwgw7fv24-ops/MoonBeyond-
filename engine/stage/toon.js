/* Inked-cartoon helpers shared by every scene Conan appears in */
const ink = (P, c, w = 5, l = '#0A0706') => { if (c) fill(P, c); if (w) line(P, l, w); };
const seq = (t, L) => { let r = L[0]; for (const q of L) if (q[0] <= t) r = q; return r; };
const screenSpace = () => ctx.setTransform(SC, 0, 0, SC, 0, 0);
const ptsPoly = p => { const P = ptsLine(p); P.closePath(); return P; };
const ptsLine = p => { const P = new Path2D(); p.forEach((q, i) => i ? P.lineTo(...q) : P.moveTo(...q)); return P; };
function burst(x, y, t, t0, n = 8, r0 = 60, r1 = 170, c = '#0A0706', w = 9, d = .34, a0 = 0) { const q = inv(t0, t0 + d, t); if (q <= 0 || q >= 1) return; for (let i = 0; i < n; i++) { const a = a0 + i / n * TAU, e = E.out(q), a1 = lerp(r0, r1, e), a2 = lerp(r0, r1, clamp(e * 1.0 - .34 * (1 - q)) ); line(new Path2D(`M${x + cos(a) * a1},${y + sin(a) * a1} L${x + cos(a) * a2 * .82},${y + sin(a) * a2 * .82}`), c, w * (1 - q) + 1); } }
/* molecules: N2 and O2 as joined pairs. Drawn oversized; a frozen one never moves */
function molecule(x, y, r, rot, c, face) { at(x, y, rot, r / 20, () => { for (const e of [-1, 1]) shade(ell(e * 13, 0, 17), c, '#00000030', -4, -4); line(ell(-13, 0, 17), '#0A0706', 2.4); line(ell(13, 0, 17), '#0A0706', 2.4); if (face) face(); }); }
function vignette(a = .35, c = '#05060A') { screenSpace(); const g = ctx.createRadialGradient(540, 880, 500, 540, 960, 1240); g.addColorStop(0, c + '00'); g.addColorStop(1, c); ctx.globalAlpha = a; ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; }
/* the studio: a plain moonlit stage, so the acting is all there is to watch */
function studio(t, pal = ['#A9C3CE', '#DCE8EA', '#93AFBC', '#F3F1E6']) { screenSpace(); ctx.fillStyle = vgrad(0, 1500, pal[0], pal[1]); ctx.fillRect(0, 0, W, H); fill(ell(540, 700, 430), pal[3]); ctx.globalAlpha = .5; for (const [x, y, r] of [[380, 520, 64], [690, 860, 84], [640, 470, 34], [330, 800, 44], [520, 960, 30]]) fill(ell(x, y, r), '#E2DFCF'); ctx.globalAlpha = 1; fill(new Path2D('M0,1470 Q540,1400 1080,1470 L1080,1920 L0,1920Z'), pal[2]); }

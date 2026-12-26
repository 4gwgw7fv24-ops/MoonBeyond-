const CUTS = [[0, S1.draw], [5.1, S2.draw], [11.95, S3.draw], [18.6, S4.draw], [24.85, S5.draw], [32.85, S6.draw], [41.1, S7.draw], [51.5, S8.draw]];
window.IMPACTS = [TF, S6.T0 + S6.HIT, S6.T0 + S6.AIR + .06]; window.CUTAT = [...CUTS.map(q => q[0]), 7.62, 14.3, 15.95, 20.12, 21.55, 28.9, 35.83, 37.25, 43.95, 47.15, 49.42, 58.95];
/* captions sit low and move only when the picture needs the space */
const CAPY = [[0, 1540], [18.6, 1560], [21.55, 1660], [24.85, 1550], [28.9, 1560], [43.95, 1500], [47.15, 1500], [49.42, 1480], [51.5, 1540]], KEYW = /stop|sleep|deadlines|late|Physics|freezes|light|blind|photons|breathe|Wait|air|lungs|walking|refuses|stranger|fast|slowly|single|year|ten|years|No\.|shortcut|future/i;
function render(t) { let f = CUTS[0]; for (const q of CUTS) if (t >= q[0]) f = q; f[1](t); screenSpace(); vignette(.16); let y = CAPY[0][1]; for (const q of CAPY) if (t >= q[0]) y = q[1]; if (t < 11 || t > 12.12) captions(t, { key: KEYW, y, size: 96 }); }

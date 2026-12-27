/* Word-synced captions drawn on the film canvas. WORDS = [{w,s,e,line}] from engine/audio/words.py. Pure function of t.
   o.key = /words/ : only those words turn yellow, and stay yellow; without it the word being spoken does. */
const CAP = (() => {
  const out = []; let cur = null; const len = c => c.map(w => w.w).join(' ').length;
  WORDS.forEach((w, i) => { const p = WORDS[i - 1]; if (!cur || p.line !== w.line || cur.length >= 3 || len(cur) + w.w.length > 15 || /[.,?!]$/.test(p.w)) out.push(cur = []); cur.push(w); });
  return out.map((c, i) => ({ c, a: i ? c[0].s - .04 : -.2, b: min(c.at(-1).e + .32, out[i + 1] ? out[i + 1][0].s - .04 : 1e9) }));
})();
const capFont = s => `800 ${s}px "Bricolage Grotesque"`;
function captions(t, o = {}) {
  const k = CAP.find(q => t >= q.a && t < q.b); if (!k) return; const y = o.y || 1500, hot = o.hot || '#FFB01F'; let size = o.size || 104;
  ctx.save(); ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.globalAlpha = 1; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.lineJoin = 'round'; ctx.font = capFont(size);
  const gap = size * .24, ws = () => k.c.map(w => ctx.measureText(w.w).width), sum = a => a.reduce((x, v) => x + v, 0) + gap * (a.length - 1); let W_ = ws(); if (sum(W_) > 900) { size *= 900 / sum(W_); ctx.font = capFont(size); W_ = ws(); }
  let x = 540 - sum(W_) / 2; const inn = clamp((t - k.a) / .1), sc = .93 + .07 * E.out(inn); ctx.translate(540, y); ctx.scale(sc, sc); ctx.translate(-540, -y); ctx.globalAlpha = inn;
  for (const pass of [0, 1]) { let X = x; k.c.forEach((w, i) => { const on = t >= w.s - .03 && t < (k.c[i + 1] ? k.c[i + 1].s - .03 : w.e + .05), said = t >= w.s - .03;
    if (!pass) { ctx.shadowColor = '#02040ACC'; ctx.shadowBlur = 26 * SC; ctx.shadowOffsetY = 5 * SC; ctx.strokeStyle = '#060A14'; ctx.lineWidth = size * .16; ctx.strokeText(w.w, X, y); ctx.shadowColor = 'transparent'; }
    else { ctx.fillStyle = (o.key ? o.key.test(w.w) && said : on) ? hot : '#FFFFFF'; ctx.globalAlpha = inn * (said ? 1 : .55); ctx.fillText(w.w, X, y); ctx.globalAlpha = inn; } X += W_[i] + gap; }); }
  ctx.restore();
}

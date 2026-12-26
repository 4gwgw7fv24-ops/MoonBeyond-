// Assembles a single-file canvas film: Bang Motion engine core (MIT, extracted from the installed skill) + a MoonBeyond story file.
// usage: node build.mjs story.js[,more.js] out.html duration [words.json]   (words.json switches the caption layer on)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const [story, out, dur, words] = process.argv.slice(2), root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const S = fs.readFileSync(root + '/.claude/skills/bang-motion/assets/starter-explainer-panggung-lentur.html', 'utf8');
const cut = (a, b) => { const i = S.indexOf(a), j = S.indexOf(b); if (i < 0 || j < 0) throw Error('engine markers moved: ' + a); return S.slice(i, j); };
const core = cut('/* ===================== 1. MESIN GERAK', '/* ===================== 3. TANGAN LIMA JARI').replace('W = 1920, H = 1080', 'W = 1080, H = 1920');
const lic = fs.readFileSync(root + '/.claude/skills/bang-motion/LICENSE', 'utf8');
fs.writeFileSync(out, `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>MoonBeyond</title><style>@font-face{font-family:'Bricolage Grotesque';font-weight:200 800;src:url(data:font/ttf;base64,${fs.readFileSync(root + '/engine/fonts/bricolage.ttf').toString('base64')})}html,body{margin:0;background:#05070d;overflow:hidden}canvas{display:block}</style></head><body><canvas id="c" width="1080" height="1920"></canvas><script>
/* Motion engine core below: from Bang Motion (https://github.com/bangtutorial/bang-motion).\n${lic}*/
const DUR = ${+dur};
${core}
/* ===================== STORY (MoonBeyond original) ===================== */
${words ? `const WORDS = ${JSON.stringify(JSON.parse(fs.readFileSync(words, 'utf8')))};\n` + fs.readFileSync(root + '/engine/stage/captions.js', 'utf8') : 'const captions = () => {};'}
${story.split(',').map(f => fs.readFileSync(f, 'utf8')).join('\n')}
let T = 0; const TOKOH = {}; function ukuran(w) { cv.width = w; cv.height = round(w * H / W); SC = w / W; render(T); }
window.OPENER = { W, H, DURATION: DUR, ready: false, seek: t => { T = t; render(t); }, ukuran, CUE: typeof CUE === 'undefined' ? [] : CUE, TOKOH };
document.fonts.load('800 100px "Bricolage Grotesque"').then(() => { ukuran(W); OPENER.ready = true; if (!location.search.includes('clean')) { const t0 = performance.now(); (function f(n) { T = ((n - t0) / 1000) % DUR; render(T); requestAnimationFrame(f); })(t0); } });
</script></body></html>`);
console.log('built', out);

// Assembles a single-file canvas film: Bang Motion engine core (MIT, extracted from the installed skill) + a MoonBeyond story file.
// usage: node build.mjs story.js[,more.js] out.html duration [words.json] [--plates=DIR:name,name]   (plates: inked sets from engine/blender/plate.py, embedded in the page)   (words.json switches the caption layer on)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const [story, out, dur, words] = process.argv.slice(2).filter(q => !q.startsWith('--plates=')), pl = process.argv.find(q => q.startsWith('--plates=')), root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const S = fs.readFileSync(root + '/.claude/skills/bang-motion/assets/starter-explainer-panggung-lentur.html', 'utf8');
const cut = (a, b) => { const i = S.indexOf(a), j = S.indexOf(b); if (i < 0 || j < 0) throw Error('engine markers moved: ' + a); return S.slice(i, j); };
const core = cut('/* ===================== 1. MESIN GERAK', '/* ===================== 4. SUTRADARA').replace('W = 1920, H = 1080', 'W = 1080, H = 1920');
const lic = fs.readFileSync(root + '/.claude/skills/bang-motion/LICENSE', 'utf8');
const [pd, pn] = pl ? pl.slice(9).split(':') : ['', ''], PJ = pl ? JSON.parse(fs.readFileSync(pd + '/plates.json', 'utf8')) : {}, PL = pn ? Object.fromEntries(pn.split(',').filter(n => fs.existsSync(`${pd}/${n}.webp`) && PJ[n]).map(n => [n, { ...PJ[n], src: 'data:image/webp;base64,' + fs.readFileSync(`${pd}/${n}.webp`).toString('base64') }])) : {};
fs.writeFileSync(out, `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>MoonBeyond</title><style>@font-face{font-family:'Bricolage Grotesque';font-weight:200 800;src:url(data:font/ttf;base64,${fs.readFileSync(root + '/engine/fonts/bricolage.ttf').toString('base64')})}html,body{margin:0;background:#05070d;overflow:hidden}canvas{display:block}</style></head><body><canvas id="c" width="1080" height="1920"></canvas><script>
/* Motion engine core below: from Bang Motion (https://github.com/bangtutorial/bang-motion).\n${lic}*/
const DUR = ${+dur};
${core}
/* ===================== STORY (MoonBeyond original) ===================== */
const PLATES = ${JSON.stringify(PL)};
${words ? `const WORDS = ${JSON.stringify(JSON.parse(fs.readFileSync(words, 'utf8')))};\n` + fs.readFileSync(root + '/engine/stage/captions.js', 'utf8') : 'const captions = () => {};'}
${story.split(',').map(f => fs.readFileSync(f, 'utf8')).join('\n')}
let T = 0; const TOKOH = {}; function ukuran(w) { cv.width = w; cv.height = round(w * H / W); SC = w / W; render(T); }
window.OPENER = { W, H, DURATION: DUR, ready: false, seek: t => { T = t; render(t); }, ukuran, CUE: typeof CUE === 'undefined' ? [] : CUE, TOKOH };
Promise.all([document.fonts.load('800 100px "Bricolage Grotesque"'), ...Object.values(PLATES).map(async p => { const im = new Image(); im.src = p.src; await im.decode(); p.im = await createImageBitmap(im); p.soft = document.createElement('canvas'); p.soft.width = p.im.width / 4; p.soft.height = p.im.height / 4; const q = p.soft.getContext('2d'); q.filter = 'blur(3px)'; q.drawImage(p.im, 0, 0, p.soft.width, p.soft.height); })]).then(() => { ukuran(W); OPENER.ready = true; if (!location.search.includes('clean')) { const t0 = performance.now(); (function f(n) { T = ((n - t0) / 1000) % DUR; render(T); requestAnimationFrame(f); })(t0); } });
</script></body></html>`);
console.log('built', out);

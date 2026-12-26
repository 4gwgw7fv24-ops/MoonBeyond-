// Saves every frame of a stage page as PNG with alpha (3 pages in parallel). usage: node frames.mjs page.html outdir [fps]
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { pathToFileURL } from 'node:url';
const pw = createRequire('/opt/node22/lib/node_modules/x.js')('playwright'), [html, out, fps0] = process.argv.slice(2), fps = +(fps0 || 30), J = 3; fs.mkdirSync(out, { recursive: true });
const b = await pw.chromium.launch(); let n;
await Promise.all([...Array(J).keys()].map(async j => { const p = await b.newPage(); await p.goto(pathToFileURL(path.resolve(html)).href + '?clean=1'); await p.waitForFunction('window.OPENER && OPENER.ready'); n = Math.round(await p.evaluate(() => OPENER.DURATION) * fps);
  for (let i = j; i < n; i += J) { const d = await p.evaluate(t => { OPENER.seek(t); return document.getElementById('c').toDataURL('image/png'); }, i / fps); fs.writeFileSync(`${out}/${String(i).padStart(4, '0')}.png`, Buffer.from(d.split(',')[1], 'base64')); } }));
await b.close(); console.log(n, 'frames');

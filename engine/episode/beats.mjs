// Cue sheet -> the instants the picture is built on. usage: node beats.mjs words.json beats.txt edit.json seconds
// beats.txt, one per line:   name  w12 | w12.e | 3.5   [+0.1 | -0.1]   # what the picture does then
// w12 = the start of word number 12 in words.json (counted from 0), w12.e = its end. So the public cue sheet never repeats the private script, and a new take of the voice moves the whole picture.
// `node beats.mjs words.json` alone prints the numbered words.
import fs from 'node:fs';
const [wf, bf, out, dur] = process.argv.slice(2), W = fs.existsSync(wf) ? JSON.parse(fs.readFileSync(wf, 'utf8')) : [];   // no recording yet: beats in seconds still work, for a first animatic
if (!bf) { let l = -1; process.stdout.write(W.map((w, i) => (w.line !== l ? (l = w.line, '\n') : '  ') + `${i}:${w.w} ${w.s.toFixed(2)}`).join('') + '\n'); process.exit(0); }
const b = {};
for (const [n, raw] of fs.readFileSync(bf, 'utf8').split('\n').entries()) {
  const l = raw.replace(/#.*/, '').trim(); if (!l) continue; const m = l.match(/^(\S+)\s+(?:w(\d+)(\.e)?|(\d+(?:\.\d+)?))\s*([+-]\s*\d*\.?\d+)?$/);
  if (!m) throw Error(`${bf}:${n + 1} not understood: ${l}`); if (m[1] in b) throw Error(`${bf}:${n + 1} ${m[1]} is there twice`);
  const w = m[2] !== undefined ? W[+m[2]] : null; if (m[2] !== undefined && !w) throw Error(`${bf}:${n + 1} there is no word ${m[2]}`);
  const t = (w ? (m[3] ? w.e : w.s) : +m[4]) + (m[5] ? +m[5].replace(/\s/g, '') : 0); if (t > +dur + 20) throw Error(`${l}: past the end`); b[m[1]] = +t.toFixed(3);
}
fs.writeFileSync(out, JSON.stringify({ duration: +dur, b })); console.log(`${Object.keys(b).length} beats, ${dur} s -> ${out}`);

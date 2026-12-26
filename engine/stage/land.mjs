// Samples an even dot grid on the globe and keeps the dots that fall on land (Natural Earth 1:110m via world-atlas, public domain data).
// usage: node land.mjs out.js [count]
import fs from 'node:fs'; import { createRequire } from 'node:module'; import { feature } from 'topojson-client'; import { geoContains } from 'd3-geo';
const w = createRequire(import.meta.url)('world-atlas/land-110m.json'), land = feature(w, w.objects.land), n = +(process.argv[3] || 16000), P = [];
for (let i = 0; i < n; i++) { const z = 1 - 2 * (i + .5) / n, lat = Math.asin(z) * 180 / Math.PI, lon = ((i * 137.50776405) % 360) - 180; if (lat < -60) continue; if (geoContains(land, [lon, lat])) P.push([+lon.toFixed(2), +lat.toFixed(2)]); }
fs.writeFileSync(process.argv[2], `/* land dots: Natural Earth (public domain) */\nconst LAND = ${JSON.stringify(P)};\n`); console.log(P.length, 'land dots');

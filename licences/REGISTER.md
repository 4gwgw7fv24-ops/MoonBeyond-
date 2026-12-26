# Licence and dependency register: MB001 prototypes

Additional spend: **£0**. No paid service was used. "Tool" means it makes the video but is not part of it.

## 1. External skills

| Repository (commit) | Licence | Decision | Where |
|---|---|---|---|
| haidrrrry/claude-remotion-skill (`bab811d1201896180fc5bca154c359434ef54c5e`) | MIT | installed unchanged | `.claude/skills/remotion-motion-graphics` |
| per-simmons/vox-explainer-skill (`c0b25a9e41eaf09e2e802d9ceb539239f15a0c95`) | MIT | installed unchanged | `.claude/skills/vox-explainer` |
| bangtutorial/bang-motion (`2383b228dca8497b6d046f7c215ceeb969b79c8a`) | MIT | installed in part | `.claude/skills/bang-motion` |
| hi-nikola/hand-drawn-explainer-video-nikola (`3ee5d1c01fe8d34f5162c4aace418753f85bd0d9`) | Apache-2.0, with an MIT renderer inside | installed, modified | `.claude/skills/hand-drawn-explainer` |
| Vincentwei1021/anything2explainer (`107d6dc8d94584129e8c3c6fb2ae57b88d959ae9`) | PolyForm Noncommercial | **excluded** | nothing copied |
| lintsinghua/paint-mv-skills (`ca8f5f75f186d590e687542b106aa73ceff9133c`) | MIT wrapper, but it fetches PDoomVideo, which the grant excludes | **on hold** | nothing copied or run |

Each installed folder keeps its LICENSE and has an `UPSTREAM.md` listing what was left out. The Vox name must never appear in a video: that skill describes a style and has no link to Vox Media.

## 2. Material that appears in the videos

| Item | Source | Licence | Duty |
|---|---|---|---|
| Car, concepts A and C (repainted) | CarConcept, Khronos glTF Sample Assets; Eric Chadwick / Darmstadt Graphics Group GmbH | CC BY 4.0 | **credit** |
| Temporary narration voice | VCTK corpus, University of Edinburgh, through the Piper voice `en_GB-vctk-medium` | CC BY 4.0 | **credit** |
| Human bodies and clothes, A and C | MakeHuman / MPFB base data | CC0 | none |
| Environment light reflected in C's raindrop | city HDRI from the pmndrs assets package (`d8709a9b11247dc51b72bb32fade56048807d868`) | CC0 | none |
| Land outline, B | Natural Earth through `world-atlas` 2.0.2 | public domain data, ISC package | none |
| Bricolage Grotesque, Libre Franklin, Newsreader | Google Fonts | SIL OFL 1.1, texts in `engine/fonts` | keep the licence beside the font files |
| Street, tower, bus, signs, B's whole cast, C's eye, clock and papers | made for MoonBeyond | owned | none |
| All music and sound effects | synthesised by `engine/audio/mix.py` | owned | none |

**Credit line for the description**

> Car model: "CarConcept" by Eric Chadwick, © Darmstadt Graphics Group GmbH, CC BY 4.0, modified. Temporary voice based on the CSTR VCTK Corpus, University of Edinburgh, CC BY 4.0. Licence: https://creativecommons.org/licenses/by/4.0/

Drop the voice credit once the final voice replaces it. Replacing the car would remove the other.

## 3. Tools

| Tool | Version | Licence | Note |
|---|---|---|---|
| **Remotion** | 4.0.551 | Remotion License | Free for individuals and for-profit organisations of **up to 3 employees**; larger ones need a paid Company License. **Owner must confirm the headcount.** Only concept C needs it. |
| Blender as `bpy` | 5.3.1 | GPL-3.0 | tool; its licence does not reach the pictures. Scripts that import `bpy` may need to be GPL-compatible if you ever distribute them |
| piper-tts | 1.9.2 | GPL-3.0-or-later | tool, narration only |
| sherpa-onnx | 2.0.4 | Apache-2.0 | tool |
| Parakeet TDT 0.6b v2 (NVIDIA) | int8 export | CC BY 4.0 | tool: word timings only, not in the video |
| React / TypeScript | 19.2.3 / 5.9.3 | MIT / Apache-2.0 | |
| puppeteer-core | 24.34.0 | Apache-2.0 | drives the installed Chromium |
| topojson-client, d3-geo | 3.1.0, 3.1.2 | ISC | build step for the globe |
| NumPy, SciPy, Pillow, OpenCV, soundfile, OpenEXR | see `engine/README.md` | BSD-3-Clause and others, BSD, MIT-CMU, Apache-2.0, BSD-3-Clause, BSD-3-Clause | OpenEXR's package names no licence; BSD-3-Clause is from memory |
| PyAV | not installed | n/a | the hand-drawn skill lists it, but our test render used its FFmpeg fallback |
| FFmpeg with libx264 | system build | GPL build | tool |

Remotion's install also brings `@remotion/elevenlabs` and `@remotion/openai-whisper` as sub-packages. The first is a helper for a paid service. Neither is imported or called.

## 4. Open points

1. Remotion headcount (owner).
2. H.264 and AAC are patent-pooled formats. Uploading to YouTube is normal use; I have not taken legal advice.
3. Trademarks: no real brand is meant to be visible. The car's original badges must be re-checked in the final 60 s film.

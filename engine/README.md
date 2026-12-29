# MoonBeyond engine

Three ways of making pictures that share one clock, one narration and one colour rule (amber = time running, moon-blue = stopped). Every frame is a pure function of time, so any frame can be re-rendered alone and will match.

| Part | What it does | Used by |
|---|---|---|
| `blender/humans.py` | Clothed, posed, walking people from CC0 body data | A, and C's cut-outs |
| `blender/street.py` | Procedural Scottish street: tenements, shops, wet road, lamps, clock tower, bus | A, C |
| `blender/grade.py` | Cycles EXR + depth to finished picture: fog, bloom, shock front, amber-sparing cold grade, grain, captions, encode | A |
| `stage/build.mjs`, `land.mjs`, `captions.js`, `overlay.js`, `frames.mjs` | Canvas films on the Bang Motion engine core; dotted globe; word-synced captions; transparent overlays | B, captions for A |
| `remotion/src/kit.tsx`, `cutout.py` | Paper-collage kit: cut-outs, chips, torn paper, clock, captions; halftone and scissor-cut processor | C |
| `audio/perform.py`, `words.py` | Directed narration with the free Kokoro voices: many takes, automatic rejection of misreads and dead pauses; word timings | all |
| `audio/stems.py` | Original music and effects as two separate stems, independent of any voice | all |
| `audio/mix.py` | Adds a voice to the stems: ducking, loudness | all |
| `revoice.py` | **Changes the voice of a finished film**: captions, mix and encode over a caption-free picture master. No picture rendering | all |
| `qa/qa.py` | Pass/fail gate on the finished MP4 | all |

**Starting a new episode?** Use [`episode/README.md`](episode/README.md): one command line tool from an approved voice to a checked film, with a template to copy. Sound effects and mixing: [`sound/README.md`](sound/README.md). The table above and the commands below are the older, separate parts.

## Set up

Node 22, FFmpeg and Chromium must be present. Nothing here calls a paid service.

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install bpy==5.3.1 numpy scipy pillow opencv-python-headless OpenEXR soundfile sherpa-onnx "av>=14,<19"
(cd engine/stage && npm ci --ignore-scripts); (cd engine/remotion && npm ci)
```

Data kept out of the repository because of size (sources in `licences/REGISTER.md`):

- `MB_HUMAN_DATA`: MPFB body data (CC0)
- `MB_CAR`: `CarConcept.glb` (CC BY 4.0)
- `MB_HDRI`: a CC0 HDRI, used only for C's raindrop
- the Kokoro voices (`kokoro-multi-lang-v1_0`) and the Parakeet recogniser, both from the sherpa-onnx releases

## Render (from the repository root)

```sh
P=productions/MB001-TimeStops
# voice: direct it, then time every word
python engine/audio/perform.py $P/script/direction.json $P/audio/voices/NAME --voice am_fenrir --kokoro KOKORO_DIR --asr PARAKEET_DIR
python engine/audio/words.py $P/audio/voices/NAME/vo.wav $P/audio/voices/NAME/lines.json $P/audio/voices/NAME/words.json PARAKEET_DIR
# music and effects stems, once per concept
python engine/audio/stems.py $P/prototypes/B_animated/cues.json $P/audio/stems/B

# picture masters, no captions and no sound: only when the picture itself changes
python $P/prototypes/A_cinematic/scene.py out/exr 0 385 1 --res .6 --spp 9        # hours on a CPU; safe to stop and restart. Prototype setting: AT=.1 MB=4 GB=2
python engine/blender/grade.py out/exr $P/prototypes/picture/A_picture.mp4 none none --clean
node engine/stage/build.mjs $P/prototypes/B_animated/land.js,$P/prototypes/B_animated/story.js $P/prototypes/B_animated/index.html 13.5
PUPPETEER_DIR=engine/stage CHROME=engine/stage/chrome.sh node .claude/skills/bang-motion/scripts/kanvas.mjs mp4 $P/prototypes/B_animated/index.html $P/prototypes/picture/B_picture.mp4 30
(cd engine/remotion && npx remotion render src/index.ts MB001-C-Opening ../../C_picture.mp4)      # public/ needs the two fonts and cut/ (see C_editorial/cutouts.py and cutout.py)

# finish, or swap the voice: about a minute per film
python engine/revoice.py $P/prototypes/picture/A_picture.mp4 $P/audio/stems/A $P/audio/voices/NAME A.mp4
python engine/revoice.py $P/prototypes/picture/B_picture.mp4 $P/audio/stems/B $P/audio/voices/NAME B.mp4
python engine/revoice.py $P/prototypes/picture/C_picture.mp4 $P/audio/stems/C $P/audio/voices/NAME C.mp4 --captions remotion
# gate
python engine/qa/qa.py C.mp4 --dur 13.5 --black-from 12.4
```

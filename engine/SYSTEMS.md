# Reusable systems

Everything is a pure function of time: the same second always draws the same frame, so any shot can be rendered alone, in parallel, or again next year.

| System | Where | In one line |
|---|---|---|
| Character rig, poses, hands, faces, costumes, walk and run | `characters/<name>/` | See that character's sheet |
| **V3 character engine** | `engine/stage/rig3.js motion3.js toon3.js kit3.js` + `characters/<name>/v07/` | One solid body, joint limits, real motion or keyed acting, drawn flat in ink. Start from `hero(pose, state)`. Guide: `characters/conan/v07/GUIDE.md` |
| Motion baker | `engine/motion/mocap.py` + a `takes.json` | Name takes and seconds; it blends them, plants the feet and fits them to the body |
| Costumes for V3 | `characters/conan/v07/costume_suit.py` | A list of formulas over the same skeleton |
| One body, many people | `s.recolor = { jump: '#D9A02A' }` in `hero` | Recolours clothes, hair and skin |
| Motion gates | `engine/qa/gates3.mjs` | Joints, wrists, handedness, separation, foot sliding, jitter, on every frame |
| Hair and cap gate | `engine/qa/cap3.mjs` | 584 head poses and faces; fails if any hair shows through |
| Window glass that reflects | `engine/blender/glass.py` | Mask plate for reflections that slide as the camera moves |
| Fast renderer | `engine/stage/render3.mjs` | Several browsers at once, 30 fps |
| Soft background | `soften(px)` in `kit3.js` | One cheap blur of everything drawn so far |
| Lit sets | `engine/blender/plate.py` + a production's `sets/*.py` | Describe boxes, tubes and signs; get an inked, lit WebP with transparency in one to two minutes |
| Street camera | `depth(c, d, fn)`, `groundPlane` in `engine/stage/world.js` | One pinhole camera `c = [x, y, zoom, shake]`; parallax comes free from distance `d` |
| Light | `castShadow contact lit GRADE.morning GRADE.frozen` | Contact and cast shadows, rim light, whole-frame mood |
| Impacts | `dust debris cracks flash burst speedLines` | Each takes the time of the hit |
| Science drawing | `ray molecule tagBox`, `yearClock` and `headCut` in the MB001 scenes | Arrowed light, two-atom molecules, labels, one-turn-per-year clocks, the eye-to-brain cutaway |
| Map and globe | `productions/MB001-TimeStops/scenes/earth.js`, `cityTop` in `dilation.js` | Street to planet in one move |
| Bystanders | `person({...})` in `world.js` | Any age, build, skin, hair and clothes from one call |
| Props | `apple coffee houseplant` in `world.js`; `mug book laptop phone pizza` in the MB001 scenes | |
| Captions | `engine/stage/captions.js` | Word-timed. `key: /^(words)\b/i` colours only the words that matter |
| Voice | `engine/audio/perform.py`, `recut.py`, `words.py` | Direct takes, move finished lines without re-recording, time every word |
| Sound | `engine/audio/cartoon.py` + a cue sheet | Up to seven stems: music, ambience, foley, movement, impacts, transitions, science. `mix.py` adds narration as the eighth, ducks and masters |
| Build and check | `build.sh`, `sound.sh`, `engine/qa/qa.py` | Scene to checked MP4 |

## Layout rules for Shorts

- Captions at y 1520 to 1600. Nothing that must be read below 1600 or above 130: the app covers it.
- Nothing important right of x 930 between y 900 and 1500: the like and share buttons sit there.

## A second channel

Shared: `engine/` and nothing else. A new channel (MoonChronicles) gets its own `characters/<name>/`, `branding/<channel>/`, `productions/<CODE>/` and licence register. Conan, his voice and MB001's sets stay with MoonBeyond. No MoonChronicles production has been started.

# Reusable systems

Everything is a pure function of time: the same second always draws the same frame, so any shot can be rendered alone, in parallel, or again next year.

| System | Where | In one line |
|---|---|---|
| Character rig, poses, hands, faces, costumes, walk and run | `characters/<name>/` | See that character's sheet |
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

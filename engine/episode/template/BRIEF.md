# Episode brief

Copy of the MoonBeyond template. Fill in every line before recording. Leave a line blank if it is not verified; never guess.

| | |
|---|---|
| Episode ID | |
| The question | |
| One surprising true answer | |
| Primary sources, each marked *read in full*, *summary only* or *search only* | |
| Caveats: what is simplified, what is invented | |
| Length, decided by the subject | |

Audience 16 to 40. Open with the discovery. Pay off something early. Explain an unfamiliar word with a picture the moment it is said. End on a consequence people will repeat.

## Reuse before making anything

| Need | Look here first |
|---|---|
| Character, turnaround, costumes | `characters/conan/CHARACTER.md`, `v07/GUIDE.md` |
| Room, ship, street | `HOME.back` and `HOME.actor` in `characters/conan/home/`; street and Earth in `productions/MB001-TimeStops/scenes/`; painted plates in `productions/MB001-TimeStops/plates/` |
| Light and the look of a stopped world | `engine/episode/kit/05_light.js` (`room`, `street`, `ship`, `lab`, `cabin`), `frozen()` and `stopWave()` in `00_base.js` |
| Camera moves | `cam7(t, [[time, [x, y, zoom]], ...])`; tested framings are in the scene files of MB001 |
| Acting | `engine/PERFORMANCE.md`: `act7`, `perform7`. Poses `POSE.sit crouch shrug hips crossed`; hands `relaxed flat open fist point thumb pinch grip hold press claw push`; grips `GRIP.handle bar straw ring brim` |
| Faces | the list at the top of `characters/conan/rig/act.js`, shown in `characters/conan/expressions/expressions.jpg` |
| Definition card, stamp, photon, atoms, magnifier | `TEACH.define stamp photon atoms lens` in `engine/stage/teach.js` |
| Small labels | `note7`, `tagBox` |
| Captions | `engine/captions/captions.py`: Inter Bold 86, white, stress colour #FFCB49, line at y 1514, never wider than x 135 to 945 |
| Safe areas | top 120, bottom from 1600, buttons from x 940: checked by `ep.sh gate` |
| Sound | `engine/sound/CATALOGUE.md` |

## Voice

- House voice: the saved ElevenLabs American male voice of MB001. Warm, curious, energetic, slightly deep.
- The preset, model and settings are written down **privately**, in `private/voice-settings.txt`, by the person who has the account. Do not rebuild the voice from a description.
- Script final and fact-checked **before** synthesis. One continuous take. Record again only the lines that need it.
- Save as `private/voice.m4a` (or wav) with the exact words in `private/script.txt`.

## Beats

Write them in `v1/beats.txt` from the approved voice, before drawing. Plan them here:

| Start | End | Words | What happens | Set, pose, diagram | Label | Source | New or reused |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Approval

| | |
|---|---|
| Source commit | |
| Checksum of the approved film | |
| Approved by, date | |
| Private upload | |
| Lessons from audience retention, when there are any | |

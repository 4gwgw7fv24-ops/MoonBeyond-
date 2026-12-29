# Reusable systems

Everything is a pure function of time: the same second always draws the same frame, so any shot can be rendered alone, in parallel, or again next year.

| System | Where | In one line |
|---|---|---|
| **Episode tool and template** | `engine/episode/ep.sh`, guide `engine/episode/README.md` | One tool from an approved voice to a checked film. `new` copies the template. No step calls a paid service |
| **Beats** | `engine/episode/beats.mjs` + a film's `beats.txt` | Events tied to word numbers: a new take of the voice moves the picture and the sound with it, and the script stays private |
| **Word times of any recording** | `engine/audio/align.py voice.m4a script.txt words.json` | Finds when each word is said. The recording is not changed |
| **Captions as one layer** | `engine/captions/captions.py` | One short phrase at a time, one line, kept apart from the picture until the export. Also writes the subtitle file |
| **Sound effects library** | `engine/sound/sfx.py`, `CATALOGUE.md` | 40 sounds made in code. No samples, no fees |
| **Sound cue sheet and mix** | `engine/sound/cues.mjs`, `mix.py`, `mix.json`, guide `engine/sound/README.md` | Cues name events of the picture. The voice is never touched. Checks itself |
| **Draw only what changed** | `engine/stage/stale.mjs page.html parts/` | Compares small fingerprints of each five-second part and removes only the parts that differ |
| **Last gate** | `engine/qa/final.py` | The exported file against the clean picture, the approved voice, the mix and the caption layer |
| Character rig, poses, hands, faces, costumes, walk and run | `characters/<name>/` | See that character's sheet |
| **V3 character engine** | `engine/stage/rig3.js motion3.js toon3.js kit3.js` + `characters/<name>/v07/` | One solid body, joint limits, real motion or keyed acting, drawn flat in ink. Start from `hero(pose, state)`. Guide: `characters/conan/v07/GUIDE.md` |
| **Performance 7: acting with weight** | `engine/stage/perform7.js`, guide `engine/PERFORMANCE.md` | Eyes first, fingers last, counter-move, overshoot, planted feet, breathing. Use this for all new acting |
| **Movement speed gate** | `engine/qa/timing.mjs page.html out.json --gate` | Measures hand, head, chest and hip speed, pose changes, short gestures and stillness, and fails anything superhuman |
| **Keyframe and caption gate** | `engine/qa/keys.mjs page.html` | Finds keyframes out of order (a one-frame jump) and spoken words with no caption |
| **Shorts interface check** | `engine/qa/safe.mjs page.html` | Records every label and caption over the whole film. Tests them against the app's top bar, title and buttons, then size, overlap, contrast and crowding. Works on any page built here |
| **Cloth folds** | `characters/conan/v08/folds.js` | The sleeve bunches at a bent elbow and the jumper folds at the waist when he leans. Driven by the solved pose, so there is nothing to animate |
| **Grips** | `engine/stage/grip3.js` | Bends each finger until it touches the object, thumb opposite. `GRIP.handle() bar() straw() ring() brim()`; `reach` and `aim` bring the hand to the object, `held` keeps the object in the hand, `touch` says where skin meets it |
| Squashed faces | `characters/conan/v08/press.js` | `PRESS.face` a drawn face pressed on glass: each eye, brow and the jaw set separately. `PRESS.pads` pale patches where palms press |
| Eye to brain, working | `headCut3` in `productions/MB001-TimeStops/v6/film/35_headcut.js` | Photon paths, retina, nerve and picture in one chain. Stop the photons and it runs out in order |
| Motion baker | `engine/motion/mocap.py` + a `takes.json` | Name takes and seconds; it blends them, plants the feet and fits them to the body |
| Costumes for V3 | `characters/conan/v07/costume_suit.py` | A list of formulas over the same skeleton |
| One body, many people | `s.recolor = { jump: '#D9A02A' }` in `hero` | Recolours clothes, hair and skin |
| Motion gates | `engine/qa/gates3.mjs` | Joints, wrists, handedness, separation, foot sliding, jitter, on every frame |
| Hair and cap gate | `engine/qa/cap3.mjs` | 584 head poses and faces; fails if any hair shows through |
| Edge gate | `engine/qa/edges.py` | Finds black strips where the camera sees past a set |
| Window glass that reflects | `engine/blender/glass.py` | Mask plate for reflections that slide as the camera moves |
| Fast renderer, for previews | `engine/stage/render3.mjs` | Several browsers at once, 30 fps |
| **Master renderer** | `engine/stage/render4.mjs page.html parts/ out.mp4` | Draws larger and scales down, averages several instants inside the windows listed in `window.BLUR`, and keeps finished five-second parts so that a correction redraws only its own |
| **Sudden-change finder** | `engine/qa/steps.py film.mp4 --skip=1440,1620 --out=pairs.jpg` | Lists everything that changes in a single frame and draws before and after side by side. A person decides which are mistakes |
| **Delivery files** | `engine/stage/deliver.sh picture.mp4 mix.wav out.mp4 [kbit] [width] [audio kbit]` | Two-pass H.264 with the right tags for YouTube, no personal metadata. The same script makes the phone copy |
| **Finished-file check** | `engine/qa/qa.py film.mp4 --size 1080x1920 --master` | Size, rate, length, loudness, black and frozen frames, colour tags, keyframes, metadata, checksum. `--dark` and `--still` name the deliberate ones |
| **Subtitles** | `engine/audio/srt.py words.json out.srt` | Subtitle file from the same word times as the picture. Spoken words only |
| **Pause checker** | `engine/qa/voice.py vo.wav words.json` | Fails a pause that never falls silent and any sound left inside one |
| **Light for a place** | `productions/MB001-TimeStops/v10/film/05_light.js`, `06_room.js`, `characters/conan/v10/look.js` | One table per place: direction, colour and strength of the light, used for the room, for him and for his shadow |
| **Thumbnail** | `engine/stage/thumb.mjs page.html out.png t "TEXT" --crop=x,y,w` | Any moment of the film with a title, drawn from the source |
| Soft background | `soften(px)` in `kit3.js` | One cheap blur of everything drawn so far |
| Lit sets | `engine/blender/plate.py` + a production's `sets/*.py` | Describe boxes, tubes and signs; get an inked, lit WebP with transparency in one to two minutes |
| Street camera | `depth(c, d, fn)`, `groundPlane` in `engine/stage/world.js` | One pinhole camera `c = [x, y, zoom, shake]`; parallax comes free from distance `d` |
| Light | `castShadow contact lit GRADE.morning GRADE.frozen` | Contact and cast shadows, rim light, whole-frame mood |
| Impacts | `dust debris cracks flash burst speedLines` | Each takes the time of the hit |
| Science drawing | `ray molecule tagBox`, `yearClock` and `headCut` in the MB001 scenes | Arrowed light, two-atom molecules, labels, one-turn-per-year clocks, the eye-to-brain cutaway |
| **Science kit** | `engine/stage/teach.js` | `TEACH.define` the card a new word gets, `TEACH.stamp` real or thought experiment, `TEACH.lens` a magnifying glass, `TEACH.photon`, `TEACH.atoms`. Illustrations without faces, by rule |
| Stopped time | `frozen(a)`, `stopWave(x, y, t, t0)` in `productions/MB001-TimeStops/v6/film/00_base.js` | Everything stopped turns blue, he keeps his colours; the stop spreads as a ripple |
| One edit table | `productions/MB001-TimeStops/v6/edit.json`, read by `film/99_film.js` and `audio/score/v6.py` | Move a shot once: picture, sound and checks all follow. Also sets caption height per shot |
| Map and globe | `productions/MB001-TimeStops/scenes/earth.js`, `cityTop` in `dilation.js` | Street to planet in one move |
| Bystanders | `person({...})` in `world.js` | Any age, build, skin, hair and clothes from one call |
| Props | `apple coffee houseplant` in `world.js`; `mug book laptop phone pizza` in the MB001 scenes | |
| Captions | `engine/stage/captions.js` | Word-timed. `key: /^(words)\b/i` colours only the words that matter |
| **Connected voice** | `engine/audio/narrate.py`, `assemble.py` | One take per whole thought, chosen by word check, melody and variety. Lays it on a timeline and writes every word's time |
| **Directed voice** | `engine/audio/open_voice.py` once, then `direct.py script.json out/` | Every word can be given its own length, stress, melody and pause before any sound is made. Nothing recorded is stretched |
| **Voice from elsewhere** | `engine/audio/import_voice.py`, guide `engine/audio/ELEVENLABS.md` | Takes finished recordings in any format, finds the start and end of every word, reports words that were not said, and hands them to the same timeline |
| **Choosing takes** | `engine/audio/narrate.py --keep`, then `choose.py reference.wav takes/ id...` | Compares each take with a recording the owner approved: pace, melody, loudness, sentence endings, pauses. It narrows the choice, it does not judge humanity |
| **True silence** | `M.mute = [(from, to)]` in a score file | Cuts every bus after the reverb, with short fades. For moments when the story says there is no sound |
| **Seasons and ten years** | `seasons`, `phone`, `decade` in `productions/MB001-TimeStops/v9/film/80_home.js` | Light, blossom, leaves and snow, a phone going out of date. MoonBeyond's set, but the method suits any passage of time |
| **Instruments and effects** | `engine/audio/kit7.py` | Original guitar, electric piano, bass, pad, drums, and cloth, shoe, paper, switch, breath and motor sounds |
| **Four-stem mix** | `engine/audio/mix4.py` | Narration, music, ambience, effects. Ducks under the voice, masters, proves the stems add up |
| **Shared cues** | `productions/MB001-TimeStops/v9/cues.mjs` | Exports every event time from the picture so the score reads them. Move a scene and its sounds follow |
| Voice (V4 to V6) | `engine/audio/perform.py`, `recut.py`, `words.py` | Direct takes, move finished lines without re-recording, time every word |
| Sound | `engine/audio/cartoon.py` + a cue sheet | Up to seven stems: music, ambience, foley, movement, impacts, transitions, science. `mix.py` adds narration as the eighth, ducks and masters |
| Build and check | `build.sh`, `sound.sh`, `engine/qa/qa.py` | Scene to checked MP4 |

## Making the next episode

1. Fill in the sheet in `MOONBEYOND-STANDARD.md`, then write the script.
2. Write `narration.json`, one entry per thought. Record it (`direct.py`, or `narrate.py` for quick drafts), set the pauses in `timing.json`, and run `build.sh lay`. That writes `edit.json`.
3. Draw each scene as a function of time. Hang every beat on a spoken word.
4. `build.sh still` to look. `gate`, `timing --gate`, `cap`, `keys.mjs` and `safe.mjs` to check. Then `sound` and `film`.
5. Fill in the quality report. Stop for the owner.

## Layout rules for Shorts

- Captions at y 1520 to 1600. Nothing that must be read below 1600 or above 130: the app covers it.
- Caption height is set per shot in `edit.json`: move the caption, never the joke.
- Nothing important right of x 930 between y 900 and 1500: the like and share buttons sit there.

- Labels that explain the same picture take turns at one height, y 250 to 290 centred. That space is clear of the app and of his face in most shots.
- `safe.mjs` holds the app's zones in one line, `UI`. They are estimates from the current app. If YouTube moves a button, change them there.

## A second channel

For MoonChronicles, ready to use as they are: the body and acting (Performance 7), grips, cloth folds, the camera, lit sets, bystanders, captions, narration and take choice, the four-stem mix, true silence, and every check. To be drawn new: its own lead character and narrator, historical costumes, maps, documents and timelines. The two-clock comparison and the passing-of-time shot are the best starting points for a historical "then and now".


Shared: `engine/` and nothing else. A new channel (MoonChronicles) gets its own `characters/<name>/`, `branding/<channel>/`, `productions/<CODE>/` and licence register. Conan, his voice and MB001's sets stay with MoonBeyond. No MoonChronicles production has been started. A historical costume would be a new file beside `characters/<name>/v07/costume_suit.py`; the body, acting and grips need no change.

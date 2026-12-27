# CONAN (MB-CHAR-001)

> **"Conan" is an internal production name only.** It must never appear on screen, in captions, titles, descriptions, thumbnails or file metadata. In public he is YOU, HUMAN or PLAYER 1.

**Current build: V08** (`v08/`), on V07's skeleton. How to use him: `v07/GUIDE.md`. His home: `home/README.md`. The notes below describe the V06 drawings; V08 still uses their face painter and expressions.

Approved look: **V05**, `references/MB-CHAR-001_V05_model-sheet.png`. V06 keeps that identity and adds what the films need. The sheet says MILES; the owner renamed him **CONAN**. The name is internal: never say it or show it in a film.

**Fixed:** slim young adult, bright blue eyes, thick dark brows, dark brown hair with a small curl under the cap, clean-shaven. Black cap facing forwards, black crew jumper with the MoonEnterprises emblem on his left chest, charcoal trousers, black trainers with charcoal soles. Bed hair with the cap off (owner approved). No hoodies, white trainers, other hats or other eye colours.

**Personality:** curious, adventurous, intelligent, and occasionally hilariously overconfident. Not lazy: his mess is the mess of someone halfway through an experiment. He never speaks. He slowly works out that the narrator knows what is coming.

## Files

| | |
|---|---|
| `rig/conan.js` | Front and three-quarter drawing, body, limbs, hands |
| `rig/views.js` | Side, rear three-quarter and back; costumes; helmet; `tiltView` for low and high cameras |
| `rig/poses.js` | Named whole-body poses and the object hands |
| `rig/act.js` | Acting: say what and when, springs do the in-betweens. Eyes, brows, head, torso, hands, weight, settle |
| `rig/sheets.js` | Draws the library sheets from the live rig |
| `expressions/expressions.jpg` | 28 expressions |
| `hands/hands.jpg` | 12 hand shapes |
| `poses/poses.jpg` | 17 poses, walk and run |
| `references/rig_turnaround.jpg`, `rig_spacesuit_capoff.jpg` | Five views, suit in all five, bed hair in three |

```js
const him = actor({ x: 540, y: 1500, s: 2, init: { yaw: .6 } });
him.face(1, 'falseConfidence').look(1.4, .8, 0).face360(1.6, 2);      // yaw 0 front, 1 three-quarter, 2 side, 3 rear three-quarter, 4 back
him.pose(2.2, 'crouch', .2).pose(2.8, 'jump', .1, { face: 'delighted' });
him.gait(3.4, 5, 1200, { run: 1 });                                   // feet are placed by distance, so they cannot slide
const pose = him.build(0, 6);                                         // per frame: conan(pose(t))
conan({ ...pose(t), costume: 'suit', helm: 1 });                      // spacesuit, helmet on
```
Rules learnt the hard way:
- A `foot()` target is measured from where the actor started. After a long `gait`, start a new actor for the next beat.
- From behind, give `fL: 26, fR: -24` or his legs cross.
- `capY` above 3 or `capR` above .12 shows the bed hair by itself.

## Added in V6

- Thumbs now fold in front of the palm. Before V6 they folded behind it, which is why fists and grips looked wrong.
- He holds things: see Grips in `engine/SYSTEMS.md`.
- `v08/press.js`: the face-on-glass drawing, front and side.

## Added in V7

- He moves at human speed. Acting uses `engine/stage/perform7.js`; the numbers and rules are in `engine/PERFORMANCE.md`.
- He breathes, shifts his weight, blinks irregularly, and looks before he moves.
- His feet stay planted. He picks a foot up to change stance.
- Same face, clothes, hair and emblem as V6.

## Known limits

- `tiltView` bends the finished drawing in strips. Good for shots under about a second and a half; it is not a true drawing from above.
- Fabric folds are drawn, not simulated. From V8 they follow his pose: elbows bunch and the waist creases when he leans (`v08/folds.js`).

Art that would lift him further: `productions/MB001-TimeStops/CHATGPT-ART-REQUESTS.md`.

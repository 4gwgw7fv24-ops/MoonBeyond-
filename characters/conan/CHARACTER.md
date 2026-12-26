# CONAN (MB-CHAR-001)

Approved look: **V05**, `references/MB-CHAR-001_V05_model-sheet.png`. The sheet says MILES; the owner has renamed him **CONAN**. The name is internal: never say it or show it in a film.

**Fixed:** slim young adult, bright blue eyes, thick dark brows, dark brown hair with a small curl under the cap, clean-shaven. Black cap facing forwards, black crew jumper with the MoonEnterprises emblem on his left chest, charcoal trousers, black trainers with charcoal soles. No hoodies, white trainers, other hats or other eye colours.

**Personality:** curious, sarcastic, lazy, overconfident, unlucky. Default arc: confidence, curiosity, suspicion, confusion, realisation, panic, defeat, wonder. He never speaks. His running joke is a look to camera when the narrator mentions danger. Use it sparingly.

## Files

| | |
|---|---|
| `rig/conan.js` | The drawing: vector shapes traced from V05 as two matched views (front and three-quarter), blended and mirrored by one turn value. The emblem is drawn from `branding/moonenterprises/emblem.svg` measurements and is never mirrored |
| `rig/act.js` | The acting: say what he does and when; springs do the in-betweens. Eyes move first, then face, head, body |
| `rig/sheets.js` | Draws the four library sheets below from the live rig |
| `expressions/expressions.jpg` | 16 expressions |
| `hands/hands.jpg` | 8 hand shapes |
| `poses/poses.jpg` | 12 key poses |
| `references/rig_turnaround.jpg` | The views the rig can hold |

```js
const him = actor({ x: 540, y: 1500, s: 2 });
him.face(1.0, 'smug').look(1.4, .8, 0).turn(1.5, .7).hand('R', 2.0, 66, -56, 'jepit', .2, { z: 2 }).cap(2.3, 4);
him.walk(3, 5, 900).drop('R', 3).blink(2.6);
const pose = him.build(0, 6);          // then, per frame: conan(pose(t))
```
Moves available: `face look turn hand drop grab blink cap foot walk`, plus `k(channel, [time, value, duration])` for anything else. Feet stay glued to the ground until told to step.

## Where the rig differs from V05

- No true side view or back view yet. V05 shows both; the rig currently stops at three-quarter.
- Outline is a little heavier and folds are simpler, so he reads on a phone.
- **Bed hair (cap off) is my invention.** V05 never shows him without the cap. It needs the owner's approval or replacement art.

## Art that would help (for ChatGPT)

All: same character, same line weight and flat cel shading as V05, plain front light, **transparent PNG**, full figure 3000 px tall, 100 px clear margin, no text, no shadow on the ground.

1. **Cap off**: head and shoulders, front and three-quarter, 2048 x 2048. Slightly messy dark brown hair, same curl at the forehead.
2. **Spacesuit** (scene 8): full body, front and three-quarter, helmet as a separate image. Original design, no agency logos, emblem on left chest.
3. **Side and back views** of V05 at full height, one per image. The sheet versions are only about 390 px tall.
4. **Arms**: V05 crossed-arms pose at full height, front view.

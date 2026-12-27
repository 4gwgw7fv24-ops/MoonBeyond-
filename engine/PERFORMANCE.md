# Performance 7: how to make a character act with weight

`engine/stage/perform7.js`. Works for any character on the V3 body, in any costume. Everything is a pure function of time.

## Why it exists

Up to V6 one keyframe moved the whole body together in 0.1 to 0.3 seconds. He changed pose about every third of a second. It looked like fast-forward.

| Measured on every frame | V6 | V7 | Limit in the check |
|---|---|---|---|
| Fastest hand movement (99th percentile, units a second) | 1,723 | 586 | 620 |
| Fastest head turn (degrees a second) | 522 | 209 | 230 |
| Fastest chest turn (degrees a second) | 394 | 144 | 150 |
| Pose changes a second | 1.55 | 0.28 | 0.8 |
| Gestures shorter than 0.3 s | 25 of 64 | 0 | 0 |
| Expression changes a second | 1.25 | 0.40 | 0.55 |
| Time spent still | 48% | 63% | |

The figures leave out the sprint, the impact and the fall, which are named in the check.

## Use

```js
const K = [
  [0,   .1, { hd: [0, .2, 0], L: H4(60, 250, 40), R: H4(-60, 250, 40) }],          // where he starts
  [1.0, .9, { hd: [.1, -.4, 0], R: H4(-74, 424, 20, [-.3, .95, .1], [.3, .1, 1], 'point') }, { first: 'R' }]
];                                                                                   // [start, seconds, pose, options]
perform7(t, q => act7(q, K), { x: 540, y: 1500, s: 2, t, cam: { yaw: .1 }, face: faceK(t, F) });
```

| Pose | |
|---|---|
| `at` `pos` `turn` | hips up, down, forward; where he stands; which way the whole body faces |
| `hip` `sp` `hd` | bend, turn and tilt of hips, spine, head |
| `sh` | shoulders raised, left and right |
| `L` `R` | hand place, finger direction, palm direction, hand shape, through `H4(...)` |
| `fL` `fR` | feet |

| Option | |
|---|---|
| `ant`, `over` | size of the counter-move and the overshoot. Small ones are added for you |
| `first` | which hand leads |
| `step` | which foot goes first |
| `air` | both feet at once: falls and jumps |
| `stiff` | everything together: impacts only |

## What it does for you

Eyes lead by about a fifth of a second. Then head, hips, spine, shoulders, leading hand, other hand, fingers. Hands swing in arcs around the shoulder. Feet stay where they are; if they must move, he lifts one, shifts his weight, then the other. Cloth and hair follow. He breathes with a pause at the bottom, and blinks at irregular intervals.

## Rules that save time

1. Start times must be in order. If a later key starts earlier, the hand jumps for one frame. `keys.mjs` finds this.
2. If a scene feels slow, remove a gesture. Do not shorten one.
3. Add 0.3 to 0.5 s of nothing before a reaction, so he can think.
4. A held object needs a grip: `engine/stage/grip3.js`.
5. To enter a motion-capture clip, hold each planted foot where it is and lift it across. `60_wall.js` shows how.

## Checks

```
node engine/qa/timing.mjs page.html out.json --gate     speed, rhythm, stillness
node engine/qa/keys.mjs page.html                       keyframe order, missing captions
node engine/qa/gates3.mjs page.html                     joints, wrists, hands, feet, jitter
```

## What belongs to whom

| Shared by every channel | MoonBeyond only |
|---|---|
| `engine/`: acting, grips, motion, checks, captions, science cards, instruments, mixing | `characters/conan/`, his bedroom, `productions/MB001-TimeStops/`, the emblem |

# Conan V07: how he is built and how to use him

Same approved V05 design. What changed is what is underneath: he is now one solid body on one skeleton, drawn flat with ink lines. There is no separate front, side or back drawing any more, so no view can disagree with another.

| Layer | File | What it does |
|---|---|---|
| Body | `model.py` → `model.js` | Formulas for his shape, turned into meshes and skinned to 50-odd joints. Edit the formula, run it, everything updates |
| Costume | `costume_suit.py` → `suit.js` | The spacesuit. A costume is a list of formulas over the same skeleton (about two seconds to rebuild). The helmet is locked to the suit; his head turns inside it |
| Look | `look.js` | V05 colours, seams, emblem, and the V05 face painter wrapped on the head. Hair above the cap's rim is folded inside the crown while the cap is on |
| Movement | `takes.json` → `engine/motion/mocap.py` → `clips.js` | Which motion-capture takes, which seconds, how they blend |
| Joints and hands | `engine/stage/rig3.js` | Limits for elbow, knee and wrist, arm and leg solving, twelve finger shapes |
| Acting | `engine/stage/motion3.js` | Pose keys with travel times, arcs, overlap, breathing, small idle life |
| Ink and shade | `engine/stage/toon3.js` | Two-tone light, ink outline, props, and pressing flat against an unseen wall |

## Playing a take

    const p = M3.clip('tourB', t, { yaw: PI / 2 });      // idle, walk, dash, tourB; see the table
    hero(p, { x: 540, y: 1600, s: 3, t, cam: { yaw: .24, pitch: .04 }, face: face3(t, [[0, 'neutral'], [1.2, 'shocked']]) });

## Acting a pose

    M3.act(t, [[0, .1, {}], [1.0, .4, { hd: [0, .2, 0], R: { at: [-60, 300, 60], dir: [0, 1, 0], palm: [0, 0, 1], f: 'open' } }]])

Each key is `[start, travel seconds, pose, ease]`. A hand is `at` (wrist), `dir` (where the fingers point), `palm` (where the palm faces) and `f` (finger shape). Left and right cannot be swapped by accident: the hand is part of the body, never mirrored.

Finger shapes: relaxed, flat, open, fist, point, thumb, pinch, grip, hold, press, claw, push.

## Before any shot is shown

    PY=python bash productions/MB001-TimeStops/v3/build.sh gate all    # joints, wrists, hands, feet, jitter
    PY=python bash productions/MB001-TimeStops/v3/build.sh cap         # hair through the cap, 584 head poses

Then look at it frame by frame. The gates find broken anatomy; they cannot tell whether a performance is any good.

## V08: the current build

Same skeleton, so every movement, costume and pose above still fits. Load `v08/model.js`, `v07/suit.js`, `v07/look.js`, `v08/look.js`, then `v07/clips.js`, `engine/stage/life3.js` and `v08/poses.js` (order as in `productions/MB001-TimeStops/v4/build.sh`).

| New | Where | What it gives |
|---|---|---|
| Refined body | `v08/model.py` | Head 8.5% larger, short soft neck, sloping shoulders, tapered waist, cloth folds, fuller hair, tapered fingers |
| `L3.follow` | `engine/stage/life3.js` | Cloth and hair that trail and settle |
| `L3.squash`, `L3.settle`, `L3.fingers`, `L3.eyesOn` | same | Squash and stretch, recovery wobble, independent fingers, eyes that aim at a thing |
| `perform(t, fn, s, o)` | same | Draws a performance with all of the above on. `fn` is his pose at any time |
| `POSE.sit`, `crouch`, `shrug`, `hips`, `crossed` | `v08/poses.js` | Reusable poses. Spread one and change what you need |
| `p.capW` | `engine/stage/rig3.js` | Leaves his cap somewhere in the world while he walks away from it |

    bash productions/MB001-TimeStops/v4/build.sh gate     # skeleton checks over the whole film
    bash productions/MB001-TimeStops/v4/build.sh cap      # hair through the cap, 584 head poses

# MB001 V4: rough cut report

**Watch:** `previews/MB001_V4_rough-cut.mp4`, 60.0 s, 720 x 1280, 30 fps, with sound. Preview quality. The high-resolution master has not been rendered, nothing is published, `main` is untouched. Additional spend: **£0**.

Storyboard: `storyboard/STORYBOARD-V4.md`. Licences: `licences/ASSET-LIBRARY.md`. Stems: `audio/stems/v4/`.

## What changed from V3

| | V3 | V4 |
|---|---|---|
| Film | Five separate test reels | One complete 60 second story that loops |
| Conan | V07: boxy torso, long square neck, smaller head | V08: head 8.5% larger, short soft neck, sloping shoulders, tapered waist, cloth folds, fuller hair, tapered fingers. Same identity and skeleton |
| Clothes and hair | Rigid | Trail and settle after he moves |
| Performance | Motion capture and poses | Added anticipation, squash and stretch, wobble on landing, fingers that move separately, eyes that aim at things, looks to camera |
| Handling props | Few | Alarm, homework, doughnut, torch, drinking straw, his own cap, the red button, a birthday cupcake |
| Bedroom | Mess, pizza boxes, a sock-like object | Permanent science bedroom, all of the mess gone. Guitar, amplifier, chess, telescope, robotics bench, oscilloscope, plasma globe, Newton's cradle, orrery, fossils, books |
| Street | Bare painted backdrop | Five shops with jokes on them, stopped clocks, coffee in mid-air, dog and sausages, falling cyclist, pigeons |
| Invisible wall | A hit and a slide | A plan, a sprint, a flattened face, a slide seen through the air, a cap left behind stuck to nothing, a smug lean, and the air coming back |
| Science | Diagrams beside the story | Inside the story. Fiction and real physics carry different labels, and he falls out of one into the other |

**Kept from V3:** the engine, motion capture, spacesuit, ship, narrator and script. No new outside library or asset was added.

**Animation used.** Two motion-capture takes appear: the walk and the run into the wall. Everything else is posed by hand on the same skeleton. The converted stumble, fall, slip and shrug takes are **not** in the film. Sitting, crouching, shrugging, hands-on-hips and crossed-arms poses are now in the reusable library.

## What was tested

| Check | Result |
|---|---|
| Hair through the cap, 584 head poses | Pass |
| Joint limits, backwards knees, wrists, left and right hands, limbs coming apart, sliding feet: all 1,800 frames | Pass |
| Jitter, all 1,800 frames | **Fails on 5 frame samples**: small hand or foot wobbles at 13.6, 25.1, 33.6 and 56.0 s, at most about 1% of his height |
| Voice above music and effects (at least 9 dB), all 26 lines | Pass, lowest 10.8 dB |
| Loudness | -14.7 LUFS, true peak -1.5 dB in the finished file |
| Pictures | Contact sheets through the whole film, plus closer runs of frames on selected actions |

**Not tested.** I cannot hear, and I have not watched it play in real time. Whether the jokes land, the voice sits well and the pace feels right is your call. The jitter check is told to ignore cuts and three deliberate hits (the alarm slap, the wall, the fall).

## Known weaknesses, and what I would fix next

| # | Weakness | Recommended correction |
|---|---|---|
| 1 | The five wobbles above | Re-time those poses |
| 2 | Hands still look simple in close-up, most of all with the doughnut and the straw | Build proper finger contact for each prop |
| 3 | The darkness section holds nearly still for about two seconds | Add one more small action, or trim it if you find it slow |
| 4 | In the ten-year shot the captions cover part of the guitar and amp | Move the caption or reframe |
| 5 | Bystanders are simpler drawings than Conan | Bring them onto the V08 body |
| 6 | Music and effects are entirely synthesised | If they sound thin to you, look for commercially cleared recordings |
| 7 | Cloth folds are shaped and lagged, not simulated | Worth it only for close-ups |

## Decisions for you

1. **Conan's artwork and the logo.** How were they made, and do you hold commercial rights? This must be settled before publishing.
2. **Credit.** The CMU motion-capture line in `licences/ASSET-LIBRARY.md` should go in the video description.
3. **Notes on the cut.** Then I make corrections, and the full-resolution master only once you approve it.

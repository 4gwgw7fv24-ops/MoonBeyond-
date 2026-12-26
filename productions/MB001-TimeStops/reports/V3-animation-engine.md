# MB001 V3: animation engine report

Test reels only. The full master has not been started, nothing is published, `main` is untouched. Additional spend: **£0**.

## 1. What was wrong in V2, measured

Counted inside the V2 films by `engine/qa/audit_v2.mjs`.

| Fault you saw | Cause | How often |
|---|---|---|
| Hair through the cap | When the cap tipped or lifted at all, the full bed hair was drawn with nothing hiding it (`rig/views.js`) | 139 of 189 Conan frames in the wall film, 57 of 369 in the V06 reel, 25 of 290 in the opening |
| Twisted and reversed hands | A hand was mirrored according to its angle on screen, not according to which hand it was, so it flipped as an arm swung past vertical | 58 flips in 9.5 seconds of the wall film, 20 in the V06 reel, 10 in the light film |
| Janky movement | Walks and runs were sine waves. Limbs were two flat sticks with no joint limits. About fifty separate springs moved parts independently | Everywhere |
| Odd anatomy when turning, or from high and low cameras | Two traced drawings swapped over mid-turn and squashed sideways | Every turn |

The faults came from the design of a flat rig, so patching them one at a time would not have fixed the movement.

## 2. The pipeline test

Same 5.4 seconds of the same motion (run, brake, turn, jump, land), same framing. The Blender version keeps one fixed face and has no chest emblem, because I did not rebuild those there. Film: `previews/v3_pipelines.mp4`. Scores are my judgement out of 5; the times are measured on this four-core machine with no graphics card.

| | A: flat 2D rig, repaired | B: V07 body rendered in Blender | D: V07 body drawn by our engine |
|---|---|---|---|
| Fidelity to Conan V05 | 4 from the front, 2 when turning | 4 | 4 |
| Anatomy | 2: shoulders and knees bow out | 5 | 5 |
| Fluidity | 2 | 5 | 5 |
| Reuse | 2: new drawings for each view | 4 | 5 |
| Render time per frame | 0.05 s, full size | 1.1 s, half size | 0.16 s, full size |
| Development complexity | Built already, but every new view costs drawing | High: two programs to keep in step | High once, then low |
| Dependencies | None | Blender | One MIT file |
| Tokens | Could not be metered here. See section 6 for script length | | |
| Historical costumes | 1: redraw every view | 5 | 5: one list of shapes fits every movement |
| Works with our diagrams | 5 | 3: must be composited | 5: same canvas |

**Chosen: D.** It moves as well as B, sits directly inside our diagrams, and draws about 7 times faster while producing four times the pixels. Pipeline C (2.5D) was not tested as a separate character route; its idea, flat art on layers at different depths, is what the streets and the spaceship already use.

## 3. Technologies

"Ran" means it ran here. "Read" means judged from its own manual or licence page. "Known" means general knowledge only: I did not check it for this project.

| Technology | Basis | Verdict |
|---|---|---|
| three.js 0.180 | Ran | **Used.** Draws Conan inside our canvas |
| CMU motion capture and retargeting | Ran | **Used.** Real walks, runs, brakes, turns, jumps. Our own converter, `engine/motion/mocap.py` |
| Inverse kinematics, mesh deformation, procedural idle | Ran | **Used**, our own code. Small enough that a library added nothing |
| Blender (`bpy`, Cycles) | Ran | **Used** for sets. Tested as pipeline B for the character: same quality, far slower |
| Bang Motion, Canvas, SVG masks | Ran | **Used**, as before |
| Natural Earth coastlines | Ran | **Used** for the globe |
| Blender Grease Pencil | [Read](https://docs.blender.org/manual/en/latest/grease_pencil/modifiers/generate/line_art.html) | Can be bent by a skeleton, and its Line Art tool can ink a 3D model. The best alternative if we ever want hand-drawn line quality. Not tested |
| Rigify, Armatures, IK/FK | [Read](https://docs.blender.org/manual/en/latest/addons/rigify/rig_features.html) | Excellent controls for a person animating by mouse. We drive poses from a script, so they add nothing yet |
| Action Editor and NLA | Known | Blends clips on a timeline. `takes.json` does that job here |
| Godot 2D skeletons | [Read](https://github.com/godotengine/godot-docs/blob/master/tutorials/animation/2d_skeletons.rst) | Bends flat drawings. Its manual warns of unexpected bending unless meshes and weights are painted by hand. Every view would still need a drawing |
| OpenToonz | [Read, summary only](https://opentoonz.readthedocs.io/en/latest/) | BSD licence. Bends flat drawings with a skeleton. No confirmed way to run it from a script |
| Synfig | [Read, summary only](https://synfig.readthedocs.io/en/latest/layers/skeleton_deformation.html) | GPL. Can render from a command line. Its skeleton warps a flat picture, so it has V2's limit |
| Mixamo | [Licence read](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) | Free for commercial films, raw files may not be shared, needs an Adobe login. A good second source of movement if you want it |
| 100STYLE | [Licence read](https://ianxmason.github.io/100style) | Allowed with credit (CC BY 4.0). Not needed yet |
| Bandai Namco motion data, 4TU copy of CMU | Licence read | **Excluded**: non-commercial |
| PixiJS | [Read](https://github.com/pixijs/pixijs), package licence checked | MIT. Fast flat graphics. No job left for it beside three.js |
| GSAP | Package licence checked | Free licence. Our timing must be exact per frame, which our own code already gives |
| Lottie | [Read, summary only](https://docs.lottiefiles.com/en/integrations/after-effects/09_lottie-compatibility) | MIT. Plays files made in After Effects. We have none |
| Remotion | Ran in an earlier stage | Free for up to three people. Not needed for this |
| Manim | [Read](https://github.com/manimcommunity/manim) | Can export transparent graphs at our size. Worth a test when a script needs real equations |
| D3, GeoJSON | Ran at build time for the globe | Keep for MoonChronicles maps and timelines |
| Blender compositing, particles, depth of field, motion blur, physics | Known | Not tested. Ours are drawn in the canvas. Motion blur was left off because it can hide faults |
| Kenney, OpenGameArt, Poly Haven, ambientCG, SVG Repo, Quaternius, Wikimedia Commons | Blocked by this environment's network rules | No files opened. All scenery is original |

Newly installed for this stage: three.js 0.180.0. Other packages were only downloaded to read their licences. Full list: `licences/ASSET-LIBRARY.md`.

## 4. What changed in Conan V07

- One body, seen from any angle. No view swapping.
- Cap-on, cap-off and bed hair are handled separately; hair above the cap's rim is folded inside the crown.
- True left and right hands with twelve finger shapes. Elbows, knees and wrists have limits.
- Movement comes from recorded human motion or from keyed acting with anticipation, arcs, overlap and settle.
- The wall now flattens him: nose bent, cheeks spread, cap brim folded up.
- Checked against the V05 sheet at the end, which showed he had drifted. Corrected: low crew neck instead of a tall ribbed collar, short curls at the ears instead of long hair at the neck, softer shoulders, and a cap that sits higher at the sides.
- Spacesuit rebuilt. The helmet is locked to the suit and his head turns inside it.

## 5. Checks

| Check | Result |
|---|---|
| Hair through the cap | 0 of 584 head poses and expressions. A pose fails above 6 stray pixels on a 200-pixel-wide test picture; the worst had 3. With the cap removed the same test sees 2,794 hair pixels, so it can fail |
| Joint limits, backwards knees, wrists | Pass on all 1,668 frames. Worst wrist bend 70 degrees |
| Hands swapped | 0 of 3,336 |
| Limbs separating | 0 |
| Planted feet sliding | 0 of 2,131 planted foot-frames move more than 1.5 units (he is 440 tall) |
| Jitter | None, after the faults it found were fixed |
| Frame-by-frame review | Final films: C's button press and D's impact at every frame; B's run and brake and E's launch at every second frame; everything else about four frames a second |

Found by looking, not by the gates, and fixed: hands lost in his sleeves at the wall, a pressed face that read as a caricature, a helmet that tipped off its collar, a dark sliver of a mouth in profile, and a face, collar and hair that had drifted from the V05 sheet.

## 6. Efficiency

| | V2 | V3 |
|---|---|---|
| Script to direct one second of film | about 1,570 characters (wall) | about 1,110 (wall), 210 (street run) |
| New camera angle | New drawing | Change one number |
| New movement | New formula and tuning | Name a take and its seconds |
| New costume | Redraw every view | One list of shapes, rebuilt in about two seconds |

Estimate, not a measurement: once his library is full, character work on later films should take well under half the effort of V2.

## 7. Weaknesses that remain

- I judged this from still frames in sequence, not by watching playback, and I cannot hear the sound. Your eyes and ears are the real test.
- His torso is still a little boxy from the front, and cloth does not fold or swing.
- Hair moves with the head; it does not bounce by itself.
- Fingers move between set shapes. Fine handling, like tying a lace, would need new work.
- Walk, run, brake, turn, jump, land and the wall collision are shown on screen. Slip, fall, stumble and shrug are converted but have not been reviewed in a film. Sitting and floating exist only as poses in the spaceship. Crouching has no clip of its own.
- In reel C his right hand slips off the left edge of the picture during the shocked pose.
- With his face on the glass, one ear curl sticks out like a small knob.
- The people in the background share Conan's build. They differ in clothes, hair and skin only.
- The street behind him is a flat painted plate, so large camera swings would give it away.

## 8. Paid services

**None is needed now.** The limit was the rig, not the tools. In order of usefulness, if you ever want to spend:

| Option | Cost found | What it would add |
|---|---|---|
| Film yourself, then Rokoko Vision single camera | Listed as free, short clips only | Your own comic timing on Conan. Best value. I could not find terms that clearly allow commercial use of free captures, so ask Rokoko first |
| Rented graphics card (RunPod RTX 4090) | About $0.34 to $0.89 an hour | Faster renders. Only worth it with several channels running |
| Cascadeur | $8 to $49 a month; sources disagree | Physics-aware posing for stunts, at a desktop, by a person |
| Remotion company licence | $25 a seat each month | Only needed above three people |

Prices were read on 26 December 2026 from search results, some of them third-party. Check the seller's page before paying.
Sources: [Rokoko](https://www.rokoko.com/ja/products/vision), [RunPod](https://www.runpod.io/gpu-prices), [RunPod comparison](https://www.spheron.network/blog/gpu-cloud-pricing-comparison-runpod-vs-vastai-2026/), [Cascadeur](https://cascadeur.com/plans), [Remotion](https://www.remotion.dev/docs/license/pricing), [Mixamo](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html).

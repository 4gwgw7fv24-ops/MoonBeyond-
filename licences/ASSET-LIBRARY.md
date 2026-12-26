# Asset library: source, licence, credit, commercial use

One table for everything a MoonEnterprises film may draw on. Nothing goes into a film until it has a row here. Additional spend to date: **£0**.

## In use

| Asset | Source, pinned | Software or content licence | Commercial YouTube use | Credit or notice to keep |
|---|---|---|---|---|
| three.js | npm `three` 0.180.0, copied to `engine/stage/three.min.js` | Software, MIT | Yes | MIT notice stays in the file |
| Motion capture takes 113_21, 82_08, 02_01, 127_04, 09_01, 127_19, 69_16, 13_41, 90_16, 90_17, 22_12, 111_25, 16_35 | CMU Graphics Lab Motion Capture Database, through the BVH copy at `github.com/sfd158/cmu-mocap`, commit `09a07f54` (conversion by Bruce Hahne) | Content. "This data is free for use in research and commercial projects worldwide." | Yes. Do not resell the raw motion data | Acknowledgement asked for: "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217." **Put this in the video description** |
| Blender as `bpy` | PyPI, run locally | Software, GPL | Yes: the GPL covers the program, not pictures made with it | none |
| NumPy, SciPy, OpenCV, Pillow | PyPI, run locally | Software, BSD / Apache-2.0 / HPND | Yes, tools only, not shipped | none |
| Bang Motion core | Vendored in `.claude/skills` | Software, MIT | Yes | notice in every built page |
| Kokoro, voice Fenrir | Local | Apache-2.0 | Yes | none for the audio |
| Bricolage Grotesque | Local font file | Content, SIL OFL | Yes | licence beside the font |
| Natural Earth coastlines | world-atlas 2.0.2 | Public domain data, ISC package | Yes | note in `scenes/earth.js` |
| Conan V07 and V08, his bedroom, the V4 street, spacesuit, bystanders, street, spaceship, props, effects, music, sound | Made here in code | Original | Yes | none |

Reusable by any channel (MoonBeyond or MoonChronicles): everything above except Conan, his voice and MB001's own sets.

## What the V4 rough cut actually contains

No new outside asset, library or service was added for V4. From the table above, the film uses:

| In the film | Licence | Duty |
|---|---|---|
| CMU motion capture: takes 02_01 (walk) and 127_04 + 09_01 (run into the wall) | Free for commercial use, see row above | **Put the credit line in the video description** |
| Kokoro voice, Fenrir | Apache-2.0 | none for the audio |
| Bricolage Grotesque (captions, labels) | SIL OFL | none in the film |
| Natural Earth coastlines (the globe) | Public domain | none |
| Conan, sets, props, effects, every note and sound effect | Original, made here in code | none |
| Conan's design and the emblem on his jumper | Owner-supplied artwork | **Owner to confirm, see below** |

Credit line: "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217."

**V5 adds no outside asset.** The photon, molecules, airliner, atomic clock, trophies and calendar are original drawings. The atomic clock carries no maker's name. The two motion-capture takes, the voice, the font and the globe data are the same as V4. The credit line is in `productions/MB001-TimeStops/YOUTUBE.md`.

Remotion is **not** used in V4 or V5, so its company-size licence question does not arise. The CarConcept car (CC BY 4.0) is not in V4 either.

## Owner-supplied artwork: provenance

| Item | What is known | Open question for the owner |
|---|---|---|
| Main character reference design (V05 sheet) | **Confirmed by the owner:** developed through ChatGPT-assisted creative direction by the owner | **Pending:** which plan and terms applied when it was made, and whether they allow commercial use. Copyright in AI-assisted art is unsettled and may be weak |
| MoonEnterprises emblem | **Confirmed by the owner:** supplied by the owner | **Pending:** how it was made, and the rights in it. A trademark search has not been done |

Ownership has **not** been legally verified by anyone here. Keep the original files, dates and tool receipts.

## Checked and allowed, not used

| Asset | Licence | Why not used |
|---|---|---|
| 100STYLE walking styles | CC BY 4.0 | Allowed with credit. CMU already covered what the reels needed |
| Quaternius Universal Animation Library, KayKit animations | CC0 | Their sites are blocked from this environment |
| Mixamo | Adobe: royalty-free for commercial films; raw files may not be passed on | Needs an Adobe login, and its files could not sit in a shared repository. Not needed |
| PixiJS 8, GSAP 3, three-mesh-bvh, three-vrm, sdf-csg, isosurface | MIT, GSAP's no-charge licence, MIT, MIT, Unlicense, MIT | No job for them once V07 worked |
| Kenney, Poly Haven, ambientCG, OpenGameArt, SVG Repo, Wikimedia Commons | Kenney, Poly Haven and ambientCG are CC0; the other three vary item by item | Blocked from this environment (HTTP 403), so no file was opened or checked. All sets here are original instead |

## Refused

| Asset | Reason |
|---|---|
| Bandai Namco motion dataset | CC BY-NC: no commercial use |
| 4TU FBX conversion of the CMU data | CC BY-NC on the conversion |
| DeepMotion free tier | Personal, non-commercial only |
| Anything2Explainer | No commercial authorisation |
| Paint MV | On hold until its upstream licensing is resolved |

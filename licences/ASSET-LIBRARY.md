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
| Conan's design and the emblem on his jumper | Owner-supplied artwork | Created by the owner with ChatGPT, see below |

Credit line: "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217."

**V5 adds no outside asset.** The photon, molecules, airliner, atomic clock, trophies and calendar are original drawings. The atomic clock carries no maker's name. The two motion-capture takes, the voice, the font and the globe data are the same as V4. The credit line is in `productions/MB001-TimeStops/YOUTUBE.md`.

**V6 adds no outside asset.** Same voice, font, globe and motion-capture takes as V5. New props (magnifying glass, straw, crumbs) and the compression face are original drawings.

**V7 adds no outside picture, sound or motion file.** Voice: Kokoro, with Fenrir's rhythm lightly blended with a second Kokoro voice, Puck (same licence). Motion capture: the same run as V6. Every new prop, diagram, instrument and effect is original.

**V8 adds no outside asset.** Voice: Kokoro, Fenrir. One passage ("Still, at least you can breathe... Air flows in.") is the approved V7 Sample A recording. Falling leaves, blossom, snow and the phone are original drawings. The takes were chosen with a new script written here (`choose.py`), and checked with the same tools as V7.

**V9 adds no outside picture, sound or motion file.** Voice: the same Kokoro model and Fenrir voice. `engine/audio/open_voice.py` edits a copy of the model so that the length and melody of each word can be directed. Apache-2.0 allows this. The edited copy is not in this repository, the script that makes it is. Three science textbooks from OpenStax (Creative Commons) were read for facts only.

**V10, the final master, adds no outside picture, sound or motion file.** Voice: the same Kokoro model and Fenrir voice. The rhythm half of the style is blended with two other Kokoro voices, Heart and Michael (same Apache-2.0 licence). The half that decides whose voice it is stays Fenrir. New in V10 and original: the room and cabin light, the wall reactions, the motion blur, the redrawn diagrams, the sound cues.

## MB001 final master: commercial position

| In the finished film | Licence | May be monetized | Duty |
|---|---|---|---|
| Motion capture behind the sprint into the wall (CMU) | Free for commercial use | Yes | **Credit line in the description.** It is in `MB001_YOUTUBE.md` |
| Narrator, Kokoro voice Fenrir | Apache-2.0 | Yes | None for the audio |
| Captions and labels, Bricolage Grotesque | SIL OFL | Yes | None in the film |
| Coastlines on the globe, Natural Earth | Public domain | Yes | None |
| Music and every sound effect | Original, made in code here | Yes | None |
| Rooms, street, spaceship, props, diagrams, animation | Original, drawn in code here | Yes | None |
| Character design and the emblem on his jumper | Owner's artwork, made with ChatGPT | Yes, on the terms as reported in search results | See the four open points below. No trademark search has been done |

Nothing in the film is non-commercial, editorial-only or of unknown origin. Not used: Anything2Explainer, Paint MV, Remotion, fal, ElevenLabs, HyperFrames, any stock music.

Tools that helped make the V7 to V10 voice. None of their files is inside the film:

| Tool | Used for | Licence |
|---|---|---|
| ONNX Runtime | Runs Kokoro on this machine | MIT |
| misaki | Turns text into sounds | Apache-2.0 |
| spaCy and `en_core_web_sm` | Works out which word is which for misaki | MIT |
| espeak-ng | Pronounces words misaki does not know | GPL-3.0. Covers the program, not the speech |
| sherpa-onnx with NVIDIA Parakeet TDT 0.6b v2 | Checks that every word was said | Apache-2.0; model CC BY 4.0 |
| SpeechMOS (UTMOS) | Helped rank takes by how natural they sound | MIT |

Remotion is **not** used in V4 to V10, so its company-size licence question does not arise. The CarConcept car (CC BY 4.0) is not in V4 either.

## MB001 definitive edition (V11): what is different

Same picture sources as the table above. Changed:

| In the finished film | Source | Licence | May be monetized | Duty |
|---|---|---|---|---|
| Narration | Supplied by the owner, recorded with the owner's ElevenLabs account | The terms of that account | **Depends on the owner's plan. Not checked here** | Owner to confirm the plan allows commercial use, and whether it asks for a credit |
| Every sound effect | `engine/sound/sfx.py`: 38 of the library's 40 sounds, computed in code | Original | Yes | None |
| Music | There is none | | | |
| Captions | Inter Bold, from the system package `fonts-inter` 4.0 | SIL OFL 1.1 | Yes | None in the film |
| Labels and big numbers | Bricolage Grotesque, as before; definition cards and signs in the room use Liberation Sans Bold, the system's fallback for the drawing engine's font list | SIL OFL 1.1, both | Yes | None in the film |

The Kokoro voice, the V10 score and their tools are **not** in this edition.

## Owner-supplied artwork: provenance

| Item | How it was made (stated by the owner, December 2026) | Terms | Still open |
|---|---|---|---|
| Main character reference design (V05 sheet) | Created by the owner using ChatGPT. The owner is a ChatGPT Pro subscriber | OpenAI's consumer terms, as reported in search results: the user owns the output, and OpenAI assigns to the user any rights it has in it. Commercial use is not excluded | See the four points below |
| MoonEnterprises emblem | Created by the owner using ChatGPT. The owner is a ChatGPT Pro subscriber | Same | Same, and a trademark search has not been done |

1. The terms were read through search results, not on OpenAI's site, which is blocked here: [terms of use](https://openai.com/policies/row-terms-of-use/), [EU terms](https://openai.com/policies/eu-terms-of-use/revisions/2024-12-11/). Check the version in force on the day each image was made.
2. The same terms say output may not be unique: someone else could receive something similar.
3. Do not describe the artwork as made by a person without AI. YouTube may also ask about altered or synthetic content.
4. Copyright in AI-made pictures is unsettled in most countries and may be weak. The film's own drawing, animation, story and sound are original work made in code here.

Keep the ChatGPT conversations, export dates and Pro receipts. They are the proof.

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

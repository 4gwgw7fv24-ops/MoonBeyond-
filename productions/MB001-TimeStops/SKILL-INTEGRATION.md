# Skill integration report: MB001

Every result below comes from a run in this session. "Discovered" means a fresh Claude Code 2.1.358 session opened in this repository listed the skill by name.

| Skill | Discovered | Tested alone | Result | Used in the prototypes |
|---|---|---|---|---|
| remotion-motion-graphics | yes | 2.6 s MoonBeyond ident built from its `theme.ts`, spring presets and layer rules (`engine/remotion/src/Ident.tsx`), rendered at half size | pass | C's Remotion structure and render flow |
| vox-explainer | yes | No separate test clip. Its rules are tested by C itself | pass, through C | C: motion on twos, paper stock, cut-outs, chips, caption box, thread between evidence |
| bang-motion | yes | contact sheet, jump check, 405-frame 1080×1920 MP4, and a 2 s sound mix with its `sfx.py` | pass. The jump check flags the intended cuts at 2.63 s and 11.15 s and two small ones at 7.60 s and 12.70 s | B's engine core and its frame and MP4 tools; the caption layer for A |
| hand-drawn-explainer | yes | 5 s "33 cm clocks" diagram: annotation check, stroke render, then its media checker with real narration | pass. The checker first rejected my timeline and then a silent clip, as it should | **not in the openings.** Planned for the relativity beat of the full film |
| anything2explainer | not installed | not run | n/a | excluded: PolyForm Noncommercial |
| paint-mv | not installed | not run | n/a | on hold: it fetches PDoomVideo, which its MIT grant does not cover |

`moonbeyond-engine` is our own skill for future MB productions. A second fresh session listed it with the other four.

## Which skill does which job

| Story job | Tool | Why |
|---|---|---|
| Dread, scale, real light | Blender (own engine) | None of the approved skills does path-traced 3D, so I built this part |
| A character who acts | bang-motion | A function-of-time canvas engine with squash, anticipation and a jump checker |
| Evidence, numbers, contradiction | vox-explainer rules inside Remotion | The collage look makes a claim feel documented |
| One diagram that appears as it is explained | hand-drawn-explainer | The two clocks a shelf apart: the calm moment before the ending |
| Titles, ident, packaging | remotion-motion-graphics | Fast, parametric, on-brand |

## Where I departed from a skill, on purpose

- remotion-motion-graphics asks for a slow zoom on every still. The brief rules out zooming stills as animation, so C moves cut-out parts instead.
- vox-explainer describes a look associated with a known publisher. C keeps the grammar and uses MoonBeyond colours, type and figures. The publisher's name appears nowhere in the picture.
- bang-motion's sound tool was tested but not used in the films. `engine/audio/mix.py` replaces it because all three films need one shared mix.
- hand-drawn-explainer calls a paid voice service upstream. That part was removed before installation.

## Reviewed and left out

After Effects bridge, gallery and sample characters (bang-motion); paid text-to-speech, installer, examples and third-party mascot (hand-drawn-explainer). Each folder's `UPSTREAM.md` has the full list.

# Stage V2: what was really used in the five previews

| Resource | Used | What it did |
|---|---|---|
| bang-motion (MIT) | **yes, in all five** | Canvas engine core, frame and MP4 tools, contact sheets, jump check, base hand shapes |
| moonbeyond-engine (own) | **yes, in all five** | Rig, stage, captions, sound, voice and QA tools |
| Blender through its `bpy` package | **yes, in four and in the reel's sets** | `engine/blender/plate.py`: lit, inked set pieces for bedroom, street and spacecraft |
| world-atlas 2.0.2, Natural Earth | **yes, in Time Dilation** | Real coastlines on the globe |
| OpenStax book sources on GitHub (CC BY) | **read only** | Science checking. Nothing copied into the film |
| remotion-motion-graphics (MIT) | no | Reviewed. Its spring and layering advice was already in the engine; a second renderer would split the pipeline |
| vox-explainer (MIT) | no | Its paper-collage look would fight the approved cartoon look |
| hand-drawn-explainer (Apache-2.0) | no | Whiteboard drawing suits a calmer film |
| Anything2Explainer | no, **excluded** | No commercial licence |
| Paint MV | no, **on hold** | Upstream licence unresolved |

---
name: moonbeyond-engine
description: Build, render and check MoonBeyond Shorts with this repository's engine (Blender street films, Bang Motion canvas animation, Remotion paper collage, narration, original sound, captions, QA). Use for any MB### production, a new scene or character shot, a re-render, a caption or sound change, or before saying a MoonBeyond video is finished.
---

# MoonBeyond engine

**New episode, or a change to a film with a `film.env`: read `engine/episode/README.md` first and use `engine/episode/ep.sh`.** Sound effects: `engine/sound/README.md`. Private voice, script and finished films stay in `private/`, never in Git.

Read `engine/README.md` for commands. Read the production's `BRIEF.md` and `script/SCRIPT.md` before changing a picture.

## House rules
1. **Colour is time.** Amber only on what still has time; cold moon-blue on what has stopped. Nothing else may be amber.
2. **The traveller** is a hooded amber raincoat, no visible face. Do not redesign without the owner.
3. The narration is the clock: line start times in `script/direction.json` are locked to the cuts, and each voice's `words.json` drives its captions.
   Narration, music and effects stay separate stems, and picture masters stay caption-free. To change a voice, run `engine/revoice.py`; never re-render the picture for it.
   House voice: American male, 25–35, enthusiastic, curious and conversational. Suspense before a reveal.
4. Every frame is a function of time. No unseeded randomness.
5. Science first: a claim goes on screen only if `research/SCIENCE.md` has a source for it. Raindrops are round. Light is drawn as wave packets, never as dots with tails.
6. No paid services, no copyrighted music, no new dependency without a line in `licences/REGISTER.md`.

## Which renderer
- Real light, scale, dread: Blender (`engine/blender`). Slow, so test stills first with `FRAMES=... --png`.
- Character acting, diagrams that move, comedy: canvas stage. Read the `bang-motion` skill first.
- Evidence, numbers, documents, maps: Remotion kit. Read `vox-explainer` for motion on twos and `remotion-motion-graphics` for Remotion patterns.
- A diagram drawn before the viewer's eyes: `hand-drawn-explainer`, then composite.

## Loop
Build, render a contact sheet, look at it, name the weakest thing, fix it, render again. Finish with `engine/qa/qa.py`, and watch the final file. Never report a render or test that did not run.

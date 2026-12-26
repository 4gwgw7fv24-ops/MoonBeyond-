---
name: hand-drawn-explainer
description: Stroke-by-stroke hand-drawn / whiteboard reveal animation for MoonBeyond science diagrams. Use when a diagram, sketch or illustration should appear to be drawn on screen line by line (ink path plus colour fill), or when asked for a whiteboard, sketch-on or "draws itself" sequence. Renders locally from a still image; no paid services.
---

# Hand-drawn explainer (MoonBeyond-restricted build)

Modified from hi-nikola/hand-drawn-explainer-video-nikola (Apache-2.0). Changes from upstream: this file replaces
the upstream Chinese SKILL.md (kept unmodified as `SKILL.upstream.zh-CN.md`); the paid Volcengine text-to-speech
script, the Windows installer, example media and the third-party "Xiaohei" character style are not included.

## Hard limits
- Never call Volcengine or any other paid voice, image or video service. Upstream defaults to one; that default is void here.
- Never draw the "Xiaohei" character: it is another creator's identity.
- Do not run `vendor/srt-whiteboard-animation/scripts/prepare_env.py`: it creates a venv inside the skill folder. Use the
  project venv (see `engine/README.md`).

## Use
1. Make a clean source still (dark ink on a flat light ground, clearly separated regions).
2. Annotate regions as in `references/stroke-story-workflow.md`; validate with `vendor/srt-whiteboard-animation/scripts/annotation_schema.py`.
3. Render with `vendor/srt-whiteboard-animation/scripts/render_stream_whiteboard.py` (`--help` lists the options).
4. Check the MP4 with `scripts/media_check.py`, then look at frames.

Composite the result in Remotion or FFmpeg; do not use it as a whole scene when a camera move or parallax is needed.

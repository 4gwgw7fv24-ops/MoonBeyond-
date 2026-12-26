# Work package 002: Stage A to C report

**1. Work completed.** V05 rebuilt as an animated character (16 expressions, 8 hand shapes, 12 poses). Four previews made with sound. Three American voices recorded. Script checked for accuracy and timed. No full film started.

**2. Files.** `previews/performance.mp4` (10 s), `previews/wall.mp4` (10 s), `previews/opening.mp4` (15 s, scenes 1 to 3), `previews/light.mp4` (10 s, scene 5). Voices: `audio/voice-samples/opening_voice-1_puck`, `-2_michael`, `-3_fenrir`. Separate stems: `audio/stems/<preview>/` (narration, music, ambience, sfx). Character: `characters/conan/`. Script review: `script/SCRIPT-V2-REVIEW.md`. Science: `research/SCIENCE.md`. Licences: `licences/REGISTER-WP002.md`.

**3. Skills genuinely used.** Bang Motion only: its motion core, hand shapes, frame-sheet, jump-check and MP4 tools. Remotion, Blender, Vox and hand-drawn-explainer were not used in these previews.

**4. Tests.** `qa/*.qa.txt`: opening 12/12, light 12/12, performance 11/11, wall 11/11. They cover format, frame count, decode, loudness (-14.4 to -15.0 LUFS), true peak (-1.7 dBTP or lower), black frames, stalls, and, where there is narration, whether a speech recogniser understands every line over the mix (9 of 9). The wall test first failed the stall check, because he stood dead still at the start; the acting was changed. A frame-jump check run before the last small edits found only deliberate cuts and one snap, since eased.

**5. Weaknesses.** Nobody has listened: voice and sound were judged by measurement only. The rig has no true side or back view, so runs are three-quarter. His hair without the cap is invented. Bystanders are simple. The narrator is a free synthetic voice. No audience test has been run.

**6. Remaining.** Scenes 4 and 6 to 10, full mix, subtitles file, final checks, YouTube title and description. The first-brief concept A render was stopped at 301 of 385 frames when the direction changed; it is not finished.

**7. Recommended.** Approve or replace the bed hair. Label the scene 9 clock "YOU: 1 YEAR", since his name must not be shown. Add "at 99.5% of light speed, round trip".

**8. Next steps.** Apply notes, then build the remaining scenes.

**9. Needed from Mooney.** Decisions on character, opening, script and voice.

**10. Additional expenditure.** £0.

Rebuild: `build.sh <name>` then `PY=<python> sound.sh <name>`. Changing the voice does not touch the picture, but captions follow the voice, so rebuild the picture too if captions are to stay in sync.

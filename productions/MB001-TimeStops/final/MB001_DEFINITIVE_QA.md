# MB001 definitive edition: changes and quality report

"If Time Stood Still", 29 December 2026. 144.300 s, 4,329 frames, 1080 x 1920, 30 frames a second. Additional expenditure: **£0**. Nothing published. `main` and V10 are unchanged.

**Measured** means a program checked it. **Seen** means still frames were looked at. **Needs you** means it takes ears, or eyes at playing speed: the assistant that made this cannot listen and has not watched the film play.

## What changed from the supplied cut

The supplied cut was the V10 picture re-timed to the approved voice, at 720 x 1280, with a black bar over the old captions. This edition is drawn again from the layered source at full size, with every scene timed to the words of the locked recording.

| Time | Change |
|---|---|
| All | Drawn at 1620 x 2880 and scaled down to 1080 x 1920. Old captions switched off at source, so no black bars. One caption layer, same 120 phrases, each tied to its own spoken word |
| 0:00 | The clock stops on the stressed word "stop". The cradle's next click never comes |
| 0:05 | Brain: signals run, then stop on "stop too". The vacant face lands .6 s later |
| 0:12 | The room is now properly frozen while he works it out, with the light visibly hanging in the air. It used to look like a normal room |
| 0:16 to 0:23 | **Replay removed.** One photon, marked with a white ring, is followed without a cut from the sunbeam to the apple to his eye |
| 0:23 to 0:29 | Retina, signals, optic nerve and brain now come in spoken order |
| 0:29 | The dark is seen from his own eyes: his hands go up, then nothing |
| 0:32 | He plays the note first. Then we see it cross the air |
| 0:40 to 0:47 | Solo: a clear first stroke, three phrases, the pose, the slow realisation. No captions from 0:41.9 until the punchline at 0:45.1 |
| 0:48 to 0:56 | Diaphragm drops on "moves down", ribs open on "expands", pressure falls on "drops", air moves on "flows in". Four steps instead of all at once |
| 0:58 to 1:06 | The hit lands at 1:01.8, on the last word. His face stays pressed through the punchline, comes off, then the cap is pulled free when the air lets go |
| 1:11 to 1:29 | Light clock: the light turns at the mirrors on "up" and "back". The label says whose view it is, and changes when the point changes: same speed, further to travel, more time per tick |
| 1:29 to 1:35 | **New picture for "runs slower":** two clocks count side by side, five ticks against three, which is right for the 80% of light speed drawn |
| 1:38 to 1:50 | Clocks fly both ways, are compared on a bench, and the answer appears only on "disagreed". 59 lost, 273 gained |
| 1:51 to 2:08 | Head and feet clocks are labelled as they are named, both dials stay in frame, 33 CM arrives on its word |
| 2:08 to 2:24 | 99.5% stays readable. SHIP and EARTH cards stop at 1 year and 10 years, and always agree with the wall calendar. The last frame runs into the first |

The cap, jumper, room, jokes and order of the story are the ones already approved.

## Sound design

**The idea: the world makes a sound only while time is running.** When time stops, the room, the street and the guitar string stop with it, and only the viewer's own body is heard. 113 cues, 38 different sounds, all made in code for this channel. No music, no whoosh on cuts, no comedy stings.

| Moment | Sound |
|---|---|
| 0:01 | Three clicks of the desk cradle. The fourth never comes |
| 0:18, 0:25 | One soft note where the photon leaves the apple, one where light reaches the retina |
| 0:33 | A single guitar note that is cut off when the air freezes |
| **0:41.85 to 0:45.10** | **Nothing at all.** The effects are exactly zero |
| 1:02 | One heavy hit, the only loud moment in the film |
| 1:12 to 1:35 | One pitch for each mirror, a tick for each finished trip, then two clocks counted together, five against three |
| 2:14 to 2:16 | A quiet tick as each calendar page turns |
| 2:23 | The room and the cradle run on across the loop |

Sources, licences and every mixing setting: [`engine/sound/README.md`](../../../engine/sound/README.md). Cue sheet: [`v11/sound.txt`](../v11/sound.txt).

## The delivered files

| File | What it is |
|---|---|
| `MB001_DEFINITIVE.mp4` | **The master**, 97.4 MB. Narration and effects |
| `MB001_DEFINITIVE_voice-only.mp4` | The same picture with the locked narration alone, copied packet for packet as `START_HERE` asked |
| `MB001_DEFINITIVE_phone.mp4` | 720 x 1280, for a quick look |
| `MB001_DEFINITIVE_effects.wav` | The effects on their own |
| `MB001_DEFINITIVE.srt` | Subtitles, spoken words only |

They were sent to the owner directly. They are not on GitHub, because the repository is public and the film is unreleased.

Master SHA-256: `767d74e9d4980602f3c2f3e1ea817781cc5ec2d60bc41c566a6953ef5bac2d7b`

## Checks on the finished master (measured)

| Check | Result |
|---|---|
| Format | H.264 High, 1080 x 1920, 30 fps, 4,329 frames, 144.300 s, index at the front, no personal data in the file |
| Full decode | No errors |
| Black or stuck picture | Only the planned blackout at 0:29.5. Three finished diagrams hold still for .6 to 1 second while they are read (1:30, 1:44 and 2:04) |
| Loop | The last frame leads into the first at the same speed as the camera was already moving |
| Captions | All 120 present for the whole of their time, inside x 136 to 944 and y 1476 to 1564. Nothing drawn when nobody speaks |
| **Narration** | In the mix it is unchanged: mix minus effects gives the recording back, largest difference 3 in a hundred million. After encoding, level differs by less than .01 dB and there is no offset |
| Voice-only copy | Sound packets identical to the locked recording |
| Guitar silence | Effects exactly zero. In the film -71 dBFS, the same as the recording itself |
| Loudness and peak | -15.9 LUFS, -1.0 dBTP. The recording alone: the same |
| Voice over effects | 39 dB in the middle, at least 14 dB for 98.5% of speaking time |
| Effects on time | 25 marked hits, all within .4 ms of the picture event |

## Checks on the animation (measured on every frame, before rendering)

Joint limits, knees, wrists, left and right hands, no separation, no jitter: pass. Planted feet: 2 of 3,585 foot-frames slip more than 1.5 units, both in the first step of the run. Speed of hands, head and chest, short gestures and stillness: pass. 56 labels: clear of the app's buttons, the captions and each other. Smallest label 34 px. Two labels are faint only while they fade in.

## Looked at (seen, as still frames)

One frame a second through the whole finished picture. Close rows of frames through the solo, the hit, the fall and the loop. 18 matched pairs of the supplied cut and this edition. A set of frames at full size for the captions.

Found this way and corrected before the final export: two labels in American spelling beside British captions, and four captions that came .11 to .18 s after their word.

## Needs you

1. **Listen**, on headphones and on a phone. Every sound was made and placed by measurement. Nobody has heard it yet.
2. **Watch it once at normal speed** for comic timing.
3. The narration's commercial rights depend on the owner's ElevenLabs plan. Not checked here.
4. The shop sign at 0:59 reads MOONEY'S CLOCKS. It has been there since early versions. Say so if the surname should go.

## What this pass cost

£0 in paid services. Voice credits: none used here; what the recording itself used is not known here. Rendering: one full picture (29 parts, 15 minutes), then 4 parts again (2 minutes) for the two labels.

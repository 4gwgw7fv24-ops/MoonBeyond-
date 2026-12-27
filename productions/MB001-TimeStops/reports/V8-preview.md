# MB001 V8: production and performance report

**Watch:** `previews/MB001_V8_preview.mp4`. **126.7 seconds**, 720 x 1280, 30 pictures a second, with sound and captions. A review preview. The 1080 x 1920 master has not been rendered, nothing is published, `main` is untouched, V7 and earlier are unchanged. Additional spend: **£0**.

| You asked for | File |
|---|---|
| A. V8 preview with sound | `previews/MB001_V8_preview.mp4` |
| B. Final script, with every change | `script/SCRIPT-V8.md` |
| C. Before and after | `previews/MB001_V7-V8_comparison.mp4` (with sound), `reports/V8_before-after.jpg` |
| D. Narration alone | `audio/MB001_V8_narration.mp3`, full quality in `audio/stems/v8/narration.flac` |
| E. Science report | `reports/V8-science.md` |
| F, H, I. This report, weaknesses, cost and workload | This page |
| G. Thumbnail | `previews/MB001_V8_thumbnail.jpg` |
| Four sound files | `audio/stems/v8/*.flac` |

## What a viewer should notice

| | V7 | V8 |
|---|---|---|
| Narration | Hurried through the best facts | Slower, calmer, one idea a sentence. Recorded to match your approved Sample A. The breathing passage **is** the Sample A recording |
| The wall | Narrator described the joke | He runs, hits it, holds the face for over a second. Then: "You just ran into the atmosphere." |
| Invented to real | A label | "Okay. That part was made up. This part isn't." He hears it, looks up, and the wall he is leaning on disappears |
| Silent solo | Very quiet | Truly silent for 1.95 seconds: no hum, no echo |
| Light clock | Up to three labels at once, one near the app's buttons | One label at a time in one place. Both clocks stay on screen while time dilation is named |
| Ten years | 1.6 seconds | 4.7 seconds: seasons, plant, dust, trophies, a phone that dies waiting for him |
| Coming home | Small in the frame | The camera moves in on his face and the scoreboard. The robot scores as he hears "No." |
| Jumper | Smooth | Sleeves bunch at the elbow, the waist folds when he leans |

## Measured by machine

| Check on V8 | Result | V7 |
|---|---|---|
| Speaking rate, words a second | **2.95** | 3.51 |
| Longest silences between sentences | 4.3, 3.7, 3.0, 2.1 s | 3.4, 2.2, 2.1, 1.5 s |
| Joints, wrists, hands, feet, jitter, every frame | 7 of 7 pass | 7 of 7 |
| Movement speed and stillness | 7 of 7 pass. Still 65% of the time. One gesture is just under 0.3 s | 7 of 7, 63%, none |
| Every word recognised in the finished mix | Every line matches. Only digits and US spelling differ | Same |
| Every word captioned | 297 of 297 | 335 of 335 |
| Labels against the app's buttons, size, overlap, contrast | 8 of 8 pass, two looks a second through the film | One label in the button zone |
| Voice above everything else, 9 dB wanted | Every line passes | One on the limit |
| Loudness | -14.1 LUFS, true peak -1.2 dB | -14.2, -1.2 |
| Loudness range | 3.7 | 3.1 |
| Hair through the cap, 584 head poses | None | None |
| Black strips at the picture edges | None, except the deliberate blackout at 23.8 s | Same |
| Internal name | None in the 341 pieces of drawn text, captions, public copy or video metadata | None |
| Clicks at joins | None found | Not measured |
| Four sound files add up to the mix | Yes, before the final limiter | Yes |

The app's button zones are my estimates, kept in one line of `engine/qa/safe.mjs`.

## My judgement, not measurement

- I looked at stills from the whole film, two a second, and at the wall, the lean and the ending more closely. **I cannot hear, and I have not watched it at playing speed.**
- Takes were chosen by comparing pace, melody and sentence endings with Sample A, and by checking the words. Whether the narrator sounds like a person telling a friend is for your ear.
- I think the wall and the ending are the clearest improvements. Whether they are funny needs people.

## Runtime

126.7 seconds, over your preferred 105 to 115 and past 120. About 26 seconds have no narration. The extra time went into the slower voice, the ten years and the reaction. The words are 38 fewer than V7.

If you want it shorter, without speeding anything up:

| Cut | Saves | Cost |
|---|---|---|
| The gravity section, head and feet, 33 cm, "Nice try." | About 12 s, to roughly 115 | Loses a real experiment and a good joke. It could become its own Short |
| Trim the cap business and the ten years slightly | About 3 s | Less room for the jokes |

My recommendation is to leave it as it is.

## Weaknesses, most important first

| # | Weakness | What would fix it |
|---|---|---|
| 1 | The voice is still synthetic. Slower delivery helps, but the long passages at 0:12 and 1:06 are where a careful listener is most likely to notice | Your ear first. After that, a human actor or a paid voice, only if you approve it |
| 2 | No viewer aged 16 to 40 has seen it | Show five people, without explaining it. Ask where they got bored |
| 3 | 126.7 seconds is long for a Short | See the table above |
| 4 | Most basic physics and biology pages are blocked here, and both 1971 papers were read only as official summaries | Listed one by one in the science report |
| 5 | The new jumper folds are subtle, and are drawn lines rather than moving cloth | Good enough at phone size. Real cloth would cost far more time per episode |
| 6 | He shows feeling mostly through eyes, brows and mouth shape. Cheeks barely move outside the wall shot | The most useful next upgrade for the series |
| 7 | The clock and globe scenes are clean but plainer than his bedroom | Reusable diagram sets, built once |
| 8 | Not tested on a real phone in the app | Upload as private and look |
| 9 | Trademark search on the emblem still not done | A search before launch |

## Is it time to stop?

Your rule is to say so when improvements stop being noticeable. V8's are noticeable. I do not expect another full pass to be. **I recommend one round of your notes, then the master.**

## Thumbnail

His flattened face, larger, with **BAD IDEA.** The title already asks "What If You Could Stop Time?", so the picture answers it. Two words stay readable at the small size where V7's six did not.

## Future episodes: cost and workload

**Extra money: £0 an episode** with today's tools. Your existing Claude plan is the only cost, and its usage limits are the real ceiling on how many episodes fit in a month. I cannot see those limits.

| Measured on this version | |
|---|---|
| Voice | 227 takes in about 16 minutes, for 15 passages |
| Sound mix | Under a minute |
| Preview render | About 5 minutes. The full-size master has not been timed. By picture size, expect 10 to 15 |
| Automatic checks | About 2 minutes, run together |

| My estimate for a new two-minute episode, not measured | My working time |
|---|---|
| Existing character and sets, one or two new diagrams | 2 to 4 hours |
| New location, costume or a lot of new physical comedy | 5 to 8 hours |

**About 20 a month looks possible only if most reuse what exists:** roughly 50 to 90 hours of my time. What would get us there:

1. **Shorter episodes.** 45 to 70 seconds, with a two-minute one now and then.
2. **Batches.** Write and fact-check four at once, record four at once.
3. **A library of diagrams and reactions,** added to with each episode.
4. **Two approvals from you per episode:** the script, then the preview. Not one per version.
5. **Move finished videos and sound files out of the code repository.** Each version adds about 110 MB and the repository already holds over 700 MB. Twenty a month would make it unusable. This needs a decision before volume production.

Start with one or two a week, measure the real time, then decide whether 20 is right.

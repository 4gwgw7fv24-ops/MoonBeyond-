# Using ElevenLabs for the narrator

Preparation only. No account was opened, no credits were used, nothing was generated.

**How far to trust this page.** ElevenLabs' website is blocked from this environment, so I could not open its pages. Everything under "What ElevenLabs says" comes from search results limited to its own site, on 28 December 2026. Check prices and limits on the live page before paying. Everything under "My estimate" is mine.

## Check this first

ElevenLabs' help pages say its built-in **Default voices stop working on 31 December 2026** (another of its pages says some time in 2027). I cannot see which kind of voice the one in your V10 brief is. Open it in your account and look:

| If it is | Then |
|---|---|
| A Default voice | Choose a new narrator now. ElevenLabs says the replacements do not sound identical |
| Shared by someone else in the Voice Library | Its owner can withdraw it. With a "notice period" you keep it for that long, at least 30 days. Without one it goes at once. Do not build a channel on a voice with no notice period |
| Made by you | Nothing to do |

## What ElevenLabs says

| | |
|---|---|
| **Plans** | Free: 10,000 credits a month, **no commercial use**. Starter: $6, 30,000. Creator: $22, 121,000. Pro: $99, 600,000. The three paid plans may be used on a monetized channel |
| **Cost** | One credit for each character, in every model on the website |
| **Unused credits** | On paid plans they carry over for up to two months |
| **Newest model** | Eleven v4. Follows directions such as [curious] best, and works best on whole paragraphs |
| **Steadiest model** | Multilingual v2, "the most stable" for long pieces |
| **Pauses** | v4 and v3: punctuation and directions only. Older models: a `<break time="0.6s" />` tag, 3 seconds at most. Too many make the voice unstable |
| **Settings** | Start at stability 50, similarity 75, style 0. Speed runs from 0.7 to 1.2, 1.0 is normal, and extremes sound worse. Speed may not be available on v4 |
| **Hard words** | A pronunciation dictionary, so a name is said the same way in every episode |
| **Free retries** | In Studio, two free regenerations of a paragraph if neither the text nor the voice has changed |
| **Export** | Starter and Creator: 128 kbps. Pro: full 44.1 kHz WAV |
| **Word times** | The programming interface can return the start and end of every character, which gives exact captions |

## What I recommend

**Plan: Creator, $22 a month, for a month when you are actually recording.** Not before. It covers 20 Shorts with room for retakes. Starter is enough for testing or about six Shorts.

**Model: try the same paragraph in v4 and in Multilingual v2, and let your ear decide.** v4 should act better. Multilingual v2 should be steadier from one episode to the next. Then never change it in the middle of an episode.

**Quality:** 128 kbps speech is enough for a Short, because YouTube compresses the sound again. Pro is not worth it for the sound alone.

### My estimate of credits

Our scripts average 6.2 characters a word. MB001 is 1,998 characters.

| | Characters | With 4 takes | 20 a month |
|---|---|---|---|
| Short of about 45 s (110 words) | 680 | 2,700 | 54,000 |
| Short of about 60 s (150 words) | 930 | 3,700 | 74,000 |
| Short of about 80 s (200 words) | 1,230 | 4,900 | 99,000 |
| As long as MB001 (324 words) | 2,000 | 8,000 | 160,000 |

## Avoiding choppiness

It comes from generating one sentence at a time and gluing the pieces together. The voice restarts its melody every time.

1. Generate **one whole thought**, two to five sentences, 150 to 500 characters.
2. End each piece where the story really pauses: before a joke, after an answer, at a change of scene.
3. If one word is wrong, regenerate the whole sentence it is in, not the word.
4. Same voice, model and settings for the whole episode. Write them down in the script file.
5. Do not use speed to make a script fit. Cut words.
6. Leave the pauses to the timeline. We add and shorten silence ourselves, exactly, without touching the speech.

## From ElevenLabs to the film

1. Approve the script. Mark the thoughts: `s1`, `s2`, `s3`.
2. Generate three or four takes of each thought. Listen on phone speakers and on headphones. Pick one.
3. Download as WAV and name each file after its thought: `s1.wav`, `s2.wav`.
4. `python engine/audio/import_voice.py FOLDER_OF_WAVS narration.json TAKES --asr ASR` converts them and finds the time of every word.
5. `assemble.py` lays them on the timeline. Picture, captions and sound follow the words by themselves.
6. Run `engine/qa/voice.py`. It looks for sounds in the pauses and after the last word, the fault that was in MB001.

## Direction to paste above each script

> **Who:** an American man of about 30. Warm, bright, curious, a little sarcastic. He is telling a friend something he finds hard to believe himself.
> **Not:** an announcer, a teacher, a cartoon voice, an advert.
> **Pace:** unhurried. He never sounds worried about finishing. He slows down for the surprising part, not the easy part.
> **Jokes:** said dry and flat. He does not laugh at them. Silence after.
> **Science:** the new word gets the weight. The rest is thrown away.
> **Endings:** each full stop lands. No questions at the end of statements.

| Line type | Direction for v4 | Punctuation |
|---|---|---|
| Opening question | [curious] | One sentence, then a full stop |
| Dry joke | [deadpan] | Full stop. New line |
| Change of mind | [realizing] | "Actually..." on a line of its own |
| Explaining | none | Short sentences. A comma where he breathes |
| Discovery | [impressed, quieter] | Full stop before it |
| Last line | [warm] | No exclamation mark |

One direction for each sentence at most. Directions are not a fixed list, so test each one with your voice first.

## Keys

Never paste an ElevenLabs key into a chat, a script or this repository. The steps above need no key: you download the files and we import them.

## Sources

Seen as search results only: [pricing](https://elevenlabs.io/pricing), [billing](https://elevenlabs.io/docs/overview/administration/billing), [models](https://elevenlabs.io/docs/overview/models), [text to speech guide](https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech), [Eleven v4](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4), [best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices), [Studio](https://elevenlabs.io/docs/eleven-creative/products/studio), [pronunciation](https://elevenlabs.io/docs/eleven-agents/customization/voice/pronunciation-dictionary), [word times](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps), [publishing rights](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform), [Default voices](https://elevenlabs.io/docs/help-center/product/voices/my-voices/what-are-default-voices), [notice period](https://elevenlabs.io/docs/help-center/product/voices/voice-library/what-is-a-notice-period).

ElevenLabs' own pages did not always agree: the size limit of v4, whether speed works on v4, and the shortest notice period (30 days or 3 months).

# Making an episode, step by step

For MoonBeyond and MoonChronicles. The engine, checks and methods are shared. **The identities are not:** each channel keeps its own character, sets, palette, narrator, music and jokes. MoonChronicles must never use the MoonBeyond character, bedroom, chess robot or split-moon emblem.

| | Shared | Separate for each channel |
|---|---|---|
| Code | `engine/stage`, `engine/audio`, `engine/qa` | Film folder |
| Look | Drawing and motion tools | Character, sets, colours, emblem |
| Sound | Sound maker, mixer | Voice, musical themes |
| Rules | Movement, narration, checks, sourcing | Tone and humour, in its own standard |

## 1. Script (the owner approves this)

- [ ] One question. One surprising true answer. 45 to 90 seconds
- [ ] Every claim has a source. Each marked: read in full, summary only, search only
- [ ] Every new word explained the first time it is said
- [ ] Invented and real parts separated by the narrator, out loud
- [ ] Every joke has a setup, an action, a consequence and a reaction
- [ ] No joke undoes the science
- [ ] Read aloud once at a normal pace

## 2. Voice

- [ ] Written as directed lines: the important word, the breath, the landing, the pace (`audio/direct.py`)
- [ ] Every word recognised correctly
- [ ] Active speed checked **sentence by sentence**. Hard explanations about 145 to 160 words a minute
- [ ] No stray sound after the last word of a line. No breath cut in half
- [ ] Someone has listened to it

## 3. Timeline

- [ ] `assemble.py` writes `edit.json`. Picture and sound both read it. Nobody types a time by hand
- [ ] Jokes get their own silence in the timeline before anything is drawn

## 4. Picture

- [ ] Existing sets, poses, reactions and diagrams used first. Anything new is built to be used again
- [ ] Eyes, thought, body, hands. Contacts touch, feet do not slide, props are where they were left
- [ ] One thing to look at. Background calm during explanations
- [ ] Diagrams build in the order of the sentence. Numbers true at every frame
- [ ] Still sheets reviewed scene by scene **before** any full render

## 5. Sound

- [ ] Cues read out of the picture (`cues.mjs`), never guessed
- [ ] Music quieter under explanations. No whoosh without something moving
- [ ] Voice at least 9 dB above everything else in every line
- [ ] Checked in mono and through a phone-speaker filter
- [ ] Four stems add up to the mix

## 6. Checks, run together

`gates3` body, `timing` speeds, `keys` order, `safe` labels, `cap3` hair and cap, speech recognition on the finished mix, loudness, picture edges, frozen and missing frames, private names, metadata, licences.

- [ ] A technical list (is anything broken?) and a separate artistic list (is it good?)
- [ ] What was not tested is written down

## 7. Preview (the owner approves this), then the master

- [ ] One 720 x 1280 preview. One round of notes. Then the 1080 x 1920 master, drawn fresh from the source, never enlarged from the preview
- [ ] Private upload, looked at on a real phone inside the app
- [ ] Title, description, sources and attribution ready

**Stop when** the next version would not be noticed by a viewer.

## Making about twenty a month

1. **Work in fours.** Research and write four, approve four, record four, then draw them one at a time.
2. **Reuse first.** Of every four, one may add a new set or a new diagram. The other three use what exists.
3. **Keep a shelf of parts:** reactions, reveals, clocks, molecules, the eye, the light clock, impact and fall. Add each new one to `engine/README.md` when it is made.
4. **Short by default.** A 150 second film takes roughly three times the drawing of a 50 second one.
5. **Two owner reviews an episode,** script and preview. MB001 needed nine versions because it was also building the engine.
6. Start at one or two a week, time the real work, then decide on twenty.

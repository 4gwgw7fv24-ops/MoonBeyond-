# The MoonBeyond standard

Permanent creative and educational rules for every MoonBeyond episode, set by the owner. Where this page and an older brief disagree, this page wins.

## What MoonBeyond is

An intelligent, animated scientific entertainment channel. **Main audience: about 16 to 40.** Younger viewers should still be able to follow and enjoy it. It is not children's entertainment.

A viewer aged 28 did not know what a photon was. Not knowing a word has nothing to do with age, so we explain the word and never talk down.

**The test for every episode:** the viewer leaves entertained, and knows something true about the universe that they did not know a minute earlier.

## Teaching

1. Assume curiosity. Do not assume prior knowledge.
2. Explain an unfamiliar word the moment it is first spoken, in one short phrase, then use it normally. Every such word must earn its place. If it can go, cut it.
3. Real concepts, plain sentences.
4. Say **why**, not only what, wherever the time allows.
5. Include at least one genuine discovery, experiment or measurement.
6. Never simplify into something false. If a sentence needs a condition to be true, put the condition on screen.
7. Show the idea happening. If the picture explains it, the narrator does not have to.
8. Stretch the viewer without losing them. One hard idea at a time.
9. If it does not fit in the time, cut content. Never speed up the voice.
10. Mark what is real and what is imagined, always with the same two labels: green for real, pale blue for the thought experiment.

## Comedy

Clever visual jokes, dry sarcastic narration, physical comedy, irony, consequences nobody saw coming, and background jokes that return. **The chess robot is the model:** it is never explained, it is always winning, and it rewards a second watch.

Leave silence around the big jokes.

## What we do not do

- No cute mascots. Photons, atoms and molecules are drawn as scientific illustrations, without faces. The comedy belongs to the people and machines in the world.
- No baby talk, squeaky voices, slide whistles or "boing" lettering.
- No squalor or crude jokes.
- No joke that leaves a false idea behind.
- The main character is unnamed in public. On screen, in captions, titles, descriptions and file metadata he is **YOU**, **HUMAN** or **PLAYER 1**.

## The sheet to fill in before animating

| Question | |
|---|---|
| What will the viewer learn? | |
| Which words need explaining, and in what phrase? | |
| How is each idea shown, not told? | |
| Which common misconception does it correct, or risk creating? | |
| What is the real discovery or measurement, and its source? | |
| Which moment is funniest? | |
| Which fact will they repeat to someone tomorrow? | |
| Could a curious 12 year old retell it? Would a 35 year old feel talked down to? | |

The finished example for MB001 is in `productions/MB001-TimeStops/storyboard/STORYBOARD-V5.md`.

## Checks before the owner sees it

1. Every line recognised word for word by speech recognition, and every term defined when first used.
2. Every claim checked against a source, with its condition on screen.
3. The unnamed-character rule checked in artwork, labels, captions, public text and metadata.
4. All character motion gates pass on every frame.
5. Labels and captions read at phone size, clear of faces, hands, diagrams and the app's own buttons.
6. Dark scenes read on a dim screen.
7. Say plainly what was not tested. A machine check is not proof that something is funny.

## Tools that enforce it

| Rule | Tool |
|---|---|
| Definitions, real and imagined labels, magnifying glass, photon and molecule drawings | `engine/stage/teach.js` |
| One table that cuts both picture and sound | `edit.json` in the production's film folder |
| Voice direction and word checks | `engine/audio/perform.py`, `recut.py`, `words.py` |
| Motion checks | `engine/qa/gates3.mjs`, `engine/qa/cap3.mjs` |
| No black strips at the edge of a set | `engine/qa/edges.py` |
| The permanent bedroom | `characters/conan/home/README.md` |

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

## Movement

Added after V7. The character must look as if he thinks, then moves.

1. **Eyes, head, body, hands, fingers**, in that order. Never everything at once.
2. Give a move the time a person needs:

| | Seconds |
|---|---|
| Blink, or a flick of the eyes | 0.1 to 0.25 |
| Head turn | 0.5 to 0.8 |
| Reach | 0.7 to 1.2 |
| Pick up and look at something | 1.5 to 2.5 |
| Turn the whole body | 0.7 to 1.3 |
| Confused or deadpan hold | 0.6 to 1.5 |
| Hit something | 0.1 to 0.2 |

3. Start with a small move the other way. Finish by drifting slightly past, then settling. Clothes and hair arrive last.
4. Stillness is acting. If the narrator is explaining something hard, he keeps still.
5. If a joke needs more time, give it more time. Never speed it up to fit.
6. Only impacts, falls and real sprints may be fast, and they are listed by name in the check.

## Length

Whatever the story needs. MB001 is two minutes because its story needed it. That is not a rule for the next one.

## Comedy

Clever visual jokes, dry sarcastic narration, physical comedy, irony, consequences nobody saw coming, and background jokes that return. **The chess robot is the model:** it is never explained, it is always winning, and it rewards a second watch.

Leave silence around the big jokes.

The hero is an unlucky volunteer. The narrator knows what is about to happen. He does not.

## Sound

- Record the narration one whole thought at a time, never line by line. Vary the pace. Leave real pauses.
- Music follows the story and can stop completely. Silence is a sound effect.
- Not every movement gets a noise.
- Four separate files: narration, music, ambience, effects. They must add up to the finished mix.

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

The finished example for MB001 is in `productions/MB001-TimeStops/storyboard/STORYBOARD-V7.md`, with its source register in `reports/V7-science.md`.

## Checks before the owner sees it

1. Every line recognised word for word by speech recognition, and every term defined when first used.
2. Every claim checked against a source, with its condition on screen.
3. The unnamed-character rule checked in artwork, labels, captions, public text and metadata.
4. All character motion gates pass on every frame, including movement speed and keyframe order. The important moves are also looked at frame by frame.
5. Labels and captions read at phone size, clear of faces, hands, diagrams and the app's own buttons.
6. Dark scenes read on a dim screen.
7. Say plainly what was not tested. A machine check is not proof that something is funny.

## Tools that enforce it

| Rule | Tool |
|---|---|
| Definitions, real and imagined labels, magnifying glass, photon and molecule drawings | `engine/stage/teach.js` |
| One table that cuts both picture and sound | `edit.json` in the production's film folder |
| Connected narration, word checks, timing | `engine/audio/narrate.py`, `assemble.py` |
| Motion checks | `engine/qa/gates3.mjs`, `cap3.mjs`, `timing.mjs`, `keys.mjs` |
| Four stems and the final mix | `engine/audio/mix4.py` |
| No black strips at the edge of a set | `engine/qa/edges.py` |
| The permanent bedroom | `characters/conan/home/README.md` |

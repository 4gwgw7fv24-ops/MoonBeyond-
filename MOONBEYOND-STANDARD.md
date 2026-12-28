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
7. **Weight.** The body arrives first, then the arms, then cloth and hair. A hand that pushes, leans or grips must touch what it pushes. After a fall or a hit, give him a moment to recover before the next thing happens.
8. Nothing changes in a single frame except a cut, a lamp or a printed number. A hand that swaps layers or a mouth that swaps shape reads as a mistake, even when nobody can say why. `steps.py` finds them.
9. Blur only what is truly fast, in short named windows, and never across a cut or an impact.

## Narration is a performance

Set by the owner after V7. **Reference recording: `audio/voice-samples/V7_A_natural.mp3` in MB001.** An intelligent, charismatic American man explaining something remarkable to a friend.

1. Respect punctuation and sentence structure.
2. Let important discoveries breathe.
3. Pause before revelations and after punchlines.
4. Vary the rhythm of sentences naturally.
5. Give the audience time to process what they heard.
6. Never sound nervous about finishing the script.
7. Let the picture carry moments without narration.
8. Believable delivery matters more than the number of words.

How we do that:

- One narrator, one accent, one recording quality. The enthusiastic style is for real excitement only. The dry style is for short remarks.
- Write short sentences, one idea each. **Two speeds matter, and they are different.** Overall speed is words divided by film length. Active speed is words divided by time actually speaking. A film full of pauses can score a relaxed overall speed while every sentence is still rushed. Measure both, sentence by sentence. Aim for about 145 to 160 active words a minute in hard explanations.
- Never speed a recording up. If it does not fit, cut words or let the film run longer.
- Record several takes of each thought. Compare them with the reference on pace, melody, sentence endings and pauses (`choose.py`), then check every word. A naturalness score alone never picks a take. The owner's ear is the final test.
- If a take is misheard, change the sentence, not the voice.
- Direct the voice word by word (`engine/audio/direct.py`): which word the sentence is about, where it breathes, how it lands, how fast *this* sentence goes. A flat instruction for the whole film sounds like reading.
- **Every pause must reach silence.** A machine voice likes to fill a gap with a hum, a breath or half a syllable. That is the "strange noise after the word" the owner heard in V9: 5 of its 56 pauses never went silent and 4 more had a stray sound inside. `engine/qa/voice.py` listens to every one. The limit is zero.
- A pause is made of silence, never by stretching the last word or the full stop.
- Repair the line, not the film. V10 kept every take the owner had approved and recorded only the others again, in the same voice.
- Punctuation is direction. A full stop is a landing. A comma is a breath. An ellipsis is a thought changing. Leave 0.3 to 0.6 s between ideas and more after a joke.
- Put the emphasis on the new word, not on the grammar: "called **photons**", "that's **one** tick".
- Passing speech recognition, loudness or a naturalness score proves the words are clear. It does not prove the voice sounds human. Only a listener can.
- In a joke, order matters: picture, silence, then the line. The narrator never describes what we are about to see.

## Length

Whatever the story needs. MB001 runs 2 minutes 41 because its story and its pauses needed it. That is an upper limit, not a target: a new episode should aim for 45 to 90 seconds. Going past two minutes has to be earned by something the viewer enjoys watching.

## Comedy

Clever visual jokes, dry sarcastic narration, physical comedy, irony, consequences nobody saw coming, and background jokes that return. **The chess robot is the model:** it is never explained, it is always winning, and it rewards a second watch.

Leave silence around the big jokes.

**Setup, action, consequence, reaction.** A joke with no setup is a random event, and a joke with no reaction is not finished. V8 had pigeons with no reason to be there, a man lying down for no visible reason, and a robot that gained 48,000 wins without explanation. In V9 he plays to nobody and waits for applause, he looks at the higher clock and has an idea before he lies down, and the robot's opponents time out.

- Show the **thought before the action**: he looks, he considers, he decides, he moves.
- The joke must not undo the science. When he "beats" gravity the clocks keep the difference they already built up.
- Background jokes may reward a second look. They may never move while something important is being explained.

The hero is an unlucky volunteer. The narrator knows what is about to happen. He does not.

## Sound

- Record the narration one whole thought at a time, never line by line. Vary the pace. Leave real pauses.
- Music follows the story and can stop completely. Silence is a sound effect.
- Not every movement gets a noise.
- When the story says silence, the file is silent: no hum, no hiss, no reverb tail. Establish it first, so nobody thinks the app broke.
- Quiet under difficult science, loud for launches, impacts and the passing of time. If everything is loud, nothing is.
- Four separate files: narration, music, ambience, effects. They must add up to the finished mix.

## Light

1. One light, one direction, in each place. He is lit by the same light as the room, and his shadow agrees with it.
2. Light says what is happening: warm when time runs, blue and still when it stops, dark and lit by instruments on the ship.
3. Darker and softer behind him, so he stands out without an outline trick.
4. Small lamps come on and go out gently. If a viewer looks at the background during an explanation, it is too busy.

## Camera and labels

1. One focal point at a time. If a label, a diagram and a face all move, two of them are wrong.
2. Labels that belong to the same picture take turns in the same place.
3. Move the camera for a reason: to show a reaction, to reveal something, to follow someone. Otherwise leave it still.
4. A reaction the joke depends on fills enough of the frame to read on a small phone.
5. Nothing that must be read goes under the app's title, buttons or top bar. `safe.mjs` checks every frame it samples.
6. The story should make sense with the sound off.
7. A diagram builds in the order the narrator says it. Nothing appears before its sentence.
8. The same thing means the same thing in every shot: one tick is one round trip everywhere.
9. Moving numbers must be true at every moment, not only at the end.
10. A label stays about half a second longer than it takes to read, then leaves before the next idea.

## Real and invented

The narrator says it, not only the label, and says exactly **which** part. "Freezing time? That's science fiction. But traveling into the future? We've actually done that." The wall of frozen air is a joke with a premise, never a finding.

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
| What sets up each joke, and who reacts? | |
| Could a curious 12 year old retell it? Would a 35 year old feel talked down to? | |

The finished example for MB001 is `productions/MB001-TimeStops/script/SCRIPT-V10.md`, with its source register in `reports/V10-science.md`. The V7 storyboard shows the layout of a full one.

## Checks before the owner sees it

1. Every line recognised word for word by speech recognition, and every term defined when first used.
2. Every claim checked against a source, with its condition on screen.
3. The unnamed-character rule checked in artwork, labels, captions, public text and metadata.
4. All character motion gates pass on every frame, including movement speed and keyframe order. The important moves are also looked at frame by frame.
5. Labels and captions read at phone size, clear of faces, hands, diagrams and the app's own buttons.
6. Dark scenes read on a dim screen.
7. Say plainly what was not tested. A machine check is not proof that something is funny.
8. **Keep technical and artistic review apart.** "All checks pass" means nothing is broken. It says nothing about whether the film is good. Report the two in separate sections.
9. For each source say: read in full, summary only, or search result only.

The step-by-step version is `engine/EPISODE-CHECKLIST.md`.

## Always improving, never endlessly polishing

Set by the owner after V7.

1. Keep refining while each revision makes an improvement a viewer would notice.
2. When the improvements become too small to notice, **say so and recommend final production.**
3. Write down every technique that worked, every correction and every lesson, here or in `engine/`.
4. Every new episode starts at the quality of the last one. Never below it.
5. The goal is a catalogue that keeps getting better, not one film refined forever.

**The current benchmark is the MB001 final master (V10).** After each version, ask: what would a viewer notice that they did not notice last time? If the honest answer is nothing, stop.

| Lesson from MB001 | Rule it became |
|---|---|
| V1 to V3: a stiff puppet | One solid body with joint limits |
| V4: joke labels everywhere | Show it, then say nothing |
| V5: hard words went unexplained | Define each new word once, when first said |
| V6: everything moved like fast-forward | Eyes, head, body, hands. Human speeds, measured |
| V7: the voice hurried through the best facts | Narration is a performance |
| V8: two ideas on screen at once in the light clock | Labels take turns. One idea per beat |
| V8: relaxed on average, rushed inside each sentence | Measure active speed per sentence, direct every word |
| V8: jokes without a setup | Setup, action, consequence, reaction |
| V8: ship and Earth numbers disagreed on the way to the right answer | A counter is true at every frame |
| V9: a strange noise after some words | Every pause must reach silence. Measured, limit zero |
| V7 to V9: his hand vanished from the button in one frame, and three versions missed it | Look for sudden changes, not only for broken frames |
| V7 to V9: his guitar drifted out of his hands with nobody holding it | A thing moves only when something moves it. Look at every handover as a row of frames, not as one still |
| V9: the wall calendar was a year ahead of the counter above it | Two counters on screen for the same thing always show the same number |
| V1 to V10: ten versions of one film | Two reviews by the owner per episode: script, then preview. After approval, go straight to the master |
| V10: colour from the floor looked like a stain on his trousers, and a caption was hiding it | Look at him full size with the captions off. An effect that reads as a mark on him comes off |
| V10: the master is drawn in five-second parts | A late correction redraws only the parts it touches. No full revision for a small fault |

## Tools that enforce it

| Rule | Tool |
|---|---|
| Definitions, real and imagined labels, magnifying glass, photon and molecule drawings | `engine/stage/teach.js` |
| One table that cuts both picture and sound | `edit.json` in the production's film folder |
| Word-by-word direction of the voice | `engine/audio/direct.py`, `open_voice.py` |
| Connected narration, choosing takes against the reference, word checks, timing | `engine/audio/narrate.py`, `choose.py`, `assemble.py` |
| Motion checks | `engine/qa/gates3.mjs`, `cap3.mjs`, `timing.mjs`, `keys.mjs` |
| Labels against the app's buttons, size, overlap, contrast | `engine/qa/safe.mjs` |
| Four stems and the final mix | `engine/audio/mix4.py` |
| Pauses that are really silent | `engine/qa/voice.py` |
| Nothing jumps, vanishes or swaps in one frame | `engine/qa/steps.py` |
| No black strips at the edge of a set | `engine/qa/edges.py` |
| The delivered file itself: size, colour tags, loudness, black and frozen frames, metadata, checksum | `engine/qa/qa.py --master` |
| The permanent bedroom | `characters/conan/home/README.md` |

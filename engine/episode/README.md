# Making the next episode for less

One command line tool, `ep.sh`, from an approved voice to a checked film. No step calls a paid service. The only paid step is the voice recording itself, once.

```sh
E=engine/episode/ep.sh; D=productions/MB002-Name/v1
$E $D new                      # folder from the template: BRIEF.md, LOG.md, v1/
# fill in BRIEF.md. Approve the script. Record once. Save private/voice.m4a and private/script.txt
$E $D words; $E $D numbers     # when each word is said, and its number
# write v1/beats.txt, then the scenes in v1/film/
$E $D still look.jpg 6 260 1.2 3.4 8 --scale=.45     # look at a few moments: seconds, not minutes
$E $D gate                     # anatomy, feet, speed, labels, safe areas
$E $D captions; $E $D sound
$E $D preview                  # the whole film, small and silent
$E $D master; $E $D export; $E $D check
```

**Set up once:** Node 22, FFmpeg, Chromium with Playwright, the Inter font (`fonts-inter`), and `pip install numpy scipy pillow soundfile sherpa-onnx`. `ASR=` is the folder of the free speech recogniser (`sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8`), `PY=` and `BL=` the Python to use. See `engine/README.md`.

## The files of an episode

| File | In Git | What it is |
|---|---|---|
| `BRIEF.md`, `LOG.md` | yes | The question, sources, reuse, approval. What it really cost |
| `v1/film.env` | yes | What the film is made of |
| `v1/beats.txt` | yes | When things happen, as word numbers. The script itself is not in it |
| `v1/film/*.js` | yes | The scenes |
| `v1/sound.txt` | yes | The sounds, tied to events in the picture |
| `private/` | **never** | Voice, script, word times, caption text, finished films, voice settings |
| `cache/` | **never** | Finished five-second parts, previews. Can be deleted: it is made again |

This repository is public. `private/` and `cache/` are kept out by `.gitignore`: do not force them in.

## What usually costs credits, and what stops it

| What costs | What stops it |
|---|---|
| Voice recorded again for a small change | Script approved first, one take, recorded again only line by line. `beats.txt` uses word numbers, so a new take moves the picture and sound by itself |
| Scenes written again from nothing | A new version lists the old scene folder and replaces only the files that change: `FILM="v1/film v2/film"` |
| Whole film rendered after every change | `master` compares small fingerprints of every five seconds and draws only the parts that changed |
| Times typed by hand, then corrected | Picture, captions and sound all read the same word times |
| Problems found in the finished film | `still` and `gate` find them on the page, before anything is rendered |
| Long conversations to rediscover how things work | This page, the brief and the catalogues. Start a new session by naming the episode folder and this file |

**Rules that save the most**

1. Do not draw until the script and the voice are approved.
2. Look at stills first, then the small preview, then one master. One export.
3. Build something new only if nothing in the brief's reuse table will do, and then build it to be used again.
4. Give all notes on a preview at once, with times in seconds.
5. Write real numbers in `LOG.md`. If a number is not known, leave it blank.

## Limits

- The recogniser is right about most words but can place the first word of a phrase up to 0.2 s late when it follows the last one without a pause (4 of 120 captions in MB001). If a caption feels late, correct that word's `s` in `private/words.json` and run `captions` again.
- `check` measures. It does not watch or listen. A person has to do both before anything is approved.
- The fingerprints look at every fifth frame. After a change that lasts under five frames, delete that part from `cache/VERSION/parts` by hand.
- The set, character and drawing tools are MB001's. A second channel needs its own.

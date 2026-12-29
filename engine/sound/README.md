# Sound: library and mixing template

Reusable for every MoonBeyond film. First used for MB001. Nothing here is recorded, downloaded or bought.

| File | What it is |
|---|---|
| [`sfx.py`](sfx.py) | The library: 40 sounds, each a short function. `list`, `render DIR`, `catalogue FILE` |
| [`CATALOGUE.md`](CATALOGUE.md) | Every sound: name, what it is, when to use it, its options |
| [`cues.mjs`](cues.mjs) | Reads a film's `sound.txt`. A cue can name an event of the picture (`S5.HIT`), so sound cannot drift from it |
| [`mix.py`](mix.py), [`mix.json`](mix.json) | The mixing template and its settings. Runs its own checks and fails loudly |

```sh
python engine/sound/sfx.py render audition            # hear them: audition/GROUP_NAME.wav
engine/episode/ep.sh productions/MB001-TimeStops/v11 sound
```

## Sources and licences

| Item | Source | Licence | Cost | Credit needed |
|---|---|---|---|---|
| All 40 effects | Computed by `sfx.py` in this repository from oscillators and filtered noise. No samples, no third-party audio | Original work of MoonEnterprises | 0 | No |
| Rooms and echoes | Computed by `space()` in the same file | Same | 0 | No |
| Tools: NumPy, SciPy, soundfile, FFmpeg | Open source | BSD, BSD, BSD, LGPL/GPL | 0 | No: tools leave nothing in the sound |
| Loudness method | ITU-R BS.1770-4, a public standard | None needed | 0 | No |
| Narration | Recorded by the owner's ElevenLabs account | The owner's plan decides commercial use. **Not checked here** | 0 in this work | See the plan |

If a recorded effect is ever added: keep the file name, author, page address, licence text and download date in `licences/REGISTER.md` first. CC0 or a written commercial licence only. Never "free for personal use", never ripped from video.

## The idea

**The world makes a sound only while time is running.** When time stops, the room, the street and the string stop with it, and only the viewer's own body is heard. That is a scientific point, a joke and a style in one rule. Other habits that carry over:

- Each sound has a reason you can say in a few words. If not, cut it.
- One effect per event. A label does not need a sound because it appeared.
- Repetition only where the repetition is the point (two clocks counting at different rates). Otherwise a new `seed`.
- `air_pass`, the nearest thing here to a whoosh, at most three times in a film. `reveal`, at most three times. Both are checked.
- No slide whistles, boings, record scratches, stings or applause. The joke is in the timing, and often in a silence.
- Effects do not explain a joke that the narrator is telling.
- No music under this narrator unless the owner asks for it.

## Levels

A level in `sound.txt` is the loudest tenth of a second in LUFS, before ducking. The voice sits near -16.

| Kind | Level | Examples |
|---|---|---|
| Rooms, engines, wind that stay | -46 to -38 | `room_air`, `ship_hum`, `open_air` |
| Cloth, paper, small movement | -36 to -29 | `cloth`, `paper` |
| Something the viewer should notice | -31 to -25 | `photon`, `tap`, `clock_tick`, `marker` |
| A turn in the story | -26 to -20 | `time_stop`, `reveal`, `button`, `engines` |
| The one big moment | -14 | `body_hit` |

## Mixing settings (`mix.json`)

| Setting | Value | Why |
|---|---|---|
| `voice_gain_db` | 0 | An approved voice is not touched: no gain, filter, gate or limiter |
| `duck_db` | 4 | How far the effects step back while someone speaks |
| `pocket_db`, `pocket_hz` | 5 more, 900 to 4200 Hz | Room for consonants |
| `duck_attack_s`, `hold`, `release` | .06, .3, .25 | Opens before the word and holds between words, so nothing pumps |
| `highpass_hz` | 32 | Rumble no phone or headphone needs |
| `ceiling_dbtp` | -1 | Only the effects give way to stay under it |
| `mute_fade_s` | .05 | Into a silence written as `mute FROM TO` |

An episode can override any of these with its own `mix.json` beside `sound.txt`. `duck=0` on a cue leaves it at full level for a moment that belongs to it.

## What is checked on every run

Voice identical to the approved recording (mix minus effects). Written silences exactly zero. Loudness and true peak. Voice at least 14 dB over the effects between 300 and 4000 Hz, 98% of speaking time. Every cue marked `hit=1` found in the finished sound within one frame of its event. No sound repeated exactly. Mono. How much is left on a phone speaker. Effects the voice covers completely, which should be cut or raised.

**What these checks cannot do:** say whether it sounds good. Someone has to listen, on headphones and on a phone.

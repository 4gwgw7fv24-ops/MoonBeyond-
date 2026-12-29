# MB001, definitive edition (V11): "If Time Stood Still"

2 minutes 24 seconds (144.300 s, 4,329 frames), 1080 x 1920, 30 frames a second. The narration is the owner's approved recording. The film, the recording, the script and the caption text are **private**: they live in `productions/MB001-TimeStops/private/`, which Git ignores. V10 is untouched in `../v10/` and `../final/`.

| File | What it is |
|---|---|
| `film.env` | What the film is made of |
| `beats.txt`, `edit.json` | When things happen, tied to word numbers of the recording |
| `film/*.js` | The scenes that differ from V10. Everything else is read from `../v10/film` |
| `sound.txt`, `sound.json` | 113 sound cues, tied to events in the picture |

```sh
E=engine/episode/ep.sh; D=productions/MB001-TimeStops/v11
$E $D gate; $E $D captions; $E $D sound          # measured on the page, nothing rendered
$E $D master                                     # draws only the five-second parts that changed
$E $D export; $E $D check
```

Without the private folder, `page`, `still`, `gate`, `preview` and `master` still work, because `edit.json` holds the times. Captions, sound and export need it.

What changed and what was checked: [`../final/MB001_DEFINITIVE_QA.md`](../final/MB001_DEFINITIVE_QA.md).

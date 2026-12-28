# Where files should live

**Problem.** The repository's history holds about 880 MB, nearly all of it finished videos, sound files and copies of drawings. Each version of MB001 added about 110 MB. Git keeps every old copy for ever, so deleting a file does not make the repository smaller.

**Nothing has been moved or deleted.** This is a recommendation.

| What | Where | Why |
|---|---|---|
| Code, scripts, film source, timing, narration text, source registers | Git, as now | Small. This is what rebuilds everything |
| Character art, plates and sets in current use | Git, as now | Needed to render. Changes rarely |
| Approved voice takes | Git, as FLAC | Small, and cannot be recreated exactly |
| Previews, comparisons, contact sheets | GitHub Releases, one per episode | Free, up to 2 GB a file, linked to the exact version of the code |
| Final masters and stems | GitHub Releases **and** one copy you own, for example an external drive | Two copies in two places |
| Test renders, single frames, unused takes | Nowhere. Recreate them | |

**This repository is public** (seen on GitHub, 28 December 2026). Anyone can open it, including the older previews. So the finished MB001 films are **not** in Git: `.gitignore` keeps out the master, the phone copy, the narration file and the V9 to V10 comparisons. They went to the owner directly. When the repository is private, delete those lines from `.gitignore` and add the files.

If they are ever lost, the source here makes them again: `v10/build.sh lay`, `page` and `sound`, then `engine/stage/render4.mjs` and `engine/stage/deliver.sh`. About an hour. No older version was removed.

**For the next episode:** put only the source in Git, about 10 to 20 MB each, and publish the videos as a Release. That needs no money and no migration, and the repository stops growing fast at once.

**Later, only with your approval:** shrinking the existing history means rewriting it. Before that: a complete copy of the repository on a drive you own, a test that the copy opens and builds, and a list of what would be removed. There is no urgency. It works as it is.

GitHub Releases limits were stated from general knowledge and should be confirmed on GitHub's own page before relying on them. Releases on a private repository stay private. Releases on a public one are public.

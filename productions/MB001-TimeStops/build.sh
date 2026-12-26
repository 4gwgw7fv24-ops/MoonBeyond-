#!/bin/bash
# build.sh performance|wall|opening|light   -> page.html and a silent picture master. Sound is laid on afterwards by sound.sh, so either can change alone.
set -e; cd "$(dirname "$0")/../.."; R=$PWD; P=productions/MB001-TimeStops; n=$1; O=${OUT:-$P/previews}; mkdir -p "$O"
case $n in performance) f=test1_performance; d=10;; wall) f=test2_wall; d=10;; opening) f=opening; d=15; w=$P/audio/voices/${VOICE:-v2_fenrir}/words.json;; light) f=light; d=10; w=$P/audio/voices/light_fenrir/words.json;; esac
node engine/stage/build.mjs characters/conan/rig/conan.js,characters/conan/rig/views.js,characters/conan/rig/act.js,engine/stage/toon.js,$P/scenes/$f.js,$P/scenes/film_$n.js "$O/$n.html" $d $w
PUPPETEER_DIR=$R/engine/stage CHROME=$R/engine/stage/chrome.sh node .claude/skills/bang-motion/scripts/kanvas.mjs mp4 "$O/$n.html" "$O/$n.picture.mp4" 30

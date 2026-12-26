#!/bin/bash
# build.sh performance|wall|opening|light   -> page.html and a silent picture master. Sound is laid on afterwards by sound.sh, so either can change alone.
set -e; cd "$(dirname "$0")/../.."; R=$PWD; P=productions/MB001-TimeStops; n=$1; O=${OUT:-$P/previews}; mkdir -p "$O"
case $n in performance) f=test1_performance; d=10;; wall) f=test2_wall; d=10;; opening) f=opening; d=15; w=$P/audio/voices/${VOICE:-v2_fenrir}/words.json;; light) f=light; d=10; w=$P/audio/voices/light_fenrir/words.json;; esac
case $n in opening_v2) f=x; d=15; w=$P/audio/voices/${VOICE:-v2_fenrir}/words.json; X=$P/scenes/room.js,$P/scenes/street.js,$P/scenes/opening_v2.js,$P/scenes/opening_city.js; pl=bedroom,table,facade,ground;;
wall_v2) f=x; d=9.5; w=$P/audio/voices/wall_fenrir/words.json; X=$P/scenes/room.js,$P/scenes/street.js,$P/scenes/wall_v2.js; pl=facade,ground;;
light_v2) f=x; d=10; w=$P/audio/voices/light_fenrir/words.json; X=$P/scenes/room.js,$P/scenes/street.js,$P/scenes/light_v2.js; pl=facade,ground;;
dilation) f=x; d=15; w=$P/audio/voices/dilation_fenrir/words.json; X=$P/scenes/room.js,$P/scenes/street.js,$P/scenes/earth.js,$P/scenes/dilation.js; pl=bedroom,table,facade,ground,cockpit,dash;;
reel_v06) f=x; d=14; X=$P/scenes/room.js,$P/scenes/street.js,$P/scenes/earth.js,$P/scenes/dilation.js,$P/scenes/reel_v06.js; pl=facade,ground,cockpit;; esac
node engine/stage/build.mjs characters/conan/rig/conan.js,characters/conan/rig/views.js,characters/conan/rig/poses.js,characters/conan/rig/act.js,engine/stage/toon.js,engine/stage/world.js,${X:-$P/scenes/$f.js},$P/scenes/film_$n.js "$O/$n.html" $d $w ${pl:+--plates=$P/plates:$pl}
PUPPETEER_DIR=$R/engine/stage CHROME=$R/engine/stage/chrome.sh node .claude/skills/bang-motion/scripts/kanvas.mjs mp4 "$O/$n.html" "$O/$n.picture.mp4" 30

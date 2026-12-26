#!/bin/bash
# V3 reels. build.sh page NAME|all            one HTML page per reel, in OUT (default previews/)
#           build.sh still NAME sheet.jpg COLS WIDTH t1 t2 ... [--scale=.5]
#           build.sh film NAME [workers=4 scale=1 from= to=]    silent picture, 30 fps
#           build.sh sound NAME               original effects and music laid over the picture (PY = python with numpy, scipy, soundfile)
#           build.sh gate NAME|all            skeleton gates; build.sh cap = hair-through-cap gate
set -e; cd "$(dirname "$0")/../../.."; P=productions/MB001-TimeStops; C=characters/conan; V=engine/stage; O=${OUT:-$P/previews}; mkdir -p $O; cmd=$1; n=$2; shift 2 || shift 1
ALL="reel_a reel_b reel_c reel_d reel_e"
BASE=$V/three.min.js,$V/toon.js,$V/world.js,$C/rig/conan.js,$C/rig/views.js,$C/rig/poses.js,$C/rig/act.js,$V/rig3.js,$V/toon3.js,$C/v07/model.js,$C/v07/suit.js,$C/v07/look.js,$V/motion3.js,$C/v07/clips.js,$V/kit3.js
SETS=$P/scenes/room.js,$P/scenes/street.js,$P/scenes/earth.js
page() { local d x= pl=; case $1 in reel_a) d=10.4;; reel_b) d=13.8;; reel_c) d=10.4;; reel_d) d=9;; reel_e) d=10.4;; cmp_*) d=5.4;; esac
  case $1 in reel_[bcd]) x=,$SETS; pl=facade,ground;; reel_e) x=,$SETS,$P/scenes/dilation.js; pl=facade,ground,ship3,console3,props3,glass,bedroom;; esac
  local f=$P/v3/$1.js; [ -f $f ] || f=$P/v3/pipelines/$1.js; node $V/build.mjs $BASE$x,$f $O/$1.html $d ${pl:+--plates=$P/plates:$pl} > /dev/null; }
case $cmd in
  page) [ "$n" = all ] && n=$ALL; for r in $n; do page $r & done; wait;;
  still) page $n; node $V/shots.mjs $O/$n.html "$@";;
  film) page $n; node $V/render3.mjs $O/$n.html $O/$n.picture.mp4 "$@";;
  sound) D=$P/audio/stems/$n; mkdir -p $D; $PY engine/audio/cartoon.py $P/audio/score/$n.py $D; $PY engine/audio/mix.py - - $D $O/$n.wav; ffmpeg -v error -y -i $O/$n.picture.mp4 -i $O/$n.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest $O/$n.mp4;;
  gate) [ "$n" = all ] && n=$ALL; for r in $n; do page $r; done; node engine/qa/gates3.mjs $(for r in $n; do echo $O/$r.html; done);;
  cap) node $V/build.mjs $BASE,engine/qa/cap3_scene.js $O/cap_test.html 584 > /dev/null; node engine/qa/cap3.mjs $O/cap_test.html 4;;
  *) sed -n 2,7p "$0";;
esac

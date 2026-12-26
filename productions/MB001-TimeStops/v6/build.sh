#!/bin/bash
# V6 film. build.sh page | still sheet.jpg COLS WIDTH t1 t2 ... [--scale=.5] | film [workers=4 scale=1 from= to=] | sound | gate | cap      OUT = work folder (default previews/)
set -e; cd "$(dirname "$0")/../../.."; P=productions/MB001-TimeStops; C=characters/conan; V=engine/stage; O=${OUT:-$P/previews}; mkdir -p $O; cmd=$1; shift || true
BASE=$V/three.min.js,$V/toon.js,$V/world.js,$C/rig/conan.js,$C/rig/views.js,$C/rig/poses.js,$C/rig/act.js,$V/rig3.js,$V/toon3.js,$C/v08/model.js,$C/v07/suit.js,$C/v07/look.js,$C/v08/look.js,$C/v08/press.js,$V/motion3.js,$V/grip3.js,$C/v07/clips.js,$V/kit3.js,$V/life3.js,$C/v08/poses.js,$V/teach.js
SCENES=$P/scenes/room.js,$P/scenes/street.js,$P/scenes/opening_city.js,$P/scenes/earth.js,$P/scenes/dilation.js,$P/scenes/light_v2.js,$C/home/home.js
PL=facade4,ground,ship3,console3,props3,glass,home,home10,homenear,homenear10,homelab
page() { EDIT=$(tr -d '\n' < $P/v6/edit.json) node -e "const fs=require('fs');fs.writeFileSync('$O/99_film.js',fs.readFileSync('$P/v6/film/99_film.js','utf8').replace('__EDIT__',()=>process.env.EDIT))"
  node $V/build.mjs $BASE,$SCENES,$(ls $P/v6/film/[0-8]*.js | sort | paste -sd,),$O/99_film.js $O/v6.html 60 $P/audio/voices/v5_fenrir/words.json --plates=$P/plates:$PL > /dev/null; }
case $cmd in
  page) page;;
  still) page; node $V/shots.mjs $O/v6.html "$@" | grep -v "GL Driver\|GL_CLOSE";;
  film) page; node $V/render3.mjs $O/v6.html $O/v6.picture.mp4 "$@";;
  sound) D=$P/audio/stems/v6; mkdir -p $D; A=$P/audio/voices/v5_fenrir; $PY engine/audio/cartoon.py $P/audio/score/v6.py $D; $PY engine/audio/mix.py $A/vo.wav $A/lines.json $D $O/v6.wav;;
  gate) page; node engine/qa/gates3.mjs $O/v6.html;;
  cap) node $V/build.mjs $BASE,engine/qa/cap3_scene.js $O/cap8.html 584 > /dev/null; node engine/qa/cap3.mjs $O/cap8.html ${1:-4};;
esac

#!/bin/bash
# V10 film. build.sh lay | page | still sheet.jpg COLS WIDTH t1 t2 ... [--scale=.5] | film [workers=4 scale=1 from= to=] | sound | gate | timing | cap      OUT = work folder (default previews/)
set -e; cd "$(dirname "$0")/../../.."; P=productions/MB001-TimeStops; C=characters/conan; V=engine/stage; O=${OUT:-$P/previews}; mkdir -p $O; cmd=$1; shift || true; VO=$P/audio/voices/v10_fenrir
BASE=$V/three.min.js,$V/toon.js,$V/world.js,$C/rig/conan.js,$C/rig/views.js,$C/rig/poses.js,$C/rig/act.js,$V/rig3.js,$V/toon3.js,$C/v08/model.js,$C/v07/suit.js,$C/v07/look.js,$C/v08/look.js,$C/v10/look.js,$C/v08/folds.js,$C/v08/press.js,$V/motion3.js,$V/grip3.js,$C/v07/clips.js,$V/kit3.js,$V/life3.js,$V/perform7.js,$C/v10/act.js,$C/v08/poses.js,$V/teach.js
SCENES=$P/scenes/room.js,$P/scenes/street.js,$P/scenes/opening_city.js,$P/scenes/earth.js,$P/scenes/dilation.js,$P/scenes/light_v2.js,$C/home/home.js
PL=facade4,ground,ship3,console3,props3,glass,home,home10,homenear,homenear10,homelab
page() { mkdir -p $O/film; cp $P/v10/film/*.js $O/film/; EDIT=$(tr -d '\n' < $P/v10/edit.json) node -e "const fs=require('fs');fs.writeFileSync('$O/film/00_a.js',fs.readFileSync('$P/v10/film/00_a.js','utf8').replace('__EDIT__',()=>process.env.EDIT))"
  # a caption leaves when the word has been said, even if the timeline then holds a pause on it
  node -e "const fs=require('fs');fs.writeFileSync('$O/words.cap.json',JSON.stringify(JSON.parse(fs.readFileSync('$VO/words.json','utf8')).map(w=>({...w,e:Math.min(w.e,w.s+.28+.075*w.w.length)}))))"
  node $V/build.mjs $BASE,$SCENES,$(ls $O/film/*.js | sort | paste -sd,) $O/v10.html $(node -p "require('./$P/v10/edit.json').duration") $O/words.cap.json --plates=$P/plates:$PL > /dev/null; }
case $cmd in
  lay) $PY engine/audio/assemble.py $P/v10/narration.json ${TAKES:-$O/takes} $P/v10/timing.json $VO --asr $ASR 2>&1 | grep -v "^\s*$\|resampler\|sample_rate";;
  page) page;;
  still) page; node $V/shots.mjs $O/v10.html "$@" | grep -v "GL Driver\|GL_CLOSE";;
  film) page; node $V/render3.mjs $O/v10.html $O/v10.picture.mp4 "$@";;
  sound) node $P/v10/cues.mjs $O/v10.html $P/v10/cues.json; D=$O/buses; mkdir -p $D; $PY engine/audio/cartoon.py $P/audio/score/v10.py $D; $PY engine/audio/mix4.py $VO/vo.wav $VO/lines.json $D $O/v10.wav $P/audio/stems/v10;;
  gate) page; node engine/qa/gates3.mjs $O/v10.html;;
  timing) node engine/qa/timing.mjs $O/v10.html $O/timing.json "$@";;
  cap) node $V/build.mjs $BASE,engine/qa/cap3_scene.js $O/cap10.html 584 > /dev/null; node engine/qa/cap3.mjs $O/cap10.html ${1:-4};;
esac

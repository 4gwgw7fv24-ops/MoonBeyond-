#!/bin/bash
# One tool for every episode. Nothing here calls a paid service. usage: ep.sh productions/EPISODE/VERSION command [...]
#   new                   makes the episode folder from engine/episode/template
#   words                 word times of the approved voice (needs ASR=folder of the free recogniser, PY=python with sherpa-onnx)
#   numbers               the numbered words, for writing beats.txt
#   page                  beats.txt + film/*.js -> one web page that is the film
#   still out.jpg COLS WIDTH t1 t2 ... [--scale=.5] [--crop=x,y,w,h]      a contact sheet, in seconds not minutes
#   shots out.jpg [step]  a contact sheet of the whole film
#   gate                  joints, feet, jitter, speed, label size and safe areas, measured on the page
#   preview               the whole film at 360 x 640, silent
#   captions              private/captions.txt + word times -> one caption layer, kept apart from the picture
#   sound                 sound.txt -> effects stem and mix, with checks. The voice is not touched
#   master                full-size picture. Finished five-second parts are kept; only parts that changed are drawn again
#   export                one encode of picture + captions + mix, a phone copy, and a copy with the untouched voice only
#   check                 every automatic check on the exported film
# Work files go to OUT (default productions/EPISODE/cache/VERSION), which git ignores.
set -e; cd "$(dirname "$0")/../.."; D=${1%/}; cmd=$2; shift 2; EP=$(dirname "$D"); VER=$(basename "$D")
if [ "$cmd" = new ]; then [ ! -e "$D" ] || { echo "$D is already there"; exit 1; }; mkdir -p "$EP/private"; cp -r --update=none engine/episode/template/*.md "$EP/"; cp -r engine/episode/template/v1 "$D"; sed -i "s/EPISODE_DRAFT/$(basename "$EP")_$VER/; s/\"v1\/film\"/\"$VER\/film\"/" "$D/film.env"; echo "$D is ready. Put voice.m4a and script.txt in $EP/private (never in Git), then: words, numbers, beats.txt"; exit; fi
O=${OUT:-$EP/cache/$VER}; mkdir -p "$O"; . "$D/film.env"; PB=${BL:-python3}; HTML=$O/$VER.html
page() { mkdir -p "$O/film"; rm -f "$O"/film/*.js; [ -z "$KIT" ] || cp "$KIT"/*.js "$O/film/"; for f in $FILM; do cp "$EP/$f"/*.js "$O/film/"; done; if [ -f "$EP/$WORDS" ] || [ ! -f "$D/edit.json" ]; then node engine/episode/beats.mjs "$EP/$WORDS" "$D/beats.txt" "$D/edit.json" "$DURATION" > /dev/null; fi   # without the private words the committed edit.json is used
  EDIT=$(tr -d '\n' < "$D/edit.json") node -e "const fs=require('fs'),d='$O/film/';for(const f of fs.readdirSync(d)){const s=fs.readFileSync(d+f,'utf8');if(s.includes('__EDIT__'))fs.writeFileSync(d+f,s.replace('__EDIT__',()=>process.env.EDIT))}"
  node engine/stage/build.mjs "$BASE,$SCENES,$(ls "$O"/film/*.js | sort | paste -sd,)" "$HTML" "$DURATION" ${PLATES:+--plates=${PLATEDIR:-$EP/plates}:$PLATES} > /dev/null; }
{   # read to the end before anything runs, so this file can be edited while a render is going
case $cmd in
  words) "${PY:-python3}" engine/audio/align.py "$EP/$VOICE" "$EP/$SCRIPT" "$EP/$WORDS" --asr "$ASR";;
  numbers) node engine/episode/beats.mjs "$EP/$WORDS";;
  page) page; echo "$HTML";;
  still) page; node engine/stage/shots.mjs "$HTML" "$@" 2>&1 | grep -v "GL Driver\|GL_CLOSE";;
  shots) page; node engine/stage/shots.mjs "$HTML" "$1" 12 160 $(seq 0 "${2:-1}" "$(node -p "$DURATION-.05")") --scale=.25 | grep -v "GL Driver\|GL_CLOSE";;
  gate) page; node engine/qa/gates3.mjs "$HTML" & a=$!; node engine/qa/timing.mjs "$HTML" "$O/timing.json" --gate | grep "pass\|FAIL" & b=$!; node engine/qa/safe.mjs "$HTML" --fps=4 --jobs=2 --json="$O/safe.json" & c=$!; r=0; wait $a || r=1; wait $b || r=1; wait $c || echo "read the LOOK and FAIL lines of the label check"; exit $r;;
  preview) page; rm -rf "$O/pv"; node engine/stage/render4.mjs "$HTML" "$O/pv" "$O/preview.mp4" w=360 ss=1 q=.9 crf=16 | tail -1;;
  captions) "$PB" engine/captions/captions.py "$EP/$WORDS" "$EP/$CAPTIONS" "$O/$VER.ass" srt="$O/$VER.srt";;
  sound) [ -f "$HTML" ] || page; node engine/sound/cues.mjs "$HTML" "$D/sound.txt" "$D/sound.json"; "$PB" engine/sound/mix.py "$EP/$VOICE" "$D/sound.json" "$O/mix" $([ ! -f "$D/mix.json" ] || echo "$D/mix.json") --length="$DURATION";;
  master) page; cp "$HTML" "$O/master.html"; node engine/stage/stale.mjs "$O/master.html" "$O/parts"; node engine/stage/render4.mjs "$O/master.html" "$O/parts" "$O/picture.mp4"; node engine/stage/stale.mjs "$O/master.html" "$O/parts" --save;;
  export) K=$(node -p "Math.min(9000,Math.floor(750000/$DURATION)-70)"); # under 100 MB, and no more than a phone can use
     X=$EP/private/delivery; mkdir -p "$X"; bash engine/stage/deliver.sh "$O/picture.mp4" "$O/mix/mix.wav" "$X/$NAME.mp4" "$K" 1080 320 "$O/$VER.ass"
    ffmpeg -v error -y -i "$X/$NAME.mp4" -i "$EP/$VOICE" -map 0:v -map 1:a -c copy -map_metadata -1 -movflags +faststart "$X/${NAME}_voice-only.mp4"; ffmpeg -v error -y -i "$X/$NAME.mp4" -vf scale=720:-2:flags=lanczos -c:v libx264 -preset slow -tune animation -b:v 1300k -maxrate 3000k -bufsize 3000k -pix_fmt yuv420p -c:a aac -b:a 128k -map_metadata -1 -movflags +faststart "$X/${NAME}_phone.mp4"; cp "$O/mix/sfx.wav" "$X/${NAME}_effects.wav"; [ ! -f "$O/$VER.srt" ] || cp "$O/$VER.srt" "$X/$NAME.srt"; ls -la "$X";;
  check) "$PB" engine/qa/final.py "$EP/private/delivery/$NAME.mp4" --picture="$O/picture.mp4" --voice="$EP/$VOICE" --mix="$O/mix/mix.wav" --captions="$O/$VER.ass" --duration="$DURATION" --loop="${LOOP:-0}" $EXPECT --cues="$D/sound.json" --labels="$O/safe.json" --copy="$EP/private/delivery/${NAME}_voice-only.mp4" "$@";;
  *) sed -n '2,17p' "$0"; exit 1;;
esac; exit; }

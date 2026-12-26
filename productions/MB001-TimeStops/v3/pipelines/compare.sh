#!/bin/bash
# compare.sh v2v3 | pipelines   side-by-side films, landscape 1920x1080, silent. OUT holds the built pictures; FONT = any bold ttf
set -e; cd "$(dirname "$0")/../../../.."; P=productions/MB001-TimeStops/previews; O=${OUT:-$P}; FF="ffmpeg -v error -y"; T=$(mktemp -d); D="drawtext=fontfile=$FONT:fontcolor=white"
BG="color=0x12161D:s=1920x1080:r=30"
if [ "$1" = v2v3 ]; then i=0
  while read a s b u d n; do i=$((i+1)); $FF -ss $s -t $d -i $P/$a.mp4 -ss $u -t $d -i $O/$b.picture.mp4 -f lavfi -t $d -i "$BG" -filter_complex "[0:v]fps=30,scale=608:1080,setsar=1[l];[1:v]fps=30,scale=608:1080,setsar=1[r];[2:v][l]overlay=330:0[x];[x][r]overlay=982:0,$D:fontsize=84:text=V2:x=(330-tw)/2:y=440,$D:fontsize=84:text=V3:x=1590+(330-tw)/2:y=440,$D:fontsize=34:text='${n//_/ }':x=(330-tw)/2:y=560:fontcolor=0xF2C93C[v]" -map "[v]" -an -c:v libx264 -crf 17 -pix_fmt yuv420p $T/$i.mp4 < /dev/null; echo "file $T/$i.mp4" >> $T/l
  done <<L
reel_v06 0.0 reel_a 0.3 2.6 TURNING
reel_v06 2.75 reel_b 6.1 1.9 RUN_AND_BRAKE
reel_v06 7.0 reel_b 10.6 1.8 JUMP
reel_v06 10.0 reel_a 3.12 0.7 HIGH_CAMERA
reel_v06 9.5 reel_a 3.95 0.5 LOW_CAMERA
reel_v06 10.8 reel_a 6.6 1.45 CAP_OFF
wall_v2 1.5 reel_d 1.15 1.75 THE_WALL
reel_v06 12.45 reel_e 2.7 1.5 SPACESHIP
L
  $FF -f concat -safe 0 -i $T/l -c copy -movflags +faststart $P/v3_vs_v2.mp4
else $FF -i $O/cmp_a.picture.mp4 -framerate 15 -i $O/cmp_b/%04d.png -i $O/cmp_d.picture.mp4 -f lavfi -t 5.4 -i "$BG" -f lavfi -t 5.4 -i "color=0xB7D0DB:s=608x1080:r=30" -filter_complex "[0:v]scale=608:1080[a];[1:v]fps=30,scale=608:1080[b0];[4:v][b0]overlay=0:0,$D:fontsize=32:text='B\: BLENDER':fontcolor=black:x=(w-tw)/2:y=988[b];[2:v]scale=608:1080[d];[3:v][a]overlay=24:0[x];[x][b]overlay=656:0[y];[y][d]overlay=1288:0[v]" -map "[v]" -an -t 5.4 -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart $P/v3_pipelines.mp4; fi; rm -r $T

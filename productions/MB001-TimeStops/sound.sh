#!/bin/bash
# sound.sh NAME   cue sheet -> stems -> mix -> laid over the picture. PY=python with numpy/scipy/soundfile
# V1 previews: performance wall opening light. V2 previews: reel_v06 opening_v2 wall_v2 light_v2 dilation
set -e; cd "$(dirname "$0")/../.."; P=productions/MB001-TimeStops; n=$1; O=${OUT:-$P/previews}; D=$P/audio/stems/$n; mkdir -p $D; v=
case $n in opening|opening_v2) v=${VOICE:-v2_fenrir};; light|light_v2) v=light_fenrir;; wall_v2) v=wall_fenrir;; dilation) v=dilation_fenrir;; esac
V=-; L=-; [ -n "$v" ] && V=$P/audio/voices/$v/vo.wav && L=$P/audio/voices/$v/lines.json
$PY engine/audio/cartoon.py $P/audio/score/$n.py $D; $PY engine/audio/mix.py $V $L $D $O/$n.wav
ffmpeg -v error -y -i $O/$n.picture.mp4 -i $O/$n.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest $O/$n.mp4

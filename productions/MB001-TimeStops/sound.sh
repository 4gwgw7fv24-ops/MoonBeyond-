#!/bin/bash
# sound.sh performance|wall|opening|light   stems -> mix -> laid over the picture. PY=python with numpy/scipy/soundfile
set -e; cd "$(dirname "$0")/../.."; P=productions/MB001-TimeStops; n=$1; O=${OUT:-$P/previews}; D=$P/audio/stems/$n; mkdir -p $D; V=-; L=-
case $n in opening) V=$P/audio/voices/${VOICE:-v2_fenrir}/vo.wav; L=${V%vo.wav}lines.json;; light) V=$P/audio/voices/light_fenrir/vo.wav; L=${V%vo.wav}lines.json;; esac
$PY engine/audio/cartoon.py $P/audio/score/$n.py $D; $PY engine/audio/mix.py $V $L $D $O/$n.wav
ffmpeg -v error -y -i $O/$n.picture.mp4 -i $O/$n.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest $O/$n.mp4

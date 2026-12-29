#!/bin/bash
# Delivery files from a master: one near-lossless picture (render4.mjs) and one finished mix.
#   deliver.sh picture.mp4 mix.wav out.mp4 [kbit=4680] [width=1080] [audio_kbit=256] [captions.ass]      captions are drawn once, here, on the scaled picture
# H.264 High, two passes, Rec.709 tagged, a keyframe at least every 2 s, AAC stereo 48 kHz, index at the front, no personal metadata.
# 4680 kbit/s puts 161 s of 1080 x 1920 at 99.5 MB, just under the 100 MiB a file may have on GitHub. For another length: kbit = 750000 / seconds. A phone copy: 1300 720 128
set -e; I=$1; A=$2; O=$3; K=${4:-4680}; W=${5:-1080}; AK=${6:-256}; C=$7; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
F=""; [ "$W" = 1080 ] || F="scale=$W:-2:flags=lanczos+accurate_rnd"; [ -z "$C" ] || F="${F:+$F,}ass=$C"; VF=(); [ -z "$F" ] || VF=(-vf "$F"); [ "$W" -ge 1080 ] && L=4.2 || L=3.2
X=(-c:v libx264 -b:v "${K}k" -preset slow -tune animation -profile:v high -level $L -pix_fmt yuv420p -g 60 -x264-params "aq-mode=3:open-gop=0:vbv-maxrate=$((K * 17 / 4)):vbv-bufsize=$((K * 17 / 4))" -color_range tv -color_primaries bt709 -color_trc bt709 -colorspace bt709)
ffmpeg -v error -y -i "$I" "${VF[@]}" "${X[@]}" -pass 1 -passlogfile "$T/p" -an -f null /dev/null
ffmpeg -v error -y -i "$I" -i "$A" -map 0:v -map 1:a "${VF[@]}" "${X[@]}" -pass 2 -passlogfile "$T/p" -c:a aac -b:a "${AK}k" -ar 48000 -ac 2 -map_metadata -1 -map_chapters -1 -metadata:s:a:0 language=eng -movflags +faststart "$O"
ls -la "$O" | awk '{print $5 " bytes  " $9}'; sha256sum "$O" | cut -c1-64

#!/bin/sh
# Add generated sound without changing a single compressed picture.
set -eu
cd "$(dirname "$0")"
mkdir -p tmp
export TMPDIR="$PWD/tmp" PYTHONDONTWRITEBYTECODE=1
input="$1"
result="${2:-output.mp4}"
python3 foley.py tmp/foley.wav
ffmpeg -nostdin -hide_banner -v error -y -xerror -i "$input" -i tmp/foley.wav \
    -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -profile:a aac_low -b:a 256k -ar 48000 \
    -ac 2 -movie_timescale 48000 -video_track_timescale 12288 -movflags +faststart \
    tmp/deliver-av.mp4
test "$(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 tmp/deliver-av.mp4)" = 497
test "$(ffprobe -v error -select_streams a:0 -show_entries stream=duration_ts -of csv=p=0 tmp/deliver-av.mp4)" = 994000
mv -f tmp/deliver-av.mp4 "$result"


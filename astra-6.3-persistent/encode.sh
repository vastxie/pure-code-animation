#!/bin/sh
# Picture comes exclusively from the sequence of numbered RGB renders.
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD/tmp"
frames="${1:-tmp/master}"
result="${2:-output.mp4}"
mkdir -p tmp
ffmpeg -nostdin -hide_banner -v error -y -xerror -threads 4 \
  -framerate 24 -start_number 0 -i "$frames/%03d.png" -map 0:v:0 \
  -an -frames:v 497 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1" \
  -c:v libx264 -crf 13 -threads 6 -preset fast -pix_fmt yuv420p \
  -color_primaries bt709 -colorspace bt709 -color_trc bt709 -video_track_timescale 12288 \
  -movflags +faststart tmp/latest-encoded.mp4
test "$(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 tmp/latest-encoded.mp4)" = 497
./mux.sh tmp/latest-encoded.mp4 "$result"


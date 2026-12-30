#!/usr/bin/env bash
set -euo pipefail

# Encode out/r_%04d.png -> output.mp4 (1080x1920, 24 fps, 497 frames)
cd "$(dirname "$0")"
out_file="${1:-output.mp4}"
ffmpeg -v error -y -framerate 24 -start_number 0 -i out/r_%04d.png -frames:v 497 \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" \
  -c:v libx264 -preset slow -crf 13 -profile:v high \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -movflags +faststart "$out_file"
ffprobe -v error -count_frames -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_frames,duration -of default=nw=1 "$out_file"

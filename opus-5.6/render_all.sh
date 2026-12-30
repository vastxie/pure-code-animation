#!/usr/bin/env bash
set -euo pipefail

# Render all 497 frames (1080x1920) with N parallel headless Blender processes.
# Usage: ./render_all.sh [N]   (default: 4)
cd "$(dirname "$0")"
n="${1:-4}"
mkdir -p out

pids=()
for ((k=0; k<n; k++)); do
  frames=""
  for ((f=0; f<497; f++)); do
    if (( (f / 8) % n == k )); then
      frames="${frames:+${frames},}${f}"
    fi
  done
  OUTD="$PWD/out" ./run.sh src/render.py "$frames" > "out/log_${k}.txt" 2>&1 &
  pids+=("$!")
done

for pid in "${pids[@]}"; do
  wait "$pid"
done

cat out/log_*.txt

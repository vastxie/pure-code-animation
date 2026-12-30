#!/usr/bin/env bash
set -euo pipefail

BLENDER_BIN="${BLENDER_BIN:-}"
if [[ -z "$BLENDER_BIN" ]]; then
  if command -v blender >/dev/null 2>&1; then
    BLENDER_BIN="$(command -v blender)"
  elif [[ -x "/Applications/Blender.app/Contents/MacOS/Blender" ]]; then
    BLENDER_BIN="/Applications/Blender.app/Contents/MacOS/Blender"
  else
    echo "Error: Blender not found. Install Blender or set BLENDER_BIN=/path/to/blender" >&2
    exit 1
  fi
fi

script="$1"
shift
set +e
"$BLENDER_BIN" -b --factory-startup --python-exit-code 1 --python "$script" -- "$@" 2>&1 \
  | awk '!/^(Blender|$)/ && !/Push constants/'
rc=${PIPESTATUS[0]}
set -e
exit "$rc"

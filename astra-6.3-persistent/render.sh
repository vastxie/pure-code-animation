#!/bin/sh
# Rebuild in a fresh directory. Does not depend on any video, stills or review files.
set -eu
cd "$(dirname "$0")"
mkdir -p tmp
export TMPDIR="$PWD/tmp" PYTHONDONTWRITEBYTECODE=1
export PYTHONPYCACHEPREFIX="$PWD/tmp/pycache" XDG_CACHE_HOME="$PWD/tmp/cache"
./build.sh
dest="${1:-rebuild.mp4}"
python3 film.py 0:497 -s3 -w1080 -j "${JOBS:-4}" --png -o tmp/rebuilt
./encode.sh tmp/rebuilt "$dest"


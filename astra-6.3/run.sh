#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p temp proof
export TMPDIR="$PWD/temp"
export PYTHONDONTWRITEBYTECODE=1
sh build.sh
python3 -B film.py
python3 -B verify.py


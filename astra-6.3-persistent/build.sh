#!/bin/sh
set -eu
export TMPDIR="$PWD/tmp"
export CLANG_MODULE_CACHE_PATH="$PWD/tmp/clangcache"
mkdir -p tmp
clang++ -std=c++17 -O3 -ffp-contract=fast -fPIC -shared atelier/ink.cpp -o tmp/ink.dylib

#!/bin/sh
set -eu
export TMPDIR="$PWD/temp"
mkdir -p temp proof
clang++ -std=c++20 -O3 -ffast-math -Wall -Wno-c++11-narrowing -Wno-unused-variable -Wno-unused-function -fmodules-cache-path="$PWD/temp" src/main.cpp $(pkg-config --cflags --libs cairo) -o render

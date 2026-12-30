# GPT-Astra 6.3 (Persistent Mode) — Pure-Code Recreation

Custom zero-dependency **C++17 native cel rasterizer** (`atelier/ink.cpp` compiled to a shared library `tmp/ink.dylib` with Z-buffer, surface stencil masking, tapered `nib` strokes, wet-paint surface-tension `relax` filter, and `3×` supersampling) orchestrated by **Python + NumPy + OpenCV** (`atelier/ink.py` + `308` shot/pose modules) plus procedural 48 kHz stereo foley audio (`foley.py`).

Zero downloaded 3D models, zero external textures, zero reference video frames or audio — 100% plain-text source code.

## Prerequisites

- **C++17 compiler** (`clang++`)
- **Python 3** with `numpy` and `opencv-python`
- **FFmpeg** + `ffprobe` with `libx264` and `aac` encoders

## Quick Smoke Test (3 Frames + Foley)

```sh
./build.sh
python3 -B film.py 0:3 -w 1080 -s 3 --png -o tmp/smoke
python3 -B foley.py tmp/foley.wav
```

Outputs `tmp/smoke/000.png`–`002.png` (`1080×1920`) and `tmp/foley.wav` (`48 kHz` 24-bit stereo procedural foley, `994,000` samples/channel).

## Full 497-Frame Rebuild & Verify

```sh
JOBS=4 ./render.sh
python3 -B verify.py rebuild.mp4 tmp/rebuilt
```

Compiles `atelier/ink.cpp`, renders all `497` frames at `1080×1920` (`3×` SSAA), encodes H.264 `yuv420p` BT.709 video, synthesizes stereo procedural foley (`foley.py`), muxes into `rebuild.mp4` (`24 fps`, `20.708 s`), and validates frame timestamps and per-shot audio energy via `verify.py`. Adjust `JOBS` to match your CPU core count.

Single-shot render example (end frame is exclusive):

```sh
./build.sh
python3 -B film.py 113:149 -w 1080 -s 3 -j 4 --png -o tmp/shot4
```

## Architecture Highlights

- `atelier/ink.cpp` — Self-contained C++17 orthographic cel rasterizer (winding fill, clip stack, Z-buffer, `surfaceStencil`, tapered `nib` strokes, surface-tension `relax` filter, height-derivative cel/wet specular shading).
- `atelier/ink.py` — Python `ctypes` wrapper with splines/Bézier curves, keyframe interpolation (`keys`), `blendcurve`, 2s exposure stepping (`tick`), elliptical defocus, and directional `feather` blending.
- `atelier/paint.py` & `atelier/*.py` — Wet-paint buildup primitives, droplets, spirals, and shot-specific choreography across all 13 shots (`309` Python modules).
- `film.py`, `foley.py`, `build.sh`, `render.sh`, `encode.sh`, `mux.sh`, `verify.py` — End-to-end build, parallel render, procedural stereo audio synthesis, lossless audio muxing, and independent delivery verification.

# GPT-Astra 6.3 — Pure-Code Recreation

Pure C++20 + Cairo CPU 2.5D rasterizer with procedural Python foley audio, autonomously authored in a single 41-minute run.

Outputs `output.mp4` (`1080×1920`, constant `24 fps`, `497 frames`, `20.708 s`, H.264 `yuv420p` BT.709 + AAC stereo `44.1 kHz`) and `verification.json` (both generated locally at runtime).

## Prerequisites

- **C++20 compiler** (`clang++`)
- **Cairo** development headers + `pkg-config`
- **Python 3** with `numpy` and `opencv-python`
- **FFmpeg** + `ffprobe` with `libx264` and `aac` encoders

## Rebuild & Verify

Run from this directory:

```sh
./run.sh
```

`run.sh` compiles `src/main.cpp` into `./render` (via `build.sh`), synthesizes procedural foley audio (`foley.py`), renders all 497 frames at `2160×3840` and downsamples them with procedural paper grain into `output.mp4` (`film.py`), and validates stream specs and frame timestamps (`verify.py` → `verification.json`). Temporary build artifacts are written to `temp/`.

Individual steps:

```sh
# Compile the C++20 renderer only
sh build.sh

# Re-verify an existing output.mp4
python3 -B verify.py
```

## Architecture Highlights

- `src/main.cpp` — Shot timetable and frame scheduling across all 13 shots (24 fps base with held poses and shot-specific pacing).
- `src/ink.h` — 3D projection, elliptical cross-section lofting, tangent silhouettes, curve sweeps, cel shading, ink strokes, gradients, and procedural noise backgrounds rasterized on CPU with Cairo.
- `src/paint.h`, `src/boots.h`, `src/growth.h`, `src/tailor.h` — Paint buildup wet edges, spirals, boots, shorts, cloak, belt accessories, and sword.
- `src/blouse.h`, `src/silk.h`, `src/hands.h` — Ruffles, sleeves, 3D pleated cuffs, and hand poses.
- `src/upper.h`, `src/sculpt.h`, `src/face.h`, `src/spray.h`, `src/hair.h` — Head/neck structure, facial reveal, blink, and hair strands.
- `src/figure.h`, `src/quarterturn.h` — Full-body poses, camera motion, profile views, cloth motion, and landing.
- `film.py` — Downsamples `2160×3840` frames to `1080×1920`, adds procedural paper grain, and pipes into FFmpeg.
- `foley.py` — Synthesizes droplet, cloth, metallic, and landing sound effects from oscillators, envelopes, and filtered noise (no reference audio used).

## Technical Scope

This is a shot-oriented 2.5D implementation: some volumes and cuffs use 3D geometry, while silhouettes, hair strands, shading, and occlusion rely heavily on view-specific Bézier curves rather than a general-purpose full-3D character rig.

# Claude Opus 5.6 — Pure-Code Recreation

Custom GLSL deferred cel-shading renderer running on Blender's headless `gpu` module (`G-buffer -> 3072×3072 shadow map -> ink edge detection with dynamic silhouette pen pressure -> toon composite -> 2× SSAA downsample` from `2160×3840` to `1080×1920`, `24 fps`, `497 frames`).

Zero downloaded 3D models, zero textures, zero reference video frames — 100% Python + GLSL source code (`138` files, completed final autonomous run).

## Prerequisites

- **Blender** with GPU support (macOS default `/Applications/Blender.app/Contents/MacOS/Blender` or `blender` on `PATH`; override with `BLENDER_BIN=/path/to/blender`)
- **FFmpeg** (`ffmpeg` + `ffprobe`) for encoding `output.mp4`

## Quick Smoke Test (3 Frames)

```bash
mkdir -p out
./run.sh src/render.py 0,240,480
```

Outputs `out/r_0000.png`, `out/r_0240.png`, and `out/r_0480.png` (`1080×1920`).

## Full 497-Frame Rebuild

```bash
./render_all.sh 4
./encode.sh
```

Produces `output.mp4` (`1080×1920`, `24 fps`, `497 frames`, `20.708 s`, silent video). Adjust the parallel worker count passed to `./render_all.sh` to match your machine.

## Architecture Highlights

- `src/rend.py` — Custom GLSL shaders & deferred cel-shading pipeline (no EEVEE/Cycles scene graph needed)
- `src/geo.py`, `src/mats.py`, `src/haze.py` — Procedural mesh/stroke primitives, palette definitions, and atmospheric haze
- `src/timing.py`, `src/shots_*.py`, `src/s*.py`, `src/fig*.py`, `src/turn*.py`, `src/touch*.py`, `src/press_tab.py` — Autonomous shot choreography, procedural geometry, and paint-buildup refinement across all 13 shots

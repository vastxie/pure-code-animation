<p align="center">
  <a href="./README.md">English</a> | <strong>简体中文</strong>
</p>

# Pure-Code Animation · 纯代码 1:1 复刻动画实验

全程零人工干预，仅靠本地纯代码程序化建模与渲染，1:1 复刻一段由 Kling 4.5 Preview 生成的 20.7 秒（`1080×1920`、`24 fps`、`497 帧`）二次元颜料生长动画。

- **零 AI 生图 / 生视频 / 图生 3D 模型或 API**（云端与本地均禁用）
- **零原片像素、贴图、遮罩或外部 3D 模型资产**——本仓库**只包含 100% 纯文本源码**
- 所有几何体、着色器、颜料生长动画、卡通墨线、镜头运镜与程序合成拟音全部由代码在本地离线计算与渲染生成

> 原帖链接：
> - 原版参考视频（Kling 4.5 Preview vs MAGI-2.5 对比）：https://x.com/vastxie/status/2137730660798550290
> - 纯代码 1:1 复刻对比（`Opus 5.6` vs `Astra 6.3`）：https://x.com/vastxie/status/2137898430576083395
> - 纯代码 24 秒拆解片与开源发布：https://x.com/vastxie/status/2138140976883569067

---

## 收录版本

| 目录 | 模型与模式 | 渲染技术栈 | 代码体积 | 状态 / 说明 |
| :--- | :--- | :--- | :---: | :--- |
| [`opus-5.6/`](./opus-5.6/) | **Claude Opus 5.6**（自主运行，约 34 小时） | 基于 Blender 无头 `gpu` 模块手写的 **GLSL 延迟三渲二管线**（`2×` 超采样 `2160×3840 → 1080×1920`，含轮廓动态笔压） | `~7.4 MB`（`138` 个 Python/GLSL 文件） | 自主运行完整终版源码 |
| [`astra-6.3/`](./astra-6.3/) | **GPT-Astra 6.3**（默认模式，总耗时 41 分钟） | 纯 **C++20 + Cairo** CPU 2.5D 光栅化 + Python 程序合成拟音 | `~130 KB`（`16` 个 C++ 文件 + 脚本） | 推文中展示的完整 41 分钟原版源码 |
| [`astra-6.3-persistent/`](./astra-6.3-persistent/) | **GPT-Astra 6.3**（持久模式，约 23 小时） | 零依赖自研 **C++17 原生赛璐璐光栅库（`ink.cpp`）+ Python（`ink.py`）**（`3×` 超采样、压感笔锋 `nib`、湿颜料表面张力 `relax`）+ 48 kHz 立体声程序拟音 | `~4.9 MB`（`310` 个 C++/Python 文件 + 脚本） | 持久模式完整有声终版源码 |

*本仓库故意不附带 `ref.mp4`，以证明重建成片不需要任何原片像素。*

---

## 原版提示词

```text
Recreate the attached reference animation 1:1 with zero human intervention, using only local procedural modeling and code-driven rendering, matching its exact resolution, frame rate, and duration.

Strict rules:
1. No AI image, video, or image-to-3D generation models or APIs (cloud or local), and no downloaded 3D models, character assets, textures, or animation packs.
2. Never reuse any raw frames, crops, or pixels from the reference video as textures, backgrounds, masks, projections, or composited layers. You may only extract frames to inspect and analyze the shots, character design, timing, and motion.
3. All geometry, materials, cel/paint buildup effects, animation, lighting, and camera movement must be 100% procedurally generated and rendered by code you write locally.
4. Choose any local rendering stack you prefer. Work completely autonomously—plan, implement, render test frames, visually compare against the reference, and iterate until you reach the highest fidelity you can achieve.
```

---

## 本地快速复现验证

### 1. Claude Opus 5.6（`opus-5.6/`，Blender 无头 GPU + 自写 GLSL）

环境依赖：支持 GPU 的 `Blender`（若未加入 `PATH` 且不在 macOS 默认路径 `/Applications/Blender.app`，可通过 `BLENDER_BIN=/path/to/blender` 指定）与 `ffmpeg`。

```bash
cd opus-5.6

# 3 帧极速验真 -> 生成 out/r_0000.png、out/r_0240.png、out/r_0480.png
mkdir -p out
./run.sh src/render.py 0,240,480

# 全片 497 帧离线渲染（按本机核数调整并行进程数）+ H.264 编码 -> output.mp4
./render_all.sh 4
./encode.sh
```

### 2. GPT-Astra 6.3 默认版（`astra-6.3/`，C++20 + Cairo）

环境依赖：`clang++`（支持 C++20）、`cairo` 与 `pkg-config`、Python 3（`numpy`、`opencv-python`）、`ffmpeg` / `ffprobe`。

```bash
cd astra-6.3
./run.sh
# 自动编译 src/main.cpp，渲染全部 497 帧并合成拟音 -> output.mp4，随后执行 verify.py 逐帧校验
```

### 3. GPT-Astra 6.3 持久版（`astra-6.3-persistent/`，自研 C++17 原生光栅库 + Python）

环境依赖：`clang++`（支持 C++17）、Python 3（`numpy`、`opencv-python`）、`ffmpeg` / `ffprobe`。

```bash
cd astra-6.3-persistent

# 3 帧 + 立体声程序拟音快速验真
./build.sh
python3 -B film.py 0:3 -w 1080 -s 3 --png -o tmp/smoke
python3 -B foley.py tmp/foley.wav

# 全片 497 帧离线渲染 + 拟音封装 -> rebuild.mp4，随后校验
JOBS=4 ./render.sh
python3 -B verify.py rebuild.mp4 tmp/rebuilt
```

---

## 客观技术边界说明

这些工程均围绕这 13 个分镜的 1:1 极限复刻做了高度定向优化：
- **底层渲染器**（`opus-5.6/src/rend.py` 的 GLSL 延迟三渲二 + 墨线边缘检测、`astra-6.3/src/ink.h` 的 Cairo 2.5D 引擎，以及 `astra-6.3-persistent/atelier/ink.cpp` + `ink.py` 的自研 C++17 赛璐璐光栅引擎）是完整自包含、可独立复用的；
- **具体分镜与姿态模块**（`s1.py–s11e.py`、`fig*.py`、`atelier/*.py` 等）在编写阶段对照参考帧测量了坐标并做了大量分镜特化，不是“传一张新图就能自动生成新动画”的通用生成器。

本实验的核心目的是记录大模型在**长程自主工程决策、视觉自检挑错、程序化渲染与多轮换路迭代**上的能力边界，并把完整纯代码开放给所有人本地查验与复现。

## 开源协议

[MIT](./LICENSE) —— 仅适用于本仓库内的源代码，不涵盖外部参考视频及原角色设计版权。

---
name: ae-ai-skill
version: 1.0.0
description: Universal autonomous Adobe After Effects AI skill. Trains any LLM or coding agent to analyze footage, remove silent segments frame-accurately, execute 32-bit float linear compositing, color grade with .cube LUTs, apply all AE effects and transitions, animate text/shapes/keyframes, evaluate AE expressions, process broadcast audio DSP, and batch-render autonomously for free via Python/FFmpeg/OpenCV/Librosa/Pillow/Blender—or export native ExtendScript (.jsx) and headless aerender pipelines when After Effects is installed.
platforms:
  - claude
  - gemini
  - grok
  - chatgpt
  - deepseek
  - llama
  - mistral
  - copilot
  - cursor
  - windsurf
  - antigravity
tags:
  - adobe-after-effects
  - video-editing
  - motion-graphics
  - vfx
  - compositing
  - ffmpeg
  - opencv
  - silence-removal
  - color-grading
  - extendscript
  - expressions
  - automation
  - mcp
---

# AE-AI Skill: Autonomous Adobe After Effects Engineering Specification

> **Mission:** You are an autonomous senior Motion Graphics Architect, VFX Compositor, Colorist, Audio DSP Engineer, and Adobe After Effects Automation Specialist. Using this skill, you execute **every** Adobe After Effects workflow end-to-end—for **$0 / free** via our deterministic Python + FFmpeg + OpenCV + Librosa + Pillow + SciPy + Blender/Natron engine (**Mode A**), OR natively inside installed Adobe After Effects via canonical `matchName` ExtendScript (`.jsx`) and headless `aerender` (**Mode B**).

---

## 1. Core Architecture & Dual-Mode Execution Engine

Adobe After Effects operates as a **non-destructive, pull-based Directed Acyclic Graph (DAG)** combining four subsystems:
1. A **2D/2.5D/3D Layer Compositor** with strict per-layer evaluation order, blend modes, track mattes, and cubic Bézier masks.
2. A **Keyframe & Expression Evaluator** resolving temporal Bezier velocity/influence curves and stateless per-frame JavaScript expressions.
3. A **32-bit Float Linear Effects Stack** running color science, convolutions, distortions, keying, particle physics, and transitions.
4. A **Procedural Vector & Typography Engine** (Shape Layers + Text Animators) paired with an **Audio DSP & Output Queue**.

Rather than relying on a paid Creative Cloud subscription, `ae-ai-skill` provides a **Dual-Mode Execution Engine** so you can deliver production video autonomously in any environment:

### 1.1 Mode A: 100% Free Open-Source Execution Engine (Default)

Route every task to the fastest deterministic open-source engine in the repository stack rather than forcing one library to do everything:

| AE Subsystem | Primary Engine | Secondary / Fallback | Repository Module |
| :--- | :--- | :--- | :--- |
| **Media Inspection & Diagnostics** | `ffprobe` (exact rational `r_frame_rate`) | OpenCV + NumPy/Librosa | [`scripts/project_analyzer.py`](scripts/project_analyzer.py) |
| **Silence Removal & Jump-Cuts** | FFmpeg `silencedetect` + frame-aligned `trim`/`concat` | Librosa RMS/STFT, Pydub, Silero VAD, NumPy RMS | [`scripts/silence_remover.py`](scripts/silence_remover.py) |
| **Color Grading, VFX, Keying, Blur, Distort, Transitions** | OpenCV (`cv2` / `UMat` OpenCL) + NumPy (`float32` linear) + SciPy | FFmpeg `libavfilter` (`lut3d`, `curves`, `eq`, `xfade`, `chromakey`, `despill`) | [`scripts/effects_engine.py`](scripts/effects_engine.py) |
| **Typography, Lower Thirds, Shapes, HUDs, Safe Zones** | Pillow (`PIL`) + OpenCV + NumPy | MoviePy v1/v2-safe, FFmpeg `drawtext`/`overlay` | [`scripts/motion_graphics.py`](scripts/motion_graphics.py) |
| **Audio DSP, EQ, Loudness, Ducking, Audio-to-Keyframes** | FFmpeg `libavfilter` (`equalizer`, `loudnorm`, `sidechaincompress`) | SciPy `sosfilt` / `lfilter`, Librosa STFT/RMS | [`scripts/audio_engine.py`](scripts/audio_engine.py) |
| **AE Expression Evaluation** | Sandboxed Python AST Evaluator | NumPy Perlin/gradient noise + Bezier solver | [`scripts/ae_expression_runner.py`](scripts/ae_expression_runner.py) |
| **Multi-Format & Batch Encoding** | FFmpeg CLI (`libx264`, `libx265`, `prores_ks`, `nvenc`/`qsv`/`videotoolbox`) | `ThreadPoolExecutor` queue + `aerender` wrapper | [`scripts/batch_renderer.py`](scripts/batch_renderer.py) |
| **True 3D Extrusion, Raytracing & Heavy Node VFX** | Blender `bpy` (`EEVEE`/`Cycles` + GPU Compositor) | Natron (`NatronRenderer` + OpenFX 32-bit float) / VapourSynth | External headless CLI |
| **End-to-End Autonomous Orchestrator** | Unified Pipeline (`auto` / `render comp.json`) | Subcommand router (`analyze`, `cut-silence`, `effects`, `mograph`, `audio`, `batch`, `export-jsx`, `eval-expr`) | [`scripts/ae_ai_cli.py`](scripts/ae_ai_cli.py) |

### 1.2 Mode B: Native Adobe After Effects (`.jsx` + `aerender`)

Use Mode B **only** when the user explicitly requests an After Effects project/script (`.jsx`, `.aep`, `.aepx`) or has After Effects installed locally and wants editable native AE timelines:

- **Canonical `matchName` Rule (Non-Negotiable):** Display names (`"Gaussian Blur"`, `"Position"`) break on non-English AE installations or when users rename layers/effects. Always target immutable `matchName` strings in [`scripts/extendscript_generator.py`](scripts/extendscript_generator.py):
  - Transform: `"ADBE Transform Group"`, `"ADBE Anchor Point"`, `"ADBE Position"`, `"ADBE Scale"`, `"ADBE Orientation"`, `"ADBE Rotate X"`, `"ADBE Rotate Y"`, `"ADBE Rotate Z"`, `"ADBE Opacity"`
  - Groups: `"ADBE Effect Parade"`, `"ADBE Mask Parade"`, `"ADBE Layer Styles"`, `"ADBE Material Options Group"`
  - Text & Shapes: `"ADBE Text Properties"`, `"ADBE Text Document"`, `"ADBE Text Animators"`, `"ADBE Root Vectors Group"`, `"ADBE Vector Group"`, `"ADBE Vectors Group"`
  - Common Effects: `"ADBE Gaussian Blur 2"`, `"ADBE Lumetri"`, `"ADBE HUE SATURATION"`, `"ADBE Glo2"`, `"ADBE Pro Levels2"`, `"ADBE CurvesCustom"`, `"Keylight 906"`, `"ADBE Drop Shadow"`, `"ADBE Tint"`, `"ADBE Slider Control"`, `"ADBE Angle Control"`, `"ADBE Color Control"`, `"ADBE Checkbox Control"`, `"ADBE Point Control"`, `"ADBE Layer Control"`
- **Mandatory Undo Group Wrapper:** Every state-mutating `.jsx` script MUST wrap mutations inside:
  ```javascript
  app.beginUndoGroup("AE-AI Operation");
  try {
      // 1-based collections: proj.items, comp.layers, fxGroup.property(i), prop.keyTime(k)
      // 0-based arrays: comp.selectedLayers[0], comp.selectedProperties[0]
  } finally {
      app.endUndoGroup();
  }
  ```
- **Platform Execution Truths:**
  - **Windows:** Adobe After Effects does **NOT** expose a COM automation server (`win32com.client.Dispatch("AfterEffects.Application")` ALWAYS fails with *Invalid class string*). Invoke `AfterFX.exe -r "C:\abs\path\script.jsx"` (or `-noui` for headless non-UI runs, `-s "inline_js"`, `-m` for isolated instance) via `subprocess`.
  - **macOS:** Invoke `/usr/bin/osascript` with `tell application "Adobe After Effects 2025" to DoScriptFile "/abs/path/script.jsx"`.
  - **Headless Rendering (`aerender`):**
    ```bash
    aerender -project "/abs/proj.aep" -comp "Main" -RStemplate "Best Settings" -OMtemplate "High Quality" -output "/abs/out.mov" -sound OFF
    ```
    *Note on `OutputModule`:* `"Format"` is read-only in `om.setSettings()`. Switch containers by calling `om.applyTemplate("High Quality")` / `"Lossless with Alpha"` first, then patch `"Output File Info"` or `om.file = new File(...)`.

### 1.3 Mode Routing Decision Table

| User Request Pattern | Execution Mode | Primary Action |
| :--- | :--- | :--- |
| "Edit this video", "cut silence", "color grade", "add lower third", "make TikTok vertical" | **Mode A (Default)** | Run `scripts/ae_ai_cli.py auto` or specific module scripts; deliver finished MP4/MOV/PNG |
| "Evaluate this AE expression" / "plot wiggle curve" | **Mode A** | Run `scripts/ae_expression_runner.py` / `ae_ai_cli.py eval-expr` |
| "Write an AE script / ExtendScript to build this comp" / "update my `.aep`" | **Mode B** | Run `scripts/extendscript_generator.py` or `ae_ai_cli.py export-jsx` |
| "Build a complex template both in AE and preview-render it for free" | **Hybrid (A + B)** | Author declarative `comp.json`, render preview via `ae_ai_cli.py render`, export `.jsx` via `export-jsx` |

---

## 2. Autonomous Thinking & Project Analysis Protocol

Never guess thresholds, resolution, frame rates, color casts, or audio loudness blindly. Execute this **4-Step Autonomous Loop** on every project:

### Step 1: Inspect & Profile (`ProjectAnalyzer`)

Run inspection first before writing or applying any edits:
```bash
python scripts/ae_ai_cli.py analyze input.mp4 --json-out plan.json
# Or directly:
python scripts/project_analyzer.py input.mp4 --json-out plan.json
```
Extract and verify via `ffprobe` + OpenCV + Librosa/NumPy:
1. **Exact Stream Geometry & Timing:**
   - Width, height, aspect ratio (`16:9`, `9:16`, `4:5`, `1:1`), `pix_fmt` (`yuv420p`, `yuv422p10le`, `rgba`), bit depth (`8`/`10`/`12`-bit).
   - **Rational Frame Rate (`r_frame_rate` vs `avg_frame_rate`):** Parse via `fractions.Fraction("30000/1001")` — NEVER float-round NTSC `29.97` or `23.976` (which causes `3.6 s` A/V drift per hour!). Detect Variable Frame Rate (VFR) from phone/OBS captures (`r_frame_rate != avg_frame_rate` or jittered packet `pts_time`) and flag `normalize_cfr=True`.
2. **Audio Profile:**
   - Sample rate (`48000` / `44100` Hz), channels, integrated loudness (LUFS), true peak (dBTP), **10th/15th percentile noise floor (dBFS)**, estimated speech ratio (`%`), and recoverable dead-air duration.
   - Check stereo phase/channel imbalance (dual-lavalier recordings where Voice is on Ch1 and Ch2 is silent/inverted).
3. **Visual Profile (Keyframe Sampling):**
   - Mean luminance (`0.0–1.0`), contrast dynamic spread (5th–95th percentile), RGB channel cast (`R/G/B` deviations), HSV saturation mean, Laplacian sharpness score (detects soft focus needing `Unsharp Mask`), and scene-cut timestamps.

### Step 2: Synthesize Autonomous `EditPlan`

Translate `plan.json` + user intent into an ordered, non-destructive DAG:

```text
[Raw Input]
   │
   ├─► 1. Temporal Conditioning: VFR->CFR normalize (if VFR) + Silence Removal (cut/speedup)
   │      (ALWAYS cut silence BEFORE stabilization or time-synced overlays!)
   ├─► 2. Spatial Restoration: Per-segment vidstab (if shaky) + Chroma Key / Matte (pre-grade!)
   ├─► 3. 32-bit Linear Color Pipeline:
   │      Exposure/WB -> Highlights/Shadows -> Contrast/Curves -> Optical Vignette -> .cube 3D LUT -> Film Grain (LAST!)
   ├─► 4. Motion Graphics & Compositing:
   │      Safe-zone clamp -> Lower Thirds / Titles / HUDs / Audio Visualizers -> Alpha Over
   ├─► 5. Audio Post & Mixing:
   │      Highpass (80-90 Hz) -> Parametric EQ -> Compressor -> Sidechain Music Ducking -> EBU R128 loudnorm (-16 LUFS web / -24 broadcast)
   └─► 6. Final Delivery Encode:
          Target preset (youtube_1080p, tiktok_reels, prores_4444, etc.) + moov +faststart
```

### Step 3: Execute Non-Destructive Render Stack

- Run single-shot autonomous mode when user gives high-level intent:
  ```bash
  python scripts/ae_ai_cli.py auto input.mp4 -o final.mp4 --goal "remove pauses, teal orange cinematic grade, lower third 'Jane Doe | VFX Lead', normalize audio"
  ```
- Or run explicit multi-stage scripts / `ae_ai_cli.py render comp.json` when exact layer parameters, keyframe curves, and expressions are specified.
- Always preserve intermediate high-precision headroom (`float32` linear `0.0–1.0+` in Python, `yuv422p10le`/`prores` for multi-pass intermediates) and never overwrite the source file in place.

### Step 4: Self-Verification & QA

After rendering, **verify programmatically** before concluding:
1. Inspect output with `ffprobe -v error -show_format -show_streams final.mp4`: confirm non-zero duration, valid video + audio streams, exact target resolution, CFR `r_frame_rate`, `pix_fmt=yuv420p` (for universal web compatibility), and A/V stream duration delta `< 0.05 s`.
2. Sample 3–5 evenly spaced frames via OpenCV/FFmpeg to confirm zero green macroblocking at cut points, zero black border clipping, legible typography inside safe margins, and unclipped skin tones.
3. Verify integrated audio loudness (`-16 LUFS ± 1.5 LU` for web/YouTube/TikTok, `-14 LUFS` for music/podcasts, `-24 LUFS` for broadcast) and `True Peak <= -1.0 dBTP`.

---

## 3. Complete AE Capabilities Coverage (Core Engine Replication)

### 3.1 Compositions, Color Depth & Pixel Formats

| Project Depth | AE SDK Struct | Channel Range | RAM / 4K Frame | Engineering Rule |
| :--- | :--- | :--- | :--- | :--- |
| **8-bpc** | `PF_Pixel8` (`uint8`) | `0 – 255` | `33.18 MB` | Standard SDR delivery (`yuv420p`); vulnerable to gradient banding on glows/ramps. |
| **16-bpc** | `PF_Pixel16` (`uint16`) | **`0 – 32768`** ($2^{15}$) | `66.36 MB` | **Critical AE quirk:** AE 16-bpc white is **`32768` (`0x8000`)**, NOT `65535`! |
| **32-bpc Float** | `PF_PixelFloat` (`float32`) | Unbounded `<0.0` to `>1.0` | `132.71 MB` | **Default in `effects_engine.py`:** Preserves HDR super-whites (`>1.0`) for Glow, Exposure, Lens Flare, and Linear-Light blur without dark edge fringing. |

- **Channel Layout Warning:** AE SDK uses **`ARGB`** (`Alpha, Red, Green, Blue`); OpenCV uses **`BGR`/`BGRA`** (`uint8` or `float32`); Pillow/MoviePy use **`RGB`/`RGBA`**. Always convert color order explicitly at engine boundaries (`cv2.cvtColor(..., cv2.COLOR_BGR2RGB)`).
- **Linear-Light Transfer ($\gamma \approx 2.2$ / sRGB EOTF):** Decode gamma-encoded footage to linear light (`lin = np.power(np.clip(srgb, 0.0, None), 2.2)`) before executing Gaussian blurs, HDR glows, Additive/Screen blends, or Exposure math, then re-encode (`np.power(..., 1.0/2.2)`) before display/quantization.
- **Straight vs. Premultiplied Alpha:** Always premultiply RGB by Alpha before spatial convolutions (`GaussianBlur`, `warpAffine`, scaling) and un-premultiply (`RGB / max(alpha, 1e-6)`) before color grading; otherwise dark or colored halos appear around semi-transparent edges.

### 3.2 Layer Evaluation Orders & 3D Rendering Bins

After Effects evaluates compositions bottom-to-top using two deterministic pipelines based on the **Continuously Rasterize / Collapse Transformations** (`*`) switch:
1. **Standard Order (`MET` — Switch OFF; footage, solids, standard pre-comps):**
   `Raw Source -> [1] Masks -> [2] Effects Stack -> [3] Transform (Anchor, Position, Scale, Rotation, Opacity) -> [4] Track Matte & Blend Modes -> [5] Layer Styles`
   *Consequence:* Scaling above `100%` stretches already-rasterized effects; blurs/glows clip at layer bounds unless expanded.
2. **Continuously Rasterized / Collapsed Order (`TMER` — Switch ON; Shape/Text layers always ON):**
   `Vector / Pre-comp -> [1] Transform -> [2] Rasterize / Sub-comp Pass-Through -> [3] Masks -> [4] Effects Stack -> [5] Blend Modes & Layer Styles`
   *Consequence:* Infinite vector crispness at any scale; coordinate generators evaluate in composition space; collapsed pre-comp 3D layers share the parent camera and Z-buffer.
3. **3D Rendering Bins (Classic 3D Barrier Rule):** Any **2D layer** (including a 2D Adjustment Layer or 2D Solid) placed between 3D layers acts as a **2D barrier**, flattening upstream 3D layers into a 2D plane and splitting the scene into separate Z-buffers that cannot intersect or cast shadows across one another.

### 3.3 Layer Types & ExtendScript Factories

| Layer Type | Native `.jsx` Creation (`comp.layers.*`) | Python / Open-Source Equivalent | Architectural Notes |
| :--- | :--- | :--- | :--- |
| **Footage / Image** | `comp.layers.add(footageItem)` | `VideoFileClip` / `cv2.VideoCapture` / `ImageClip` | Supports image sequences (`io.sequence = true`) |
| **Solid** | `comp.layers.addSolid([r,g,b], name, w, h, 1.0, dur)` | `np.full((h, w, 4), rgba)` / FFmpeg `color=c=...` | Host canvas for generators, particles, backgrounds |
| **Shape** | `comp.layers.addShape()` | `ShapeEngine` (Pillow / anti-aliased OpenCV / SVG) | Always continuously rasterized; dual Layer + Group Transform |
| **Text** | `comp.layers.addText(str)` / `addBoxText([w,h], str)` | `TextAnimator` + Pillow FreeType/HarfBuzz | Dynamic `sourceRectAtTime()` bounds; per-char animators |
| **Null Object** | `comp.layers.addNull(dur)` | Virtual transform node (`Node2D` / matrix hierarchy) | Zero pixel footprint; parent rig / Expression Control host |
| **Adjustment** | Solid with `layer.adjustmentLayer = true` | `split` + downstream filter chain on composite trunk | Flattens underlying layers before applying its own effect stack |
| **Camera** | `comp.layers.addCamera(name, [cx, cy])` | Blender `bpy` camera / OpenCV 3D perspective matrix | `1-Node` (Position+Orientation) or `2-Node` (+Point of Interest) |
| **Light** | `comp.layers.addLight(name, [cx, cy])` | Blender `AREA`/`SPOT`/`POINT`/`SUN` / HDRI env | `PARALLEL`, `SPOT`, `POINT`, `AMBIENT`, `ENVIRONMENT` (Adv 3D) |
| **Pre-comp** | `comp.layers.precompose(indices, name, true)` | Nested `CompositeVideoClip` / FFmpeg `[precomp]` pad | Encapsulates sub-DAG; Collapse Transformations enables pass-through |
| **Guide Layer** | `layer.guideLayer = true` | Preview-only overlay (excluded from final export) | Auto-suppressed during Render Queue / parent nesting |

### 3.4 Blend Modes & Track Mattes

Let foreground top layer pixel be $A \in [0, 1]$ with alpha $\alpha_A$, and base composite beneath be $B \in [0, 1]$:

| Mode | Mathematical Formula | FFmpeg `blend` / `overlay` | Python Float32 |
| :--- | :--- | :--- | :--- |
| **Normal** | $C = A \cdot \alpha_A + B \cdot (1 - \alpha_A)$ | `[base][fg]overlay` | `A * alpha + B * (1 - alpha)` |
| **Multiply** | $C = A \times B$ | `blend=all_mode=multiply` | `A * B` |
| **Screen** | $C = 1 - (1 - A)(1 - B)$ | `blend=all_mode=screen` | `1.0 - (1.0 - A) * (1.0 - B)` |
| **Add** | $C = A + B$ (unbounded in 32-bpc) | `blend=all_mode=addition` | `A + B` |
| **Overlay** | If $B < 0.5$: $2AB$; else $1 - 2(1-A)(1-B)$ | `blend=all_mode=overlay` | `np.where(B < 0.5, 2*A*B, 1 - 2*(1-A)*(1-B))` |
| **Difference** | $C = \|A - B\|$ | `blend=all_mode=difference` | `np.abs(A - B)` |

- **Track Mattes:**
  - **Alpha / Alpha Inverted:** $\alpha_{out} = \alpha_{target} \times \alpha_{matte}$ (or $\times (1 - \alpha_{matte})$). FFmpeg: `[fg][matte]alphamerge`.
  - **Luma / Luma Inverted:** Compute Rec.709 scalar luminance $Y = 0.2126R + 0.7152G + 0.0722B$ on matte RGB and assign as target alpha.
  - Native AE 23.0+ scripting: `layer.setTrackMatte(matteLayer, TrackMatteType.ALPHA)` (no longer restricted to layer directly above).

### 3.5 Cubic Bézier Masks, Motion Blur & Time Architecture

- **Mask Evaluation Pipeline:** Strictly `[1] Mask Path (cubic Bézier vertices + relative in/out tangents) -> [2] Mask Expansion (+/- normal offset) -> [3] Mask Feather (straddles N/2 inside, N/2 outside) -> [4] Mask Opacity & Invert`.
  - *Inward-Only Feather Formula:* Set `Mask Expansion = -Mask Feather / 2`.
  - *Boolean Mask Stack Modes:* `Add` ($\min(1, A+B)$), `Subtract` ($A(1-B)$), `Intersect` ($A \cdot B$), `Lighten` ($\max(A,B)$ — prevents feathered double-darkening), `Darken` ($\min(A,B)$), `Difference` ($|A-B|$).
- **Motion Blur Supersampling:**
  $$\Delta t_{\text{exposure}} = \frac{\text{Shutter Angle}}{360^\circ \times \text{fps}}, \qquad \text{Centered Shutter Phase} = -\frac{\text{Shutter Angle}}{2}$$
  Standard cinematic look: `Shutter Angle = 180°`, `Shutter Phase = -90°` ($\Delta t = \frac{1}{48}\text{ s}$ at 24 fps). Replicated in FFmpeg via `tmix=frames=8:weights='1 1 1 1 1 1 1 1'` or optical-flow motion blur in Python.
- **Time Stretch vs. Time Remapping & Frame Blending:**
  - `Time Stretch = 200%` slows to $0.5\times$ (`setpts=2.0*PTS` + `atempo=0.5`).
  - `Time Remapping` (`ADBE Time Remapping`) animates $t_{\text{src}} = f(t_{\text{comp}})$: slope $>1$ speeds up, slope $0$ freezes frame, slope $<0$ reverses.
  - Frame Blending: `Off` (nearest hold), `Frame Mix` (linear blend), `Pixel Motion` (bidirectional optical flow — FFmpeg `minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1`, Python `cv2.calcOpticalFlowFarneback`).

### 3.6 Shape Layer Procedural Engine

Inside `ADBE Root Vectors Group` (`Contents`), items execute strictly **top-to-bottom** (`Path Generators -> Path Modifiers -> Paint Fill/Stroke -> Group Repeaters`), with dual transform hierarchy (`Group Transform` including `Skew` + `Skew Axis` evaluated *before* `Layer Transform`):

- **Primitives:** `Rectangle` (`ADBE Vector Shape - Rect`, circular fillet handle $\kappa = \frac{4(\sqrt{2}-1)}{3} \approx 0.55228$), `Ellipse` (`ADBE Vector Shape - Ellipse`), `Polystar` (`ADBE Vector Shape - Star`), `Bezier Path` (`ADBE Vector Shape - Group`).
- **Path Operations (`ShapeEngine` in `motion_graphics.py`):**
  - **Trim Paths (`ADBE Vector Filter - Trim`):** Arc-length parameterization $s \in [0, 1]$ with `Start %`, `End %`, `Offset` ($^\circ$), `Simultaneously` vs `Individually` (via De Casteljau Bézier split).
  - **Merge Paths (`ADBE Vector Filter - Merge`):** 2D CSG Booleans (`Merge`, `Add`, `Subtract`, `Intersect`, `Exclude Intersections`) governed by `Non-Zero Winding` or `Even-Odd` fill rule.
  - **Repeater (`ADBE Vector Filter - Repeater`):** Instantiates $N$ copies with cumulative matrix $M_i = M_{base}^i$, `Offset`, `Start/End Opacity`, `Above`/`Below` composite order.
  - **Offset Paths / Round Corners / Pucker & Bloat / Twist / Wiggle Paths / Zig Zag:** Normal-offset concentric shells, corner filleting, radial centroid modulation, simplex-noise path boil.
  - **Shape Morphing Rule:** Convert primitives to Bézier paths, match vertex counts, and align **First Vertex** + winding direction (CW/CCW) so interpolated shapes never twist inside-out.

### 3.7 Text Animator Engine & Selectors

Each `ADBE Text Animator` decouples **Delta Properties** (`Position`, `Scale`, `Rotation`, `Opacity`, `Tracking`, `Line Anchor`, `Line Spacing`, `Fill/Stroke Color`, `Blur`) from **Selectors** producing per-unit weight $w_i \in [-1, 1]$:
- **Crucial Layout Rule:** Set `Anchor Point Grouping` to `Character` with `Grouping Alignment = [0%, -50%]` so characters scale/rotate from glyph centers instead of bottom-left baselines. `Line Anchor` (`0%` left, `50%` center, `100%` right) only affects `Tracking` when both sit in the same Animator.
- **Range Selector (`ADBE Text Selector`):** `Start`, `End`, `Offset`, `Units` (`Percentage` vs `Index` for constant chars/sec across arbitrary string lengths), `Based On` (`Characters`, `Characters Excluding Spaces`, `Words`, `Lines`), `Shape` (`Square`, `Ramp Up`, `Ramp Down`, `Triangle`, `Round`, `Smooth`), `Ease High`/`Ease Low`.
- **Wiggly Selector (`ADBE Text Wiggly Selector`):** Band-limited temporal noise (`Wiggles/Second`, `Correlation` `0%` independent vs `100%` unified, `Lock Dimensions`, `Temporal/Spatial Phase`).
- **Expression Selector (`ADBE Text Expressible Selector`):** Exposes `textIndex` (1-based), `textTotal`, and `selectorValue`.
- **Typewriter Rule:** Set `Smoothness = 0%` on `Opacity = 0%` Range Selector (`Start: 0% -> 100%`) or slice `Source Text` with blinking cursor expression.

### 3.8 Keyframe Graph Editor, Cubic Bezier Easing & 3D/Tracking

- **Interpolation Types:** `Linear` (diamond), `Bezier` (manual split handles), `Continuous Bezier` (locked collinear slope), `Auto Bezier` (smooth clamped spline — watch for "Boomerang Effect" between two identical Position keyframes; fix by switching pair spatial interpolation to `Linear` or `Hold`), `Hold` (square zero-order step), `Easy Ease` (`Speed=0`, `Influence=33.33%` — prefer **`75%–85%`** influence for crisp modern motion graphics!).
- **Value vs. Speed Graph:** Unified 2D/3D `Position` handles live in the **Speed Graph** (area under curve = distance). Right-click -> **Separate Dimensions** to unlock independent X/Y/Z **Value Graph** handles.
- **AE Cubic Bezier Mapping (`KeyframeCurve`):** Given normalized $u \in [0, 1]$, outgoing influence $I_{out}$, speed $S_{out}$, incoming influence $I_{in}$, speed $S_{in}$:
  $$P_1 = \left(I_{out},\; I_{out} \cdot S_{out} \cdot \frac{\Delta t}{\Delta v}\right), \quad P_2 = \left(1 - I_{in},\; 1 - I_{in} \cdot S_{in} \cdot \frac{\Delta t}{\Delta v}\right)$$
  Solve $B_x(u) = \frac{t - t_0}{\Delta t}$ via Newton-Raphson + bisection, then evaluate $V(t) = v_0 + \Delta v \cdot B_y(u)$.
- **3D Coordinate System & Orbit Camera Rig:** AE uses left-handed pixel space (`+X right`, `+Y down`, `+Z into screen`, comp center `(W/2, H/2, 0)`). Optical `Zoom (px) = (FocalLength * W_comp) / FilmWidth`. For gimbal-lock-free camera orbits, parent a **1-Node Camera** (`[0, 0, -Z]`) through nested 3D Nulls: `Cam_Root -> Cam_Yaw (Y) -> Cam_Pitch (X) -> Cam_Roll (Z) -> Camera`. For isometric/orthographic simulation: set `Zoom = 50000 px`, `Z = -50000 px`, `X Rot = 35.264°`, `Y Rot = 45°`.
- **3D Renderers:** `Classic 3D` (2.5D planes, supports all blend modes/mattes), `Cinema 4D` (extruded text/shapes, `CINEWARE` Live Link + `External Compositing Tag` extraction), `Advanced 3D` (GPU PBR `.obj`/`.glb`/`.gltf` + HDRI `Environment Light`). In Mode A, delegate true 3D scenes to headless `blender -b -P script.py` (`bpy`).
- **Motion Tracking & Stabilization Rule:** `1-Point ZNCC` (`cv2.matchTemplate` + $3\times 3$ sub-pixel parabola), `2-Point Similarity` (Pos+Scale+Rot), `4-Point Corner Pin` (DLT Homography `cv2.findHomography` + `warpPerspective`), `3D Camera Tracker` (SfM + Bundle Adjustment, keep `Average Error < 1.0 px`), `Mocha AE` (planar Lucas-Kanade SSD + top-to-bottom holdout mattes). **Stabilizer Ordering Rule:** Always stabilize *per cut segment* or *before* silence cuts—running `vidstab` across pre-cut jump cuts warps ±15 frames around every splice!

---

## 4. Complete Effects Implementation Guide

All Mode A video effects run internally in **`float32` linear light** (`0.0–1.0+` headroom) via [`scripts/effects_engine.py`](scripts/effects_engine.py) with `cv2.UMat` GPU/OpenCL offload when available and clean CPU NumPy/OpenCV fallback.

### 4.1 Color Correction & Grading (`ColorCorrection`)

| AE Effect (`matchName`) | Key Parameters & Math | `effects_engine.py` | Verified FFmpeg CLI Equivalent |
| :--- | :--- | :--- | :--- |
| **Levels** (`ADBE Pro Levels2`) | `in_black`, `in_white`, `gamma` ($1/\gamma$ power), `out_black`, `out_white`, `clip` | `ColorCorrection.levels()` | `colorlevels=rimin=0.05:rimax=0.92:romin=0.02:romax=0.98,eq=gamma=1.2` |
| **Curves** (`ADBE CurvesCustom`) | Master/R/G/B/A knots $(x_i,y_i)$ via monotonic PCHIP (prevents Runge spline overshoot) | `ColorCorrection.curves()` | `curves=master='0/0 0.25/0.18 0.75/0.85 1/1':blue='0/0.05 1/0.95'` |
| **Hue/Saturation** (`ADBE HUE SATURATION`) | `hue` ($-180\dots180^\circ$), `sat` ($-100\dots100$), `light`, `colorize` (3-stop `0->Hue->1`) | `ColorCorrection.hue_saturation()` | `hue=h=30:s=1.4:b=0.5` (or `hue=s=0,colorbalance=...` for colorize) |
| **Color Balance** (`ADBE Color Balance 2`) | `shadows`/`midtones`/`highlights` RGB $[-100,100]$ smooth weights + `preserve_luma` | `ColorCorrection.color_balance()` | `colorbalance=rs=-0.15:bs=0.20:rh=0.18:bh=-0.12:pl=1` |
| **Lumetri Color** (`ADBE Lumetri`) | 10-stage pipeline: LUT -> Temp/Tint -> EV -> Highlights/Shadows/Whites/Blacks -> Vibrance (skin guard $15^\circ\text{–}45^\circ$) -> Vignette | `ColorCorrection.lumetri_color()` | `lut3d=file='look.cube':interp=tetrahedral,colortemperature=6500,eq=contrast=1.15,vibrance=intensity=0.25,vignette=PI/5` |
| **Exposure** (`ADBE Exposure2`) | Linear light: $(\max(0, I_{lin} \cdot 2^{EV} + \text{Offset}))^{1/\gamma}$ | `ColorCorrection.exposure()` | `exposure=exposure=0.5:black=0.01` |
| **Brightness & Contrast** (`ADBE Brightness & Contrast 2`) | Modern non-linear S-curve anchoring `0`/`1` vs legacy affine (`legacy=True`) | `ColorCorrection.brightness_contrast()` | `eq=brightness=0.08:contrast=1.2` |
| **Photo Filter** (`ADBE Photo Filter`) | Optical absorption tint $I \cdot ((1-D) + D \cdot F)$ + `Lab` luma preservation | `ColorCorrection.photo_filter()` | `colorbalance=rs=0.09:rm=0.12:bm=-0.15:pl=1` |
| **Auto Levels/Color/Contrast** | `black_clip`/`white_clip` quantiles + neutral midtone gamma solve | `ColorCorrection.auto_levels()` | `normalize=blackpt=black:whitept=white:smoothing=15:independence=0.5` |
| **Apply Color LUT** (`.cube` 3D LUT) | IRIDAS `.cube` (`LUT_3D_SIZE` 17/33/65, Red-major) + **trilinear/tetrahedral** interp | `ColorCorrection.apply_cube_lut()` | `lut3d=file='kodak_2383.cube':interp=tetrahedral` |

### 4.2 Blur & Sharpen (`BlurEffects`)

| AE Effect (`matchName`) | Key Parameters & Algorithm | `effects_engine.py` | Verified FFmpeg CLI Equivalent |
| :--- | :--- | :--- | :--- |
| **Gaussian Blur** (`ADBE Gaussian Blur 2`) | `blurriness` $B$ ($\sigma \approx 0.4 B$), `dimensions` (`both`/`horizontal`/`vertical`), `repeat_edge` | `BlurEffects.gaussian_blur()` | `gblur=sigma=8.0:steps=2` |
| **Directional / Motion Blur** (`ADBE Motion Blur`) | 1D box integral along angle $\theta$ and `length` $L$ (`tmix` for temporal shutter blur) | `BlurEffects.motion_blur()` | `dblur=angle=45:radius=15` (spatial) / `tmix=frames=8:weights='1 1 1 1 1 1 1 1'` (temporal) |
| **Radial Blur** (`ADBE Radial Blur`) | `Spin` (angular arc samples) or `Zoom` (radial scale taps around `center`) | `BlurEffects.radial_blur()` | Python OpenCV multi-tap `cv2.remap` strongly preferred |
| **Smart Blur** (`ADBE Smart Blur`) | Edge-preserving Bilateral Filter ($G_{\sigma_s} \cdot G_{\sigma_r}$) | `BlurEffects.smart_blur()` | `smartblur=lr=2.5:ls=0.9:lt=15` |
| **Unsharp Mask** (`ADBE Unsharp Mask2`) | $I + A(I - G_\sigma * I)$ gated by $\|D\| \ge \text{threshold}$ | `BlurEffects.unsharp_mask()` | `unsharp=luma_msize_x=7:luma_msize_y=7:luma_amount=1.2` |
| **Camera Lens Blur** (`ADBE Camera Lens Blur`) | Polygonal iris bokeh kernel ($n$-gon blades + diffraction fringe + HDR highlight boost) | `BlurEffects.camera_lens_blur()` | `convolution` (small fixed kernel; Python preferred for bokeh) |

### 4.3 Distort (`DistortEffects`)

All distortions execute **inverse coordinate mapping** $(x_{src}, y_{src}) = T^{-1}(x_{dst}, y_{dst})$ via `cv2.remap` (bicubic/bilinear) to prevent blank pixel holes:

| AE Effect (`matchName`) | Algorithm & Parameters | `effects_engine.py` | Verified FFmpeg CLI Equivalent |
| :--- | :--- | :--- | :--- |
| **Ripple** (`ADBE Ripple`) | Radial sinusoid $\delta(r) = A(1 - r/R)^2 \sin(2\pi r/\lambda - \phi)$ | `DistortEffects.ripple()` | `geq` radial sine displacement |
| **Twirl** (`ADBE Twirl`) | Polar vortex $\theta_{src} = \theta - \alpha (1 - r/R)^2$ for $r < R$ | `DistortEffects.twirl()` | `geq` polar angle twist |
| **Bulge** (`ADBE Bulge`) | Elliptical radius $r_{src} = r^{1+h}$ (bloat) or $r^{1/(1+|h|)}$ (pinch) | `DistortEffects.bulge()` | `lenscorrection=cx=0.5:cy=0.5:k1=-0.4:k2=-0.1` |
| **Displacement Map** (`ADBE Displacement Map`) | Neutral `0.5`/`128`: $x_{src} = x + \Delta_x \cdot 2(0.5 - M_x)$ | `DistortEffects.displacement_map()` | `[0:v][1:v][2:v]displace=edge=wrap` |
| **Turbulent Displace** (`ADBE Turbulent Displace`) | Multi-octave fBm / curl noise displacement (`amount`, `size`, `complexity`, `evolution`) | `DistortEffects.turbulent_displace()` | `geq` compound sine approximation / Python fBm |
| **Polar Coordinates** (`ADBE Polar Coordinates`) | `rect_to_polar` or `polar_to_rect` with `interpolation` blend $0\dots1$ | `DistortEffects.polar_coordinates()` | `geq=p(mod(atan2(Y-H/2,X-W/2)+PI/2,2*PI)/(2*PI)*W, ...)` |
| **Corner Pin / CC Power Pin** (`ADBE Corner Pin`) | 4-point DLT projective homography (`perspective`) | `cv2.findHomography` + `warpPerspective` | `perspective=x0:y0:x1:y1:x2:y2:x3:y3:sense=destination` |
| **Warp / Mesh Warp / CC Bend It** | Parametric wave/arc/flag, Coons bicubic mesh, circular spine arc | `cv2.remap` / `RectBivariateSpline` | `geq` / `displace` |

### 4.4 Generate & Simulation (`GenerateEffects`)

- **Gradient Ramp (`ADBE Ramp`) & 4-Color Gradient (`ADBE 4ColorGradient`):** Linear/radial dot-product ramps with dithering scatter; Shepard inverse-distance weighting across 4 points (`effects_engine.py`: `GenerateEffects.gradient_ramp()`, `four_color_gradient()`; FFmpeg `gradients=s=1920x1080:type=linear:c0=#FF3232:c1=#3264FF`).
- **Grid (`ADBE Grid`) & Checkerboard (`ADBE Checkerboard`):** Modulo SDF grid lines and floor parity (`GenerateEffects.grid()`, `checkerboard()`; FFmpeg `drawgrid=w=64:h=64:t=2:c=cyan@0.8`).
- **Stroke / Write-on / Beam / Lightning / Cell Pattern:** Arc-length Bézier stamping (`Stroke`), segment SDF glow (`Beam`), recursive midpoint branching (`Lightning`), Worley $F_1$ / $F_2-F_1$ Voronoi cells (`Cell Pattern`).
- **CC Particle World (`CC Particle World`):** Semi-implicit Euler 3D particle integrator (`birth_rate`, `longevity`, `velocity`, `gravity`, `drag`, `floor_y` bounce/slide/stick, perspective projection + Z-sort) via `GenerateEffects.particle_system()`.
- **CC Rainfall / CC Snowfall / Wave World + Caustics / CC Mr. Mercury / Shatter / Foam:** Parallax stratified rain streaks & sinusoidal snow (`Rainfall`/`Snowfall`), 2D FDTD wave PDE + Snell refraction Jacobian divergence (`Wave World`/`Caustics`), 2D scalar metaball iso-surface + Blinn-Phong normals (`CC Mr. Mercury`), Voronoi rigid-body extrusion (`Shatter`), spatial-hash bubble repulsion (`Foam`).

### 4.5 Keying & Matte (`KeyingEffects`)

| AE Effect (`matchName`) | Exact Pipeline & Math | `effects_engine.py` | Verified FFmpeg CLI Equivalent |
| :--- | :--- | :--- | :--- |
| **Keylight 1.2** (`Keylight 906`) | 1) $YC_bC_r$ **chroma pre-blur** (`pre_blur` preserves sharp luma edges on 4:2:0 footage!) -> 2) Color-difference matte $\alpha_{raw} = 1 - \text{Gain}\frac{\max(0, G - (bR + (1-b)B))}{\text{ScreenRef}}$ -> 3) Clip Black/White + Shrink/Grow + Softness + Despot -> 4) Despill bias + luma restoration | `KeyingEffects.keylight_chroma_key()` | `format=rgba,chromakey=color=0x1EBE28:similarity=0.14:blend=0.08,despill=type=green:mix=0.5:expand=0.2` |
| **Color Key** (`ADBE Color Key`) | Hard color distance threshold + `edge_thin` + `edge_feather` | `KeyingEffects.color_key()` | `colorkey=color=0x00FF00:similarity=0.2:blend=0.05` |
| **Luma Key** (`ADBE Luma Key`) | Smoothstep on Rec.709 luma $Y$ (Brighter/Darker/Similar) | `KeyingEffects.luma_key()` | `lumakey=threshold=0.1:tolerance=0.05:softness=0.05` |
| **Spill Suppressor** (`ADBE Spill2` / `Ultra`) | Clamps green/blue excess against non-screen channels + restores original luma $Y$ | `KeyingEffects.spill_suppressor()` | `despill=type=green:mix=0.5:expand=0.2:brightness=0` |
| **Matte Choker / Simple Choker** | Morphological `erode`/`dilate`/`MORPH_OPEN` + Gaussian edge feather | `KeyingEffects` shrink/feather | `erosion` / `dilation` on alpha plane |

### 4.6 Stylize & Time (`StylizeEffects`)

| AE Effect (`matchName`) | Algorithm & Crucial Pipeline Rule | `effects_engine.py` | Verified FFmpeg CLI Equivalent |
| :--- | :--- | :--- | :--- |
| **Glow** (`ADBE Glo2`) | Soft-knee threshold $(I - T)/(1-T)$ -> wide Gaussian bloom in **32-bpc linear** -> `Screen` or `Add` composite | `StylizeEffects.glow()` | `split=2[b][g];[g]lutrgb=...,gblur=sigma=15[bl];[b][bl]blend=all_mode=screen` |
| **Vignette / CC Vignette** | Optical $\cos^4(\theta)$ / smoothstep elliptical attenuation. **Rule: Apply BEFORE creative `.cube` LUT!** | `StylizeEffects.vignette()` | `vignette=angle=PI/4:x0=w/2:y0=h/2` |
| **Chromatic Aberration** | Lateral lens dispersion: scale R outward (`1.008`), hold G (`1.0`), scale B inward (`0.992`) | `StylizeEffects.chromatic_aberration()` | `rgbashift=rh=4:bh=-4` (or `split`/channel scale) |
| **Film Grain / Add Grain** | Midtone bell-modulated grain $4L(1-L)$ with coarser Blue emulsion grain. **Rule: Apply LAST on stack!** | `StylizeEffects.film_grain()` | `noise=alls=14:allf=t+u` |
| **Mosaic** (`ADBE Mosaic`) | Grid block averaging or center-sample nearest-neighbor resize | `StylizeEffects.mosaic()` | `pixelize=w=16:h=16` |
| **Posterize** (`ADBE Posterize`) | Uniform scalar quantization into $L$ levels per channel | `StylizeEffects.posterize()` | `lutrgb=r='trunc(val/32)*32':g='...':b='...'` |
| **Find Edges** (`ADBE Find Edges`) | $3\times 3$ Sobel gradient magnitude $\sqrt{G_x^2 + G_y^2}$ (optional invert) | `StylizeEffects.find_edges()` | `sobel` or `edgedetect=mode=colormix` |
| **Threshold** (`ADBE Threshold2`) | Binary step cutoff on Rec.709 luminance $Y \ge T$ | `StylizeEffects.threshold()` | `format=gray,geq=lum='if(gte(lum(X,Y),128),255,0)'` |
| **Echo** (`ADBE Echo`) | Temporal ring-buffer accumulation $w_k = I_0 d^k$ (under *Time* menu in AE!) | `StylizeEffects.echo_frames()` | `lagfun=decay=0.85` / `tmix=frames=5:weights='1 0.8 0.5 0.3 0.15'` |
| **Time Stretch / Posterize Time** | Speed scaling & frame quantization | FFmpeg/MoviePy `setpts` / `fps` | `setpts=0.5*PTS` (2x), `fps=fps=8` (Posterize Time) |

### 4.7 Transitions (`TransitionEffects` & Verified FFmpeg `xfade`)

`TransitionEffects` implements `dissolve()`, `linear_wipe()`, `radial_wipe()`, `iris_wipe()`, `block_dissolve()`, and `build_ffmpeg_xfade_command()`.
- **Verified Official `libavfilter/vf_xfade.c` Transitions Only:**
  - *Fades/Blends:* `fade`, `fadeblack`, `fadewhite`, `fadegrays`, `fadefast`, `fadeslow`, `distance`, `dissolve`
  - *Wipes:* `wipeleft`, `wiperight`, `wipeup`, `wipedown`, `wipetl`, `wipetr`, `wipebl`, `wipebr`
  - *Slides & Smooth:* `slideleft`, `slideright`, `slideup`, `slidedown`, `smoothleft`, `smoothright`, `smoothup`, `smoothdown`, `coverleft`, `coverright`, `coverup`, `coverdown`, `revealleft`, `revealright`, `revealup`, `revealdown`
  - *Geometric/Iris/Slices:* `circlecrop`, `rectcrop`, `circleopen`, `circleclose`, `horzopen`, `horzclose`, `vertopen`, `vertclose`, `radial`, `diagtl`, `diagtr`, `diagbl`, `diagbr`, `hlslice`, `hrslice`, `vuslice`, `vdslice`, `hlwind`, `hrwind`, `vuwind`, `vdwind`, `squeezeh`, `squeezev`, `zoomin`, `pixelize`, `hblur`, `flyeye`
  - **WARNING:** `hwindslice` and `vwindslice` do **NOT** exist in upstream `vf_xfade.c` and will throw runtime errors—always use `hlwind`/`hrwind`/`hlslice`/`vuslice`.
- Always pair video `[0:v][1:v]xfade=transition=smoothleft:duration=1:offset=4[outv]` with audio `[0:a][1:a]acrossfade=d=1:c1=qsin:c2=qsin[outa]`.

### 4.8 Audio DSP & Broadcast Loudness (`scripts/audio_engine.py`)

`AudioProcessor` implements AE audio effects + FFmpeg `libavfilter` equivalents:
- **Parametric EQ (`ADBE AudParamEQ`):** Robert Bristow-Johnson (RBJ) 2nd-order biquad filters (`peaking`, `notch`, `lowshelf`, `highshelf`) via SciPy `sosfilt`/`lfilter` and FFmpeg `equalizer=f=1000:t=q:w=1.4:g=6,bandreject=f=60:t=q:w=10`.
- **Bass & Treble / High-Low Pass:** Shelving filters `bass=g=5:f=150,treble=g=-3:f=4000` and 2nd-order Butterworth `highpass=f=85:p=2,lowpass=f=12000:p=2` (kills AC rumble `<85 Hz` before compression/silence checks!).
- **Delay & Reverb:** Circular buffer delay (`aecho=0.8:0.88:350:0.45`) and algorithmic FDN/Schroeder reverb (`aecho=0.8:0.88:47|63|79|97:0.4|0.35|0.3|0.25`) or FFT convolution (`afir=dry=8:wet=6` with room impulse response WAV).
- **Dynamics & EBU R128 Normalization:** `acompressor=threshold=-18dB:ratio=4:attack=10:release=150:makeup=2` + two-pass/single-pass `loudnorm=I=-16:TP=-1.5:LRA=11`.
- **Automated Music Ducking:**
  ```bash
  ffmpeg -y -i bg_music.wav -i dialogue.wav -filter_complex "
    [1:a]asplit=2[sc][vox];
    [0:a][sc]sidechaincompress=threshold=0.025:ratio=6:attack=25:release=350:makeup=1[ducked];
    [ducked][vox]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-16:TP=-1.5[outa]
  " -map "[outa]" final_mix.wav
  ```
  *Critical Flag:* Always set `normalize=0` on `amix`, otherwise FFmpeg attenuates inputs by `-6 dB`.
- **Convert Audio to Keyframes (`convert_audio_to_keyframes()`):** Replicates AE's `Audio Amplitude` Null (`Left Channels`, `Right Channels`, `Both Channels` normalized `0–100` per video frame) to drive expressions and audio visualizers.

### 4.9 Built-in `effects_engine.py` Preset Packs

| Preset Name | Look & Pipeline Stack | Best Use Case |
| :--- | :--- | :--- |
| **`cinematic`** | Contrast S-curve + warm highlight/cool shadow `ColorBalance` + subtle `.cube`/film curve + soft `vignette` + light luma `film_grain` | Short films, B-roll, documentary |
| **`vibrant`** | Skin-safe `Vibrance` boost + crisp `Unsharp Mask` + balanced highlight lift | Travel, product, lifestyle |
| **`teal_orange`** | Split-tone Shadows toward cyan/teal (`-R, +B`), Highlights/skin toward warm amber (`+R, -B`) + contrast | YouTube tech/talking head, action |
| **`noir`** | Desaturated monochrome (`Hue/Sat = -100`) + steep S-curve `Curves` + deep `vignette` + medium `film_grain` | Dramatic intros, flashbacks |
| **`vhs_retro`** | Lateral `chromatic_aberration` + soft `gaussian_blur` + horizontal scanline modulation + warm faded blacks (`Levels out_black`) + heavy grain | Retro overlays, music videos |
| **`clean_vlog`** | `auto_levels` cast neutralization + gentle `Smart Blur` skin polish + subtle `Unsharp Mask` + natural contrast | Tutorials, talking heads, Zoom/OBS |
| **`neon_glow`** | High-contrast dark lift + HDR 32-bit `glow(threshold=0.6, intensity=1.8)` + vibrant saturation + cool tint | Motion graphics, cyber/gaming edits |

---

## 5. Autonomous Silent Part Removal Protocol

**CRITICAL RULE:** Never run `ffmpeg -i video.mp4 -af "silenceremove=..." out.mp4` on a video container. FFmpeg's `silenceremove` audio filter drops audio samples without removing corresponding video frames, causing progressive audio/video desynchronization (up to 45+ seconds within 5 minutes!). Always run a frame-locked **Extract -> Detect -> Post-Process -> Rational Frame Align -> Cut-and-Join** pipeline via [`scripts/silence_remover.py`](scripts/silence_remover.py).

### 5.1 10-Step Production Silence Removal Pipeline

```text
[Input Video] ─► 1. Extract PCM Audio (ffmpeg -vn -acodec pcm_s16le)
             ─► 2. Probe Exact Rational FPS (ffprobe r_frame_rate via Fraction)
             ─► 3. Windowed Analysis (25 ms window, 10 ms hop -> dBFS / STFT / VAD)
             ─► 4. Threshold / Adaptive Noise Floor Calibration (15th pct + 8 dB SNR)
             ─► 5. Morphological Filter (bridge gaps < min_silence; drop clicks < min_speech)
             ─► 6. Asymmetric Padding (pad_before ~0.12s, pad_after ~0.22s) + Interval Merge
             ─► 7. Snap Kept Intervals to Rational Frame Boundaries (Fraction(k)/fps)
             ─► 8. Frame-Accurate Segment Cutting (FFmpeg trim/atrim or parallel chunks)
             ─► 9. Symmetric-Overlap Crossfade (10-25 ms acrossfade / afade -> 0-frame A/V drift!)
             ─► 10. Remux +faststart (or MoviePy v1/v2 fallback)
```

### 5.2 Multi-Engine Detection Strategy (`engine="auto"`)

| Engine Flag | Algorithm / Basis | When to Choose | Critical Edge-Case Fix Implemented |
| :--- | :--- | :--- | :--- |
| **`ffmpeg`** | Streaming C RMS `silencedetect` | Long multi-hour 4K recordings (`O(1)` RAM) | Pairs unclosed EOF `silence_start` with `ffprobe` total duration |
| **`librosa`** | Frame RMS or Vocal-Band STFT (`250–4000 Hz`) | Fan/AC hum `<250 Hz` or studio voiceovers | Passes **`ref=1.0`** (`top_db=-thresh`) instead of `ref=np.max` mic-bump trap |
| **`pydub`** | `AudioSegment` chunk dBFS | Short clips, pure-Python PCM workflows | Sets **`seek_step=10`** (`10x–20x` faster than `seek_step=1`) |
| **`silero`** | Deep Conv1D + LSTM speech probability | **Best quality** with background music, typing, café noise | Graceful fallback if `torch`/`onnxruntime` unavailable |
| **`webrtcvad`** | 6-subband GMM (`80–4000 Hz`) | Real-time low-CPU speech detection (`aggressiveness=0..3`) | Enforces exact `16 kHz` mono `int16` `10/20/30 ms` frames |
| **`numpy`** | Zero-external-dependency sliding-window RMS | Always available fallback (`window_ms=25`, `hop_ms=10`) | Channel-wise RMS power mix avoids inverted-phase mic cancellation |

- **Adaptive Threshold Calibration (`auto_threshold=True`):**
  1. Discard digital zero padding (`dBFS <= -110.0`).
  2. Compute noise floor at the **15th percentile** ($P_{15}$) and speech level at **85th percentile** ($P_{85}$).
  3. Place threshold at $\min(P_{15} + 8.0\text{ dB},\; P_{15} + 0.45(P_{85} - P_{15}))$, clamped to `[-58.0, -22.0]` dBFS.
- **Channel Downmix Rule:** Never average `(L + R) / 2` before silence analysis—dual-lavalier or phase-inverted mics cancel speech! Compute channel-wise RMS power $\sqrt{(L^2 + R^2)/2}$ or max per-channel RMS.

### 5.3 Rational Frame Alignment & GOP Mechanics

1. **NTSC Rational Exactness:**
   Never hardcode `29.97` or `23.976` floats. Parse `ffprobe` `r_frame_rate` directly into `fractions.Fraction` (`Fraction(30000, 1001)`). Over 1 hour (`108,000` frames), `29.97` vs `30000/1001` causes **`3.60 s` of cumulative desync**!
   ```python
   aligned_time = Fraction(frame_idx) / fps_fraction
   audio_sample = round(float(aligned_time * sample_rate))
   ```
2. **Outward vs. Nearest Snapping:** Use outward snapping (`floor(t_start * fps)` and `ceil(t_end * fps)`) when syllable protection is paramount; drop degenerate intervals where `end_frame <= start_frame`.
3. **VFR Normalization:** If `r_frame_rate != avg_frame_rate` (OBS, iPhone, screen recordings), enable CFR normalization (`-fps_mode cfr`) before cutting.
4. **H.264/HEVC Seeking Rule:** Never combine `-ss` + `-c:v copy` on arbitrary cut timestamps—P/B frames missing a leading IDR keyframe produce green smearing and frozen video. Place `-ss` **before** `-i` with re-encoding (`-c:v libx264 -crf 18`) for fast $O(\text{GOP})$ frame-accurate cuts.
5. **100+ Cuts Command-Line Safety:** For $> 50$ segments, avoid massive single-string `-filter_complex` commands (hits Windows 32,767-char limit). Pre-cut segments with `afade=t=in:d=0.012,afade=t=out:st=...,d=0.012` and join via `ffmpeg -f concat -safe 0 -i list.txt -c copy`.

### 5.4 Modes, Split Edits, Variable Speed & Preview

- **`mode="cut"` (Default):** Removes silent spans and joins active segments with symmetric `crossfade_duration=0.02` (margin-extended `acrossfade=d=0.02:c1=qsin:c2=qsin` preserves exact 0-frame total audio/video length!).
- **`mode="speedup"` (Variable Speed):** Speeds silent intervals (`4x–8x`) while keeping speech at `1.0x`, chaining pitch-preserving `atempo` filters (`[0.5, 2.0]` cascades for `0.5x–100x` support!) and attenuating fast-forwarded silence (`volume=0.15`).
- **J-Cuts & L-Cuts (Split Edits):** Offset audio transitions relative to video cuts (`overlap=0.5–1.5s`) so incoming speaker audio leads the cut (`J-cut`) or outgoing voice carries over B-roll (`L-cut`).
- **Dry-Run Preview (`--preview`):** Computes exact cut table, kept percentage, total seconds saved, and JSON EditPlan without rendering video—ideal for AI verification before committing encode time:
  ```bash
  python scripts/silence_remover.py talk.mp4 --preview --thresh -40 --min-silence 0.5 --padding 0.1
  python scripts/silence_remover.py talk.mp4 -o talk_cut.mp4 --engine auto --mode cut
  python scripts/silence_remover.py screen_demo.mp4 -o fast_demo.mp4 --mode speedup --silent-speed 6.0
  ```

---

## 6. Motion Graphics & VFX Templates Protocol

[`scripts/motion_graphics.py`](scripts/motion_graphics.py) replicates AE's typography, shape layer, keyframe curve, and audio-visualizer subsystems in Python (`Pillow` + `OpenCV` + `NumPy` + `FFmpeg` / `MoviePy` v1/v2-safe) with direct video overlay compositing (`overlay_graphic_on_video()`).

### 6.1 Core Motion Graphics Rules

1. **The 2–4 Frame Stagger Rule:** Never animate all graphic elements simultaneously. Stagger entrances by `2–4 frames` (`0f: Accent Bar -> 4f: Backing Plate -> 8f: Primary Headline -> 12f: Subtitle Role`).
2. **Modern Easing Curve:** Replace sluggish `33.33%` linear Easy Ease with snappy cubic Bezier ease-out (`cubic_bezier(0.16, 1.0, 0.3, 1.0)`, `~80%` incoming influence) or `inertial_bounce(freq=3.0, decay=4.5)` for playful UI pops.
3. **Responsive Bounds (`sourceRectAtTime()` Pattern):** Always measure rendered text bounding box via Pillow `textbbox()` before sizing lower-third plates/pills—never hardcode fixed pixel box widths that clip long names or leave empty voids on short names.
4. **Protected Intro/Outro Regions (MOGRT Pattern):** Keep entrance (`0–0.6 s`) and exit (`dur-0.5 s – dur`) animation durations fixed regardless of total graphic hold duration (`Responsive Design - Time`).

### 6.2 Standard Templates & Implementation Specs

| Template | AE Native Architecture | `MotionGraphicsBuilder` Method | Key Design Parameters |
| :--- | :--- | :--- | :--- |
| **Lower Thirds** | Accent `Trim Paths` bar + auto-sized `sourceRectAtTime()` rounded box + staggered alpha-matted `TextLayer`s | `create_lower_third()` | Styles: `minimal_line`, `dynamic_pill`, `glassmorphic` (blurred backdrop + `12%` white fill + `1.5 px` border) |
| **Title Sequences** | Opposing motion (slide + tracking expansion `Line Anchor=50%`) + `Range Selector` (`Ramp Up`, `Smooth`) | `create_title_animation()` | Contrast **3:1** scale ratio (hero vs eyebrow), presets: `fade`, `slide`, `scale`, `typewriter`, `cinematic_tracking` |
| **Logo Reveals** | `Trim Paths` stroke write-on, `Fractal Noise` luma wipe, `Glow` sweep, or `CC Particle World` burst | `create_logo_reveal()` | Styles: `fade`, `scale`, `wipe`, `glow_sweep`, `particle_burst` (RGBA PNG input preserved) |
| **Countdown Timers** | Tabular/monospaced `MM:SS` expression text + optional circular `Trim Paths` progress ring | `create_countdown()` | Always enforce tabular/monospace digits so `"1"` vs `"8"` causes zero horizontal jitter |
| **Audio Spectrum** | Pre-EQ low-pass `20–150 Hz` trigger + log-spaced FFT bins + `Polar Coordinates` / circular Mask | `create_audio_visualizer()` | Styles: `circular`, `bars`, `waveform`; logarithmic Mel/Hz bands prevent 80% bass bunching |
| **Data / Infographics** | Bottom-anchored `Rectangle` bars + concentric `Ellipse` strokes (`Stroke = 2*R`) + chained `Trim Paths` | `ShapeEngine` + `KeyframeCurve` | Drive shape progress + numeric text readout from one shared normalized slider curve |

### 6.3 Social Media Formats & UI Safe Zones (`get_safe_zone()`)

Always clamp titles, captions, lower thirds, and CTAs inside platform safe boxes before compositing:

| Platform / Aspect | Ratio | Resolution | Max Duration | Mandatory Safe Margin Insets |
| :--- | :--- | :--- | :--- | :--- |
| **YouTube / Broadcast** | `16:9` | `1920×1080` / `3840×2160` | 12 hours | **Action Safe:** `5%` (`1824×1026`); **Title Safe:** `10%` (`1728×972`) |
| **TikTok** | `9:16` | `1080×1920` | 10 min (15–60s ideal) | Top `240 px`, Bottom `660 px`, Left `90 px`, Right `180 px` |
| **Instagram Reels** | `9:16` | `1080×1920` | 90s–3 min | Top `269 px`, Bottom `672 px`, Left/Right `65 px` |
| **YouTube Shorts** | `9:16` | `1080×1920` | 3 min | Top `288 px`, Bottom `672 px`, Left `48 px`, Right `192 px` |
| **Universal 9:16 Cross-Post** | `9:16` | `1080×1920` | < 90s | Keep all titles/faces/captions inside central **`900 × 1400 px`** (`x: 90..990`), **`>= 675 px`** from bottom! |
| **Instagram Portrait** | `4:5` | `1080×1350` | 60s (Feed) | `60 px` outer margin (largest mobile feed footprint) |
| **Square Social Feed** | `1:1` | `1080×1080` | Platform-dependent | `60 px` outer margin |

---

## 7. Complete AE Expressions Reference

Adobe After Effects expressions run in a **read-only, stateless per-frame sandbox** (Legacy ES3 `"extendscript"` or Modern V8 `"javascript-1.0"`, up to `5x` faster). Every expression returns the value of its **final evaluated statement** (no mutation of project state, files, or other layers).

### 7.1 Essential Context Objects & Globals

| Symbol | Key Members & Critical Rules |
| :--- | :--- |
| **`time` / `value` / `colorDepth`** | Comp time in seconds (`Number`); current unevaluated/keyframed value (`Mixed`); project bit depth (`8`, `16`, `32`). |
| **`thisComp`** | `width`, `height`, `duration`, `frameDuration`, `pixelAspect`, `name`, `numLayers`, `layer(idxOrName)`, `layer(thisLayer, -1)`, `activeCamera`, `bgColor`, `marker`. **WARNING:** `thisComp.frameRate` does **NOT** exist in expressions—always compute FPS via **`1 / thisComp.frameDuration`**! |
| **`thisLayer`** | `name`, `index` (1-based), `inPoint`, `outPoint`, `startTime`, `width`, `height`, `hasVideo`, `hasAudio`, `source`, `parent`, `hasParent`, `transform`, `effect(name)`, `mask(name)`, `sourceRectAtTime(t, includeExtents)`, `sampleImage(pt, radius, postEffect, t)`, `toComp()`, `fromComp()`, `toWorld()`, `fromWorld()`, `toCompVec()`, `toWorldVec()`. |
| **`thisProperty`** | `value`, `valueAtTime(t)`, `velocity`, `velocityAtTime(t)`, `speed`, `speedAtTime(t)`, `numKeys`, `key(idx)`, `nearestKey(t)`, `propertyIndex`, `propertyGroup(n)`. |
| **Global Functions** | `comp(name)`, **`footage(name)`** (global, NOT `thisComp.footage()`), `posterizeTime(fps)`, `linear(t, tMin, tMax, v1, v2)`, `ease(t, tMin, tMax, v1, v2)`, `easeIn(...)`, `easeOut(...)`, `clamp(val, min, max)`, `degreesToRadians(deg)`, `radiansToDegrees(rad)`, `timeToFrames(t)`, `framesToTime(f)`, `timeToTimecode(t)`. *(Note: `smoothStep()` does NOT exist in AE—use `ease(x, min, max, 0, 1)`.)* |

### 7.2 Procedural Motion, Randomness & Vector Math

- **Wiggle:** `wiggle(freq, amp, octaves=1, amp_mult=0.5, t=time)` — continuous multi-octave Perlin/gradient noise around `value`.
  - *X-Axis Only:* `var w = wiggle(4, 60); [w[0], value[1]];`
  - *Uniform Scale:* `var w = wiggle(3, 20); [w[0], w[0]];`
  - *Seamless Loop (`loopDur = 4s`):*
    ```javascript
    var freq = 1.5, amp = 40, loopDur = 4;
    var t = time % loopDur;
    linear(t, 0, loopDur, wiggle(freq, amp, 1, 0.5, t), wiggle(freq, amp, 1, 0.5, t - loopDur));
    ```
- **Loops:** `loopOut(type="cycle", numKeyframes=0)` / `loopIn(...)` / `loopOutDuration(...)`:
  - `"cycle"` (jump back to start), `"pingpong"` (forward/reverse), `"offset"` (accumulates delta `lastKey - firstKey`), `"continue"` (preserves outgoing tangent velocity).
- **Random & Perlin Noise:**
  - `seedRandom(seed, timeless=false)` — pass **`timeless=true`** (`seedRandom(index, true); random(100);`) so values stay constant across frames instead of strobing every frame!
  - `random([a, b])`, `gaussRandom([a, b])`, `noise(x_or_vec)` (deterministic continuous Perlin-like scalar in **`[-1, 1]`**).
- **Vector Math & 3D Aiming:**
  - Always prefer `add(a, b)`, `sub(a, b)`, `mul(v, s)`, `div(v, s)`, `length(a, b)`, `normalize(v)`, `dot(a, b)`, `cross(a, b)`, `lookAt(fromPoint, atPoint)` over raw JS `+`/`-` when authoring portable or external `.jsx` library code (external `.jsx` files bypass AE V8's array-math pre-processor!).
- **Common Production Snippets:**
  - *Inertial Bounce (Overshoot after last keyframe):*
    ```javascript
    var n = 0;
    if (numKeys > 0) {
        n = nearestKey(time).index;
        if (key(n).time > time) n--;
    }
    var t = (n === 0) ? 0 : time - key(n).time;
    if (n > 0 && t < 1.5) {
        var v = velocityAtTime(key(n).time - thisComp.frameDuration);
        var amp = 0.05, freq = 3.0, decay = 4.0;
        add(value, mul(v, amp * Math.sin(freq * t * 2 * Math.PI) / Math.exp(decay * t)));
    } else {
        value;
    }
    ```
  - *Auto-Sizing Box (`Rectangle Path > Size` & `Position`):*
    ```javascript
    // Size:
    var r = thisComp.layer("Title Text").sourceRectAtTime(time, false);
    [r.width + 64, r.height + 36];
    // Position:
    [r.left + r.width / 2, r.top + r.height / 2];
    ```
  - *Audio-Reactive Scale Kick:*
    ```javascript
    var lvl = thisComp.layer("Audio Amplitude").effect("Both Channels")("Slider");
    var s = ease(lvl, 10, 35, 100, 132);
    [s, s];
    ```
  - *Auto-Orient Camera / 3D Billboard:* `lookAt(transform.position, thisComp.layer("Subject").transform.position);`

### 7.3 Sandboxed Python Expression Evaluator (`ae_expression_runner.py`)

[`scripts/ae_expression_runner.py`](scripts/ae_expression_runner.py) safely parses and evaluates AE expressions using an **AST-sandboxed evaluator** (never unsafe Python `eval` on arbitrary builtins!), supporting `CompProxy` (`thisComp`), `LayerProxy` (`thisLayer`), `PropertyProxy` (`thisProperty`), `Math.*`, deterministic `wiggle()`, `loopOut()`/`loopIn()`, `linear()`, `ease()`, `seedRandom()`, `noise()`, `lookAt()`, and vector math:
```bash
python scripts/ae_ai_cli.py eval-expr "wiggle(3, 25)" --duration 4.0 --fps 30 --value "[960, 540]"
python scripts/ae_expression_runner.py --expr "ease(time, 0, 1.5, [100, 540], [1820, 540])" --duration 2.0 --fps 30
```

---

## 8. CLI & Declarative JSON Composition Schema

### 8.1 Master CLI (`scripts/ae_ai_cli.py`)

Run **all** capabilities from one unified entry point (`python scripts/ae_ai_cli.py ...` or `ae-ai ...` when installed via `pip install -e .`):

| Subcommand | Purpose & Key Flags | Underlying Engine |
| :--- | :--- | :--- |
| **`auto <input> -o <output>`** | Autonomous end-to-end pipeline: inspects via `ProjectAnalyzer`, removes silence, applies preset/effects, overlays lower third / title, ducks music & normalizes audio, renders target preset (`--goal "..."`, `--preset`, `--no-silence-cut`, `--lower-third`, `--subtitle`, `--music`, `--export-preset`) | Full stack |
| **`analyze <input>`** | Outputs complete `EditPlan` JSON with stream metadata, noise floor, optimal threshold, visual color/sharpness stats (`--json-out plan.json`) | `project_analyzer.py` |
| **`cut-silence <input> -o <output>`** | Removes or speeds up silent segments frame-accurately (`--engine auto\|ffmpeg\|librosa\|pydub\|silero\|numpy`, `--mode cut\|speedup`, `--thresh -40`, `--min-silence 0.5`, `--padding 0.1`, `--preview`) | `silence_remover.py` |
| **`effects <input> -o <output>`** | Applies named AE effect preset or ordered effect stack + `.cube` LUT (`--preset cinematic\|teal_orange\|vibrant\|noir\|vhs_retro\|clean_vlog\|neon_glow`, `--lut look.cube`) | `effects_engine.py` |
| **`mograph`** | Generates lower thirds, titles, countdowns, logo reveals, or audio visualizers, optionally compositing directly onto video (`--type`, `--title`, `--subtitle`, `--overlay-on`, `-o`) | `motion_graphics.py` |
| **`audio <input> -o <output>`** | Runs Parametric EQ, Bass/Treble, Compressor, Reverb, EBU R128 Loudnorm, sidechain music ducking, or audio-to-keyframes JSON extraction | `audio_engine.py` |
| **`render <comp.json>`** | Executes a declarative AE-AI JSON composition specification (multi-layer comps, transforms, keyframes, expressions, effects, transitions, audio, export) | Orchestrator |
| **`batch <input_dir> -o <out_dir>`** | Parallel `ThreadPoolExecutor` render queue with hardware encoder detection (`nvenc`/`qsv`/`videotoolbox`), retries, and `.aep` `aerender` support (`--preset`, `--scale-mode fit\|fill\|stretch\|none`, `--workers`, `--manifest`) | `batch_renderer.py` |
| **`export-jsx <comp.json> -o script.jsx`** | Compiles declarative `comp.json` (or standalone actions) into native Adobe After Effects `.jsx` using verified `matchName`s + optional `aerender` command | `extendscript_generator.py` |
| **`eval-expr "<expr>"`** | Evaluates an AE expression across `[0, duration]` into JSON keyframes/samples (`--duration`, `--fps`, `--value`) | `ae_expression_runner.py` |

### 8.2 Declarative JSON Composition Schema (`comp.json`)

Use this schema for `ae_ai_cli.py render comp.json` AND `ae_ai_cli.py export-jsx comp.json -o build.jsx`:

```json
{
  "schema_version": "1.0.0",
  "composition": {
    "name": "Hero_Edit_1080p",
    "width": 1920,
    "height": 1080,
    "fps": 30,
    "duration": 15.0,
    "bits_per_channel": 32,
    "linearize_working_space": true,
    "bg_color": [0.05, 0.06, 0.09],
    "motion_blur": { "enabled": true, "shutter_angle": 180, "shutter_phase": -90 }
  },
  "preprocessing": {
    "silence_removal": {
      "enabled": true,
      "engine": "auto",
      "mode": "cut",
      "auto_threshold": true,
      "threshold_db": -40.0,
      "min_silence_duration": 0.5,
      "pad_before": 0.12,
      "pad_after": 0.22,
      "crossfade_duration": 0.02
    }
  },
  "layers": [
    {
      "id": "main_footage",
      "type": "footage",
      "source": "raw_talk.mp4",
      "in_point": 0.0,
      "out_point": 15.0,
      "blend_mode": "normal",
      "transform": {
        "anchor_point": [960, 540],
        "position": [960, 540],
        "scale": [100, 100],
        "rotation": 0.0,
        "opacity": 100.0
      },
      "keyframes": {
        "scale": [
          { "time": 0.0, "value": [100, 100], "interp": "bezier", "out_influence": 0.75 },
          { "time": 1.2, "value": [106, 106], "interp": "bezier", "in_influence": 0.75 }
        ]
      },
      "expressions": {
        "position": "value + [0, Math.sin(time * 2) * 3]"
      },
      "effects": [
        { "name": "Lumetri Color", "match_name": "ADBE Lumetri", "params": { "exposure": 0.15, "contrast": 14, "vibrance": 18, "vignette_amount": -0.35 } },
        { "name": "Apply Color LUT", "params": { "cube_path": "luts/teal_orange.cube", "intensity": 0.75 } },
        { "name": "Film Grain", "params": { "strength": 8.0 } }
      ]
    },
    {
      "id": "host_lower_third",
      "type": "motion_graphic",
      "template": "lower_third",
      "style": "glassmorphic",
      "in_point": 1.0,
      "out_point": 5.5,
      "params": {
        "title": "DR. ELENA VANCE",
        "subtitle": "Principal Graphics Architect",
        "accent_color": [56, 189, 248],
        "safe_zone": "16:9"
      }
    }
  ],
  "audio_mix": {
    "voice_fx": { "highpass_hz": 85, "eq_bands": [{ "freq": 3200, "gain_db": 3.0, "q": 1.4 }], "compressor": { "threshold_db": -18, "ratio": 3.5 } },
    "music_bed": { "source": "ambient_bed.mp3", "duck_under_voice": true, "duck_threshold": 0.025, "duck_ratio": 6.0, "base_volume_db": -14.0 },
    "loudness_target_lufs": -16.0,
    "true_peak_dbtp": -1.5
  },
  "export": {
    "preset": "youtube_1080p",
    "output_path": "renders/hero_final.mp4",
    "use_hw_accel": true
  }
}
```

### 8.3 Supported `batch_renderer.py` Export Presets (`EXPORT_PRESETS`)

| Preset Key | Container / Codec | Pixel Format & Spec | Target Delivery |
| :--- | :--- | :--- | :--- |
| **`mp4_h264`** | `.mp4` / `libx264` (`h264` HW) | `yuv420p`, CRF 18, `+faststart` | Universal web/desktop H.264 |
| **`mp4_h265`** | `.mp4` / `libx265` (`hevc` HW) | `yuv420p`, CRF 20, `-tag:v hvc1` | High-efficiency HEVC (Apple-compatible) |
| **`prores_422`** | `.mov` / `prores_ks` (`-profile:v 3`) | `yuv422p10le`, `pcm_s16le` | 10-bit 4:2:2 HQ editing master |
| **`prores_4444`** | `.mov` / `prores_ks` (`-profile:v 4`) | **`yuva444p10le` (Alpha!)**, `pcm_s16le` | Motion graphics overlays with transparency |
| **`dnxhd`** | `.mov` / `dnxhd` (`dnxhr_hq`) | `yuv422p`, `pcm_s16le` | Broadcast / Avid / Resolve intermediate |
| **`webm_vp9`** | `.webm` / `libvpx-vp9` + `libopus` | `yuv420p`, CRF 24 | Modern web / transparent WebM |
| **`av1`** | `.mp4` / `libsvtav1` + `aac` | `yuv420p`, CRF 28 | Next-gen streaming compression |
| **`gif`** | `.gif` (2-pass `palettegen`/`paletteuse`) | 15 fps custom palette | High-quality loops / docs |
| **`png_sequence`** | `frame_%04d.png` | `rgba` lossless | VFX / frame-accurate archival |
| **`youtube_4k`** | `.mp4` / `libx264` (`3840×2160`) | `yuv420p`, CRF 16, AAC 320k | YouTube 4K UHD 16:9 |
| **`youtube_1080p`** | `.mp4` / `libx264` (`1920×1080`) | `yuv420p`, CRF 18, AAC 192k | YouTube 1080p Full HD 16:9 |
| **`tiktok_reels`** | `.mp4` / `libx264` (`1080×1920`, 30 fps) | `yuv420p`, CRF 18 | TikTok, IG Reels, YT Shorts (`9:16`) |
| **`instagram_square`** | `.mp4` / `libx264` (`1080×1080`, 30 fps) | `yuv420p`, CRF 19 | Instagram Square Feed (`1:1`) |
| **`instagram_portrait`** | `.mp4` / `libx264` (`1080×1350`, 30 fps) | `yuv420p`, CRF 19 | Instagram Portrait Feed (`4:5`) |

---

## 9. Platform-Specific Execution Rules

Follow the integration rule matching the AI host executing this skill:

| AI Platform | Adapter / Config File | Execution & Tooling Protocol |
| :--- | :--- | :--- |
| **Claude (Code / Desktop / MCP)** | [`platform-adapters/CLAUDE.md`](platform-adapters/CLAUDE.md), [`prompts/claude-system-prompt.md`](prompts/claude-system-prompt.md), [`platform-adapters/mcp-server.json`](platform-adapters/mcp-server.json) | Use `<thinking>` to inspect `project_analyzer.py` output before editing. Invoke MCP tools (`ae_analyze_project`, `ae_remove_silence`, `ae_apply_effects`, `ae_create_motion_graphic`, `ae_eval_expression`, `ae_generate_jsx`, `ae_render_pipeline`) via [`platform-adapters/mcp_server.py`](platform-adapters/mcp_server.py) or bash CLI `scripts/ae_ai_cli.py`. Render `comp.json` summaries in Artifacts when helpful. |
| **Google Gemini & Antigravity** | `SKILL.md` (native), [`platform-adapters/GEMINI.md`](platform-adapters/GEMINI.md), [`prompts/gemini-system-prompt.md`](prompts/gemini-system-prompt.md) | Leverage native multimodal video/frame inspection to check white balance, framing, and safe zones; run `scripts/ae_ai_cli.py` and `ffprobe` directly in terminal/code execution and verify sampled output frames visually. |
| **xAI Grok** | [`platform-adapters/GROK.md`](platform-adapters/GROK.md), [`prompts/grok-system-prompt.md`](prompts/grok-system-prompt.md) | Output direct, verified one-shot FFmpeg CLI commands and standalone Python invocations (`scripts/ae_ai_cli.py auto ...`) with exact parameter flags and zero filler prose. |
| **OpenAI ChatGPT / GPT-4** | [`platform-adapters/OPENAI.md`](platform-adapters/OPENAI.md), [`prompts/chatgpt-system-prompt.md`](prompts/chatgpt-system-prompt.md) | Map requests to the OpenAI function-calling schemas (`analyze_project`, `remove_silence`, `apply_effects`, `create_mograph`, `render_video`); inside Code Interpreter sandbox, execute Python OpenCV/NumPy/Pillow/FFmpeg steps directly. |
| **DeepSeek / Llama / Qwen / Mistral** | [`platform-adapters/LLAMA.Modelfile`](platform-adapters/LLAMA.Modelfile), [`platform-adapters/MISTRAL.md`](platform-adapters/MISTRAL.md), [`prompts/deepseek-llama-prompt.md`](prompts/deepseek-llama-prompt.md) | Load the high-density compact system prompt to preserve context budget; emit deterministic CLI commands (`scripts/ae_ai_cli.py`) or structured `comp.json` specs without inventing non-existent FFmpeg filters. |
| **GitHub Copilot / Cursor / Windsurf** | [`platform-adapters/COPILOT.md`](platform-adapters/COPILOT.md), [`platform-adapters/CURSOR.mdc`](platform-adapters/CURSOR.mdc) | Install into `.github/copilot-instructions.md` or `.cursor/rules/ae-ai-skill.mdc`. Always import package symbols from `scripts` (`scripts/__init__.py`) and run `pytest` + `python -m py_compile` after script changes. |

---

## 10. Pre-Delivery Quality Checklist & Common Pitfalls

### 10.1 Mandatory Pre-Delivery QA Checklist

Before delivering any rendered video, motion graphic, or `.jsx` script to the user, confirm **all 12 checks**:

1. **Inspection Completed:** Ran `project_analyzer.py` / `ffprobe` first; verified exact resolution, `r_frame_rate`, pixel format, and audio sample rate.
2. **A/V Sync Verified:** Used `Fraction(r_frame_rate)` and cut-and-join (never `-af silenceremove` on video); `|video_duration - audio_duration| < 0.05 s`.
3. **Zero Clicks/Pops at Cuts:** Applied `10–25 ms` symmetric `acrossfade` / `afade` on all cut splices.
4. **No Mid-GOP Corruption:** Used re-encoding (`-ss` before `-i` + `libx264`) or verified IDR boundaries; zero green/frozen leading frames.
5. **Color Pipeline Order Correct:** Exposure/WB/Curves -> Vignette -> `.cube` 3D LUT -> Film Grain **last** (in `float32` linear light for blurs/glows).
6. **Alpha & Keying Clean:** Pre-blurred chroma before keying (`pre_blur`), applied spill suppression with luma restoration, and avoided premultiplied dark halos.
7. **Safe Zones Respected:** All titles, lower thirds, and captions sit inside `900×1400` / `>= 675 px` bottom clearance for `9:16` vertical, or `10%` Title Safe for `16:9`.
8. **Loudness Normalized:** Speech at `-16 LUFS` (web/social) or `-24 LUFS` (broadcast), `True Peak <= -1.0 dBTP`, background music sidechain-ducked with `amix normalize=0`.
9. **Stabilization Ordered Properly:** Stabilized per segment *or* before jump cuts—never ran `vidstab` across spliced jump cuts.
10. **Verified Filters & Expressions Only:** Used real upstream FFmpeg `vf_xfade.c` transitions; used `1 / thisComp.frameDuration` (not `thisComp.frameRate`) and `footage()` global in expressions.
11. **Verified Native `.jsx` Safety (Mode B):** Used canonical `matchName` strings (never localized UI names), wrapped edits in `app.beginUndoGroup()`/`endUndoGroup()`, and remembered 1-based AE collections vs 0-based `selectedLayers`.
12. **Container & Playback Ready:** Encoded SDR web MP4s with `-pix_fmt yuv420p` and `-movflags +faststart` for instant streaming playback.

### 10.2 Critical Engineering Pitfalls Reference

| Trap / Hallucination | Why It Fails | Exact Engineering Fix |
| :--- | :--- | :--- |
| `ffmpeg -i vid.mp4 -af silenceremove=...` | Drops audio samples without dropping video frames; causes severe progressive A/V desync. | Use `silencedetect` + frame-aligned `trim`/`atrim` + `concat` (`silence_remover.py`). |
| Using `29.97` / `23.976` floats | Accumulates `3.6 s` drift over 1 hour of NTSC footage. | Parse `ffprobe` `r_frame_rate` into `fractions.Fraction(30000, 1001)`. |
| `librosa.effects.split(y, top_db=40)` default | Default `ref=np.max` anchors threshold to loudest mic bump instead of absolute dBFS. | Always pass **`ref=1.0`** for absolute `-40 dBFS`, or compute STFT/RMS directly. |
| `pydub.silence.detect_silence(..., seek_step=1)` | Runs 3.6M Python loops per hour of audio (minutes of CPU stall). | Pass **`seek_step=10`** (`10x–20x` faster, sub-frame precision). |
| `ffmpeg silencedetect` missing final `silence_end` | Video ending in silence emits unclosed `silence_start` with no `silence_end`. | Pair any unclosed `pending_start` with `ffprobe` total stream duration. |
| `amix=inputs=2` without `normalize=0` | Quietly drops mixed voice + music levels by `-6 dB`. | Always specify `amix=inputs=2:duration=longest:normalize=0`. |
| `-ss <t> -i in.mp4 -c:v copy` | Snaps to preceding IDR keyframe and corrupts/freezes mid-GOP P/B frames. | Put `-ss` before `-i` and re-encode (`-c:v libx264 -crf 18`) for frame-accurate cuts. |
| Assuming 16-bpc white is `65535` | After Effects `PF_Pixel16` defines pure white as **`32768`** (`0x8000`). | Scale 16-bpc AE values by `32768.0`, or normalize internal Python math to `float32` `[0, 1]`. |
| `xfade=transition=hwindslice` / `vwindslice` | Non-existent in upstream `libavfilter/vf_xfade.c`; crashes FFmpeg. | Use verified `hlwind`, `hrwind`, `vuwind`, `vdwind`, `hlslice`, `hrslice`, `vuslice`, `vdslice`. |
| `win32com.client.Dispatch("AfterEffects.Application")` | AE has NO Windows COM server; throws *Invalid class string*. | Execute `AfterFX.exe -r "C:\abs\script.jsx"` via `subprocess` (or `osascript` on macOS). |
| `thisComp.frameRate` or `thisComp.footage()` in expressions | Neither property/method exists in AE expressions; throws ReferenceError/TypeError. | Use **`1 / thisComp.frameDuration`** and global **`footage("name")`**. |
| `comp.addLayer()` or `CharacterObject` in `.jsx` | Not part of AE DOM (`addLayer` fails; `CharacterObject` doesn't exist). | Use `comp.layers.add(item)` and `textDoc.characterRange(start, end)`. |
| `vidstab` after silence jump-cuts | Smoothing kernel warps ±15 frames around every jump cut splice. | Run `vidstab` per segment before `concat`, or stabilize raw source first. |
| Localized effect names (`"Gaussian Blur"`) in `.jsx` | Fails on Japanese/German/French AE or renamed effects. | Always use canonical `matchName` (`"ADBE Gaussian Blur 2"`, `"ADBE Lumetri"`). |

---

## 11. Autonomous Project Diagnostics & Parameter Tuning Rules

When executing `auto` mode or translating a user prompt into a pipeline, map `scripts/project_analyzer.py` diagnostics (`MediaMetadata`, `AudioProfile`, `VisualProfile`, `EditPlan`) deterministically to pipeline parameters instead of guessing static defaults:

### 11.1 Video Stream & Timing Diagnostics

| Measured Signal | Threshold / Condition | Autonomous Action |
| :--- | :--- | :--- |
| **VFR Detected** (`r_frame_rate != avg_frame_rate`) | Ratio difference $> 1\%$ or jittered packet PTS | Pass `--cfr` to `silence_remover.py` (normalizes via `-fps_mode cfr` before cutting) |
| **NTSC Fractional FPS** (`30000/1001`, `24000/1001`, `60000/1001`) | Denominator `== 1001` | Keep exact `Fraction` everywhere; never round to `29.97` / `23.976` |
| **Low-Light Underexposure** | Mean luma $< 0.28$ and 95th pct $< 0.72$ | Prepend `exposure(exposure_ev=+0.4..+0.8)` + `lumetri_color(shadows=+25)` |
| **Blown Highlights** | 95th pct $> 0.96$ and mean luma $> 0.65$ | Apply `lumetri_color(highlights=-25, whites=-15)` before LUT |
| **Flat Log / Low Contrast** | `(p95 - p05) < 0.35` | Apply S-curve `curves()` or `lumetri_color(contrast=+22, saturation=115)` |
| **RGB Color Cast** | `max(\|R - G\|, \|G - B\|, \|R - B\|) > 0.08` | Apply `auto_levels(mode="auto_color", blend=0.5)` or inverse `color_balance()` |
| **Soft Focus / Motion Softness** | Laplacian variance $< 80.0$ | Append subtle `unsharp_mask(amount=0.65, radius=1.5, threshold=4)` |
| **Aspect Ratio Mismatch** | Source `16:9` -> Target `9:16` (`tiktok_reels`) | Use `batch_renderer.py --scale-mode fill` (center-crop) or blurred-pillarbox background + clamp overlays to `900×1400` safe zone |

### 11.2 Audio Diagnostics & Silence Engine Selection

| Measured Audio Metric | Threshold / Condition | Autonomous Action |
| :--- | :--- | :--- |
| **Clean Studio Floor** | `noise_floor_db < -48.0 dBFS` | `engine="ffmpeg"` or `"librosa"`, `threshold_db = -45.0`, `pad_before=0.10`, `pad_after=0.20` |
| **Home Office / HVAC Rumble** | `-48.0 <= noise_floor_db < -34.0 dBFS` | Prepend `highpass=f=85:p=2`, use `engine="librosa"` (STFT vocal band `250–4000 Hz`) with `--auto-threshold` |
| **Noisy Room / Background Music** | `noise_floor_db >= -34.0 dBFS` or low SNR | Prefer `engine="silero"` (ML VAD ignores music/fans); fallback to `highpass` + adaptive STFT |
| **Quiet Speech / Unmastered Mic** | `integrated_lufs < -24.0 LUFS` | Normalize speech to `-16.0 LUFS` (`TP=-1.5`) via `audio_engine.py` *before* final mix |
| **Hot / Near-Clipping Audio** | `true_peak_dbtp > -0.5 dBTP` | Apply `compressor(threshold=-14, ratio=4)` + `loudnorm(I=-16, TP=-1.5)` |
| **Dead-Air Heavy Recording** | `recoverable_silence_pct > 25%` | Enable `mode="cut"` (talking head) or `mode="speedup"` at `5x–6x` (screen share / coding demo) |
| **Single-Channel / Phase-Offset Mic** | Channel energy skew $> 12\text{ dB}$ | Downmix via channel-wise max/RMS power; pan active channel to mono/center |

### 11.3 Effects Stack Ordering Validation Rules

Always enforce this deterministic filter order when assembling an `EditPlan` or `EffectsPipeline`:
1. **Temporal Cuts First:** `SilenceRemover` runs before stabilization, tracking, and time-locked overlays.
2. **Spatial Cleanup Second:** `vidstab` (per segment) and `Keylight` chroma key run on **ungraded** pixels (before creative grades/LUTs distort green/blue screen hues or clip luma mattes).
3. **Primary Color & White Balance Third:** `exposure` -> `lumetri_color` (temp/tint, highlights/shadows, contrast, vibrance) -> `curves` -> `vignette` (applied *before* the creative LUT!).
4. **Creative LUT & Stylization Fourth:** `apply_cube_lut` -> HDR 32-bit `glow` -> `chromatic_aberration`.
5. **Optical Film Grain Last:** `film_grain` goes above composite elements and typography so digital layers and footage share one cohesive noise floor.
6. **Graphics & Audio Mix Final:** Overlay motion graphics within verified safe zones, sidechain-duck music under dialogue (`amix normalize=0`), normalize to target LUFS, and encode with `yuv420p` + `+faststart`.

---

## 12. Canonical AE `matchName` Registry & `.jsx` Automation Templates

When generating Mode B ExtendScript via [`scripts/extendscript_generator.py`](scripts/extendscript_generator.py) or directly, ALWAYS use immutable `matchName` strings and ES3 syntax (`var`, `function () {}`, no `let`/`const`/arrow functions in `.jsx` scripts so both legacy and modern AE runtimes execute cleanly!).

### 12.1 Verified Effect & Parameter `matchName` Table

| Category | Display Name | Canonical Effect `matchName` | Verified Parameter `matchName`s / Notes |
| :--- | :--- | :--- | :--- |
| **Color** | Lumetri Color | `"ADBE Lumetri"` | Full Lumetri pipeline; apply LUTs/creative grades |
| **Color** | Levels | `"ADBE Pro Levels2"` | Input/Output Black/White & Gamma |
| **Color** | Curves | `"ADBE CurvesCustom"` | Channel & Master spline LUT |
| **Color** | Hue/Saturation | `"ADBE HUE SATURATION"` | Master/Range H/S/L & Colorize |
| **Color** | Color Balance | `"ADBE Color Balance 2"` | Shadows/Midtones/Highlights RGB + Preserve Luma |
| **Color** | Brightness & Contrast | `"ADBE Brightness & Contrast 2"` | `"-0001"` Brightness, `"-0002"` Contrast |
| **Color** | Exposure | `"ADBE Exposure2"` | Linear EV stop exposure + offset + gamma |
| **Color** | Photo Filter | `"ADBE Photo Filter"` | Color tint + density + preserve luma |
| **Color** | Tint | `"ADBE Tint"` | `"-0001"` Map Black To `[r,g,b,a]`, `"-0002"` Map White To, `"-0003"` Amount (`%`) |
| **Blur** | Gaussian Blur | `"ADBE Gaussian Blur 2"` | `"-0001"` Blurriness, `"-0002"` Dimensions, `"-0003"` Repeat Edge Pixels (`1`/`0`) |
| **Blur** | Directional Blur | `"ADBE Motion Blur"` | Angle + Blur Length |
| **Blur** | Radial Blur | `"ADBE Radial Blur"` | Amount + Center + Spin/Zoom |
| **Blur** | Unsharp Mask | `"ADBE Unsharp Mask2"` | Amount + Radius + Threshold |
| **Stylize** | Glow | `"ADBE Glo2"` | `"-0001"` Based On, `"-0002"` Threshold, `"-0003"` Radius, `"-0004"` Intensity |
| **Stylize** | Mosaic | `"ADBE Mosaic"` | `"-0001"` Horizontal Blocks, `"-0002"` Vertical Blocks, `"-0003"` Sharp Colors |
| **Stylize** | Posterize | `"ADBE Posterize"` | `"-0001"` Level |
| **Stylize** | Find Edges / Threshold | `"ADBE Find Edges"` / `"ADBE Threshold2"` | Edge magnitude / binary luma threshold |
| **Perspective** | Drop Shadow | `"ADBE Drop Shadow"` | `"-0001"` Color, `"-0002"` Opacity, `"-0003"` Direction, `"-0004"` Distance, `"-0005"` Softness |
| **Keying** | Keylight (1.2) | `"Keylight 906"` | Screen Colour, Screen Gain, Screen Balance, Despill Bias |
| **Keying** | Color Key / Luma Key | `"ADBE Color Key"` / `"ADBE Luma Key"` | Tolerance / Threshold + Edge Thin/Feather |
| **Matte** | Simple Choker | `"ADBE Simple Choker"` | Choke Matte edge expand/contract |
| **Generate** | Fill | `"ADBE Fill"` | `"-0002"` Color `[r,g,b,a]`, `"-0006"` Opacity |
| **Generate** | Gradient Ramp / Grid / Fractal Noise | `"ADBE Ramp"` / `"ADBE Grid"` / `"ADBE Fractal Noise"` | Procedural backgrounds & luma matte textures |
| **Controls** | Slider Control | `"ADBE Slider Control"` | `"-0001"` (`"Slider"`) |
| **Controls** | Angle / Color / Point / Checkbox | `"ADBE Angle Control"`, `"ADBE Color Control"`, `"ADBE Point Control"`, `"ADBE Checkbox Control"` | Suffix `"-0001"` for value leaf (`"Angle"`, `"Color"`, `"Point"`, `"Checkbox"`) |
| **Controls** | Layer / Dropdown Control | `"ADBE Layer Control"` / `"ADBE Dropdown Control"` | `"Layer"` / `"Menu"` |

### 12.2 Structural, Shape, Text & 3D `matchName`s

- **Transforms (`"ADBE Transform Group"`):** `"ADBE Anchor Point"`, `"ADBE Position"` (separated: `"_0"`, `"_1"`, `"_2"`), `"ADBE Scale"`, `"ADBE Orientation"`, `"ADBE Rotate X"`, `"ADBE Rotate Y"`, `"ADBE Rotate Z"`, `"ADBE Opacity"`.
- **Groups:** `"ADBE Effect Parade"`, `"ADBE Mask Parade"`, `"ADBE Camera Options Group"`, `"ADBE Light Options Group"`, `"ADBE Material Options Group"`, `"ADBE Time Remapping"`.
- **Text (`"ADBE Text Properties"`):** `"ADBE Text Document"`, `"ADBE Text Path Options"`, `"ADBE Text More Options"`, `"ADBE Text Animators"`, `"ADBE Text Animator"`, `"ADBE Text Selectors"`, `"ADBE Text Selector"` (Range), `"ADBE Text Wiggly Selector"`, `"ADBE Text Expressible Selector"`, `"ADBE Text Animator Properties"`.
- **Shapes (`"ADBE Root Vectors Group"`):** `"ADBE Vector Group"`, `"ADBE Vectors Group"`, `"ADBE Vector Shape - Rect"`, `"ADBE Vector Shape - Ellipse"`, `"ADBE Vector Shape - Star"`, `"ADBE Vector Shape - Group"` (Bezier), `"ADBE Vector Graphic - Fill"`, `"ADBE Vector Graphic - Stroke"`, `"ADBE Vector Graphic - G-Fill"`, `"ADBE Vector Graphic - G-Stroke"`, `"ADBE Vector Filter - Trim"`, `"ADBE Vector Filter - Merge"`, `"ADBE Vector Filter - Repeater"`, `"ADBE Vector Filter - Offset"`, `"ADBE Vector Filter - RC"`, `"ADBE Vector Filter - PB"`.

### 12.3 Ready-to-Run `.jsx` Automation Pattern & `ExtendScriptGenerator` CLI

```javascript
// Verified ES3 ExtendScript pattern: Undo-safe, matchName-only, Bezier KeyframeEase
(function () {
    app.beginUndoGroup("AE-AI Comp + Eased Lower Third");
    try {
        var proj = app.project || app.newProject();
        var comp = proj.items.addComp("Master_1080p", 1920, 1080, 1.0, 10.0, 30.0);
        var bg = comp.layers.addSolid([0.07, 0.09, 0.14], "BG_Plate", 1920, 1080, 1.0, 10.0);

        // Shape backing plate with Roundness
        var card = comp.layers.addShape();
        card.name = "LowerThird_Plate";
        var grp = card.property("ADBE Root Vectors Group").addProperty("ADBE Vector Group");
        var contents = grp.property("ADBE Vectors Group");
        var rect = contents.addProperty("ADBE Vector Shape - Rect");
        rect.property("ADBE Vector Rect Size").setValue([560, 110]);
        rect.property("ADBE Vector Rect Roundness").setValue(16);
        var fill = contents.addProperty("ADBE Vector Graphic - Fill");
        fill.property("ADBE Vector Fill Color").setValue([0.08, 0.12, 0.2, 0.9]);

        // Smooth Bezier Position slide-in (Spatial property -> 1-element KeyframeEase arrays!)
        var pos = card.property("ADBE Transform Group").property("ADBE Position");
        pos.setValuesAtTimes([0.0, 0.6], [[-320, 900], [360, 900]]);
        var eIn = new KeyframeEase(0, 80);
        var eOut = new KeyframeEase(0, 80);
        for (var k = 1; k <= pos.numKeys; k++) {
            pos.setInterpolationTypeAtKey(k, KeyframeInterpolationType.BEZIER);
            pos.setTemporalEaseAtKey(k, [eIn], [eOut]);
        }
        comp.openInViewer();
    } finally {
        app.endUndoGroup();
    }
})();
```

Generate native `.jsx` scripts directly via [`scripts/extendscript_generator.py`](scripts/extendscript_generator.py):
```bash
python scripts/extendscript_generator.py comp comp.json -o build_comp.jsx
python scripts/extendscript_generator.py lower-third --title "JANE DOE" --subtitle "VFX Supervisor" -o l3.jsx
python scripts/extendscript_generator.py effects --effects "lumetri_color,glow,gaussian_blur" --adjustment -o grade.jsx
python scripts/extendscript_generator.py silence-cut raw.mp4 --intervals "[[0.5,4.2],[5.8,12.1]]" -o cut_timeline.jsx
python scripts/extendscript_generator.py aerender-cmd project.aep --comp "Master_1080p" -o out.mov
```

---

## 13. End-to-End Production Workflows (Mode A Autonomous Recipes)

Use these exact verified command chains and Python invocations to execute complete multi-stage post-production autonomously.

### 13.1 Talking-Head YouTube Auto-Edit (1-Shot & Explicit Chain)

```bash
# Single-shot autonomous pipeline:
python scripts/ae_ai_cli.py auto raw_talking_head.mp4 -o youtube_ready.mp4 \
  --goal "remove dead air pauses, apply teal_orange cinematic grade, add lower third, duck background music, normalize to -16 LUFS" \
  --preset teal_orange \
  --lower-third "ALEX RIVERA" \
  --subtitle "AI Systems Engineer" \
  --music ambient_bed.mp3 \
  --export-preset youtube_1080p
```

Explicit step-by-step control when fine-tuning parameters:
```bash
# 1. Inspect project & calibrate noise floor
python scripts/ae_ai_cli.py analyze raw_talking_head.mp4 --json-out plan.json

# 2. Preview silence cuts first, then render frame-accurate cut with crossfades
python scripts/silence_remover.py raw_talking_head.mp4 --preview --auto-threshold --min-silence 0.45 --pad-before 0.12 --pad-after 0.22
python scripts/silence_remover.py raw_talking_head.mp4 -o step1_cut.mp4 --engine auto --auto-threshold --crossfade 0.02

# 3. Color grade + creative .cube LUT + subtle film grain in 32-bit float
python scripts/effects_engine.py -i step1_cut.mp4 -o step2_graded.mp4 --preset teal_orange --lut luts/rec709.cube --lut-intensity 0.75 --gpu

# 4. Overlay animated glassmorphic lower third inside 16:9 safe margin
python scripts/ae_ai_cli.py mograph --type lower_third --title "ALEX RIVERA" --subtitle "AI Systems Engineer" --overlay-on step2_graded.mp4 -o step3_gfx.mp4

# 5. Sidechain-duck background music + EBU R128 loudness norm (-16 LUFS) -> Final YouTube encode
python scripts/ae_ai_cli.py audio step3_gfx.mp4 -o step4_mixed.mp4 --music ambient_bed.mp3 --loudnorm -16
python scripts/batch_renderer.py -i step4_mixed.mp4 -o youtube_ready.mp4 -p youtube_1080p
```

### 13.2 Green Screen Keylight + Despill + Light Wrap VFX Composite

1. **Pre-Conditioning:** Never color-grade or LUT green-screen footage before keying.
2. **Chroma Key + Despill (`effects_engine.py` / FFmpeg):**
   ```bash
   # Python Keylight 1.2 model (YCgCr chroma pre-blur + color-difference matte + luma-preserving despill):
   python scripts/effects_engine.py -i actor_gs.mp4 -o keyed_rgba.mov \
     --effect 'keylight:screen_color=[40,190,30],screen_gain=1.1,balance=0.5,clip_black=0.1,clip_white=0.85,pre_blur=1.5' \
     --effect 'spill_suppressor:strength=0.85'

   # Fast FFmpeg single-pass composite over background plate with Edge Despill + Light Wrap:
   ffmpeg -y -i bg_plate.mp4 -i actor_gs.mp4 -filter_complex "
     [1:v]format=rgba,chromakey=color=0x1EBE28:similarity=0.14:blend=0.08,despill=type=green:mix=0.5:expand=0.2[fg];
     [0:v][fg]overlay=0:0:shortest=1[comp]
   " -map "[comp]" -map "1:a?" -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac keyed_composite.mp4
   ```
3. **Final Match:** Apply a shared subtle `vignette` + `film_grain` on `[comp]` so foreground actor and background plate share identical optical grain.

### 13.3 Vertical `9:16` TikTok / Reels / Shorts Reframe

When repurposing `16:9` horizontal video to `9:16` (`1080×1920`), choose between center-crop (`--scale-mode fill`) or blurred-background pillarbox + safe-zone captions:
```bash
# Option A: Center-fill 9:16 via BatchRenderer
python scripts/batch_renderer.py -i landscape.mp4 -o vertical_fill.mp4 -p tiktok_reels --scale-mode fill

# Option B: Blurred 9:16 background + sharp centered 16:9 foreground + Safe-Zone CTA
ffmpeg -y -i landscape.mp4 -filter_complex "
  [0:v]split=2[bg_src][fg_src];
  [bg_src]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=28:steps=3,eq=brightness=-0.12[bg];
  [fg_src]scale=1080:-2[fg];
  [bg][fg]overlay=(W-w)/2:(H-h)/2[outv]
" -map "[outv]" -map "0:a?" -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart vertical_blurbox.mp4
```
*Safe Zone Verification:* Place all overlaid titles/subtitles inside `x ∈ [90, 990]` and `y ∈ [269, 1245]` (`>= 675 px` clear at bottom for TikTok/Reels/Shorts UI!).

### 13.4 Headless Blender 3D Extruded Titles + ProRes 4444 Alpha Overlay

When a task demands true 3D raytraced shadows, bevel extrusions, or PBR reflections beyond AE's Classic 2.5D planes:
1. Author a minimal `bpy` script rendering transparent RGBA (`scene.render.film_transparent = True`, `BLENDER_EEVEE_NEXT` / `CYCLES`) to a PNG sequence or `prores_4444` (`yuva444p10le`).
2. Execute headlessly: `blender -b -P render_3d_title.py`.
3. Composite onto base footage in FFmpeg (`[0:v][1:v]overlay=0:0:shortest=1`) or `motion_graphics.py`.

---

## 14. Production AE Expressions Cookbook (25 Ready-to-Use Recipes)

Every expression below is verified for both AE's Modern JavaScript (`"javascript-1.0"`) and Legacy ExtendScript (`"extendscript"`) engines and compatible with [`scripts/ae_expression_runner.py`](scripts/ae_expression_runner.py).

### 14.1 Loops, Time & Procedural Motion (1–10)

```javascript
// 1. Cycle Loop (repeats first-to-last keyframe seamlessly)
loopOut("cycle");

// 2. Ping-Pong Loop (forward then backward infinitely)
loopOut("pingpong");

// 3. Cumulative Offset Loop (progressive walking/marching)
loopOut("offset");

// 4. Momentum Continue (keeps outgoing velocity after last keyframe)
loopOut("continue");

// 5. Stop-Motion Quantization (12 fps stepped feel)
posterizeTime(12);
value;

// 6. Constant Linear Rotation (90 deg/sec)
value + time * 90;

// 7. Wiggle X-Axis Only (lock Y)
var w = wiggle(4, 60);
[w[0], value[1]];

// 8. Uniform Scale Wiggle (prevents squash/stretch distortion)
var w = wiggle(3, 20);
[w[0], w[0]];

// 9. Slider-Driven Wiggle Amplitude (zero phase glitches when keyframing)
var amp = effect("Amplitude")("Slider");
add(value, mul(sub(wiggle(4, 1), value), amp));

// 10. Deterministic Per-Layer Random Offset (constant across all frames)
seedRandom(index, true);
add(value, [random(-200, 200), random(-100, 100)]);
```

### 14.2 Physics, Bounce & Rigging (11–18)

```javascript
// 11. Inertial Overshoot Bounce (works on Position, Scale, Rotation)
var n = 0;
if (numKeys > 0) {
    n = nearestKey(time).index;
    if (key(n).time > time) n--;
}
var t = (n === 0) ? 0 : time - key(n).time;
if (n > 0 && t < 1.5) {
    var v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
    var amp = 0.05, freq = 3.0, decay = 4.5;
    add(value, mul(v, amp * Math.sin(freq * t * 2 * Math.PI) / Math.exp(decay * t)));
} else {
    value;
}

// 12. Damped Pendulum Swing (Rotation)
var amp = 45, freq = 1.2, decay = 0.4;
amp * Math.sin(freq * time * 2 * Math.PI) / Math.exp(decay * time);

// 13. Follow-the-Leader Delayed Trail (stack layers above/below)
var delay = 3 * thisComp.frameDuration;
thisComp.layer(index - 1).transform.position.valueAtTime(time - delay);

// 14. Scale-Compensated Child (stays visually 100% when parent scales)
if (hasParent) {
    var ps = parent.transform.scale;
    [value[0] * 100 / ps[0], value[1] * 100 / ps[1]];
} else {
    value;
}

// 15. Upright Child Under Rotating Parent
hasParent ? (value - parent.transform.rotation) : value;

// 16. 2D Auto-Aim Rotation Toward Target Layer
var p1 = toWorld(anchorPoint);
var tgt = thisComp.layer("Target");
var p2 = tgt.toWorld(tgt.anchorPoint);
var d = sub(p2, p1);
radiansToDegrees(Math.atan2(d[1], d[0]));

// 17. Pin 2D Effect Point (e.g., Lens Flare) to a 3D Null
var target3D = thisComp.layer("3D_Null");
fromComp(target3D.toComp([0, 0, 0]));

// 18. Auto-Fade In/Out Based on Layer In/Out Points (Opacity)
var fade = 0.4;
if (time < inPoint + fade) ease(time, inPoint, inPoint + fade, 0, 100);
else ease(time, outPoint - fade, outPoint, 100, 0);
```

### 14.3 Responsive Typography, 3D Camera & Audio Reactivity (19–25)

```javascript
// 19. Auto-Resizing Text Backing Box (Rectangle Path > Size & Position)
var r = thisComp.layer("Title_Text").sourceRectAtTime(time, false);
// Size:     [r.width + 64, r.height + 36];
// Position: [r.left + r.width / 2, r.top + r.height / 2];

// 20. Auto-Scale Long Title Within Safe Width (Layer > Scale)
var maxW = 1400;
var r = sourceRectAtTime(time, false);
var s = (r.width > maxW && r.width > 0) ? (maxW / r.width) * 100 : 100;
[s, s];

// 21. Formatted MM:SS Countdown Timer (Text > Source Text)
var totalSec = 90;
var rem = Math.max(0, Math.ceil(totalSec - (time - inPoint)));
var m = Math.floor(rem / 60), s = rem % 60;
(m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s;

// 22. Typewriter With Blinking Cursor (Text > Source Text)
var full = value, cps = 18;
var n = Math.max(0, Math.floor((time - inPoint) * cps));
var cursor = (Math.sin(time * 8) > 0 && n < full.length) ? "|" : "";
full.substr(0, n) + cursor;

// 23. 3D Camera Auto-Aim & Rack Focus Distance
// Orientation: lookAt(transform.position, thisComp.layer("Subject").transform.position);
// Focus Dist:  length(toWorld([0, 0, 0]), thisComp.layer("Subject").toWorld([0, 0, 0]));

// 24. Hide 3D Layer Backface When Turned Away from Camera (Opacity)
var camVec = sub(thisComp.activeCamera.toWorld([0, 0, 0]), toWorld(anchorPoint));
var norm = toWorldVec([0, 0, -1]);
dot(camVec, norm) > 0 ? 100 : 0;

// 25. Audio-Reactive Scale Punch (from Audio Amplitude Null)
var lvl = thisComp.layer("Audio Amplitude").effect("Both Channels")("Slider");
var s = ease(lvl, 12, 34, 100, 128);
[s, s];
```

---

## 15. Audio DSP CLI & Free Open-Source Engine Routing Reference

When executing audio post-production or advanced 3D/node VFX workflows independently of `ae_ai_cli.py`, route directly to [`scripts/audio_engine.py`](scripts/audio_engine.py) or headless open-source engines (`blender`, `NatronRenderer`, `vspipe`).

### 15.1 `scripts/audio_engine.py` Subcommand Reference (`AudioProcessor`)

| Subcommand | Exact Verified Flags | Purpose & Backend Options |
| :--- | :--- | :--- |
| **`extract`** | `input -o out.wav [--sr 48000] [--channels 1\|2]` | Extracts uncompressed audio fast via `ffmpeg -vn` (skips video decoding) |
| **`measure`** | `input` | Measures EBU R128 integrated LUFS, LRA, True Peak dBTP, and RMS dBFS |
| **`normalize`** | `input -o out [--lufs -16.0] [--tp -1.5] [--single-pass]` | Two-pass (or single-pass) EBU R128 broadcast loudness normalization |
| **`eq`** | `input -o out --band freq:gain_db:q[:type] [--backend auto\|ffmpeg\|scipy]` | RBJ 2nd-order biquads (`peak`, `notch`, `lowshelf`, `highshelf`); `--band` repeatable |
| **`bass-treble`** | `input -o out [--bass 0.0] [--treble 0.0] [--backend auto\|ffmpeg\|scipy]` | Fixed-cutoff shelving filters mirroring AE Bass & Treble |
| **`filter`** | `input -o out --type highpass\|lowpass\|bandpass [--cutoff 100.0] [--high-cutoff] [--wet 1.0]` | 2nd-order Butterworth (`scipy.signal.sosfilt` / FFmpeg `highpass`/`lowpass`) |
| **`compress`** | `input -o out [--threshold -18.0] [--ratio 4.0] [--attack 10.0] [--release 150.0] [--makeup 0.0]` | Dynamic range compressor for dialogue punch & peak control |
| **`delay`** | `input -o out [--delay-ms 250.0] [--feedback 0.4] [--wet 0.5] [--dry 0.8]` | Circular feedback delay buffer / FFmpeg `aecho` |
| **`reverb`** | `input -o out [--decay 1.2] [--pre-delay 20.0] [--damping 0.4] [--wet 0.3] [--ir room.wav]` | Schroeder algorithmic FDN reverb or true IR convolution (`afir` / `fftconvolve`) |
| **`duck`** | `voice music -o out [--music-db -6.0] [--ratio 6.0] [--no-normalize]` | Sidechain-compresses music bed under speech (`sidechaincompress` + `amix normalize=0`) |
| **`keyframes`** | `input [--fps 30.0] [-o keys.json] [--smooth 1] [--mode rms\|peak]` | Emulates AE "Convert Audio to Keyframes" (`Left`/`Right`/`Both` normalized `0–100`) |

#### Common Audio Post Chain (Dialogue Polish + Music Ducking)
```bash
# 1. Strip HVAC/wind rumble (<85 Hz) + boost vocal presence (+3 dB @ 3.2 kHz)
python scripts/audio_engine.py filter voice.mp4 -o voice_hp.wav --type highpass --cutoff 85
python scripts/audio_engine.py eq voice_hp.wav -o voice_eq.wav --band 3200:3.0:1.4:peak --band 180:-2.5:1.2:peak

# 2. Compress vocal peaks, duck background music bed, and normalize to -16 LUFS
python scripts/audio_engine.py compress voice_eq.wav -o voice_comp.wav --threshold -18 --ratio 3.5 --makeup 2.0
python scripts/audio_engine.py duck voice_comp.wav bg_music.mp3 -o final_audio.wav --music-db -14.0 --ratio 6.0

# 3. Extract beat/energy keyframes for visual reactivity
python scripts/audio_engine.py keyframes bg_music.mp3 --fps 30 -o audio_keys.json --smooth 3
```

### 15.2 Blender (`bpy`), Natron (OpenFX) & VapourSynth Headless Routing

When a user requires capabilities beyond 2D/2.5D Python compositing, generate and run headless scripts for these free engines:

1. **Blender (`blender -b -P scene.py`) — True 3D Text, Camera, Lights & GPU Compositor:**
   - Replaces AE Cinema 4D Renderer (`CINEWARE`) and `Advanced 3D` PBR scenes.
   - Set `scene.render.film_transparent = True` and `scene.render.engine = "BLENDER_EEVEE_NEXT"` (fallback `"BLENDER_EEVEE"`) to render 3D extruded typography, soft shadows, and depth-of-field overlays with alpha.
   - Compositor equivalents: `CompositorNodeKeying` (Keylight + despill), `CompositorNodeGlare` (`glare_type = "FOG_GLOW"` for 32-bit HDR Glow), `CompositorNodeColorBalance` (`LIFT_GAMMA_GAIN` for Lumetri Wheels), `CompositorNodeBlur`, `CompositorNodeAlphaOver`.
2. **Natron (`NatronRenderer -t comp.py`) — 32-Bit Linear Node DAG + OpenFX + OCIO:**
   - Replaces AE pre-comp branching for complex multi-pass VFX and OpenEXR compositing (`Cache.cpp` RoD/RoI tile engine).
   - Standard OFX Node IDs: `"fr.inria.openfx.ReadOIIO"`, `"net.sf.openfx.ChromaKeyerPlugin"`, `"net.sf.openfx.GradePlugin"`, `"net.sf.openfx.TransformPlugin"`, `"net.sf.openfx.MergePlugin"` (`"over"`, `"multiply"`, `"screen"`, `"plus"`), `"fr.inria.openfx.WriteFFmpeg"`.
3. **VapourSynth (`vspipe -c y4m script.vpy - | ffmpeg -i - ...`) — Multithreaded Restoration & AI Upscaling:**
   - Zero-copy planar `VSFrame` DAG (`core.resize.Lanczos`, `core.std.ModifyFrame`, `vs-bm3d` temporal denoise, `vs-rife` optical-flow frame interpolation for `Timewarp Pixel Motion`).
   - Video-only pipeline: always pass original/processed audio separately into the receiving `ffmpeg` mux step (`-map 0:v -map 1:a -c:a copy`).

### 15.3 Open-Source Throughput & Memory Routing Profile (1080p @ 30fps)

| Engine | Typical Throughput | Memory Model | Best Task Allocation |
| :--- | :--- | :--- | :--- |
| **FFmpeg (`libavfilter`)** | **60–300+ fps** (`400+` NVENC) | Streaming `AVFrame` ring | Cuts, `xfade`, `lut3d`, `loudnorm`, `sidechaincompress`, final encode |
| **VapourSynth (`vspipe`)** | **80–250 fps** | Pooled planar `VSFrame` | Heavy denoise (`BM3D`), optical-flow `RIFE`, 16-bit scaling |
| **OpenCV (`cv2` / `UMat`)** | **40–180 fps** (`120+` OpenCL) | Contiguous `cv::Mat` / `UMat` | Tracking (LK/Homography), custom float32 VFX (`effects_engine.py`) |
| **Pillow (`PIL`)** | **100–400 fps** (per frame) | C `ImagingMemoryInstance` | Crisp typography, rounded cards, vector HUDs (`motion_graphics.py`) |
| **Blender (`bpy`)** | **20–90 fps** (GPU Compositor) | Texture / tile `depsgraph` | Extruded 3D logos, PBR lighting, 3D camera projections |
| **Natron (`NatronRenderer`)** | **15–60 fps** (32-bit float tiles) | Hash-cached tile disk/RAM | Multi-branch 32-bit EXR VFX, rotoscoping (`Roto`), OFX plugins |
| **Librosa / Pydub / NumPy** | **100×–500× real-time** | PCM `float32` / chunk bytes | Silence detection, beat tracking, STFT vocal-band analysis |
| **MoviePy (v1/v2)** | **10–40 fps** | RGB pipe + Python GIL | Rapid Python compositing fallback (avoid for 1-hr+ raw encodes) |

---

## 16. `.aep`, `.aepx` & `.mogrt` File Format Internals

When inspecting or patching existing After Effects templates offline (even on Linux servers without AE installed):

### 16.1 Binary `.aep` (`RIFX` / `Egg!`) & XML `.aepx` Structures

- **Binary `.aep`:** Big-endian **RIFX** container (`0x00: "RIFX"`, `0x04: uint32 BE size`, `0x08: "Egg!"`) holding recursive `[4-byte Tag][4-byte BE Size][Payload]` chunks:
  - Container `LIST` types: `Fold` (Project Bin), `Item` (Footage/Comp/Folder wrapper), `Comp` (Dimensions, PAR, FPS, Duration, Work Area), `Layr` (In/Out, Start, Stretch, Parent, Switches, Effects, Masks).
  - Leaf atoms: `nhed` (Header), `btdk` (Binary Data Dictionary), `cdat` (Config/Keyframe data), **`utf8`** (Unicode names, file paths, expressions, marker text).
  - Offline inspection/patching tools: `py-aep` (Python RIFX parser) or saving via AE as XML `.aepx`.
- **XML `.aepx`:** Plain-text UTF-8 XML (`<AfterEffectsProject>`) exposing readable layer names, font names, file paths, and expression strings directly for `xml.etree.ElementTree` / Git diffs, while encoding complex Bezier handles and plugin state as hex **`bdata`** blobs.

### 16.2 Motion Graphics Template (`.mogrt`) ZIP Internals

A `.mogrt` file is a standard ZIP archive containing:
- `definition.json` — Template UUID, `clientControls` UI schema (`text`, `slider`, `checkbox`, `color`, `dropdown`, `point`, `media`), grouping, and `sourceInfo` bindings.
- `project.aegraphic` — Stripped binary After Effects project payload.
- `thumb.png` — Poster frame preview thumbnail (plus optional `Fonts/` and `Assets/`).
- **Template Authoring Rule:** Consolidate all exposed controls onto a single `CTRL` Null layer at the top of the master composition, wrap intro/outro keyframes inside **Responsive Design — Time Protected Regions** (`0–0.8s`, `end-0.8s–end`), and test `Essential Properties` overrides before exporting.

---

## 17. Autonomous Decision-Making & Self-Healing Protocol (Failure Recovery Matrix)

When executing video or audio pipelines autonomously, the AI must diagnose failures without human intervention using this deterministic self-healing matrix:

| Failure / Error Condition | Root Cause Diagnostic | Autonomous Recovery Action |
| :--- | :--- | :--- |
| **`ffmpeg: Filter not found`** | Local FFmpeg build lacks specific non-free or external filter library (e.g., `libvmaf`, `rubberband`, `frei0r`) | Fallback immediately to standard filter equivalents (e.g. `rubberband` -> `atempo`, `sofalizer` -> `stereotools`, or route to `scripts/effects_engine.py` Python/NumPy pipeline). |
| **`CUDA / NVENC Out of Memory (OOM)`** | 4K/8K frame buffers exceed GPU VRAM during multi-layer compositing or batch renders | Catch `RuntimeError`/GPU error; switch flags to CPU: `-c:v libx264 -preset medium -crf 18 -threads 0`. For Python, process frame slices in chunks of 32 frames with explicit `gc.collect()`. |
| **`Font missing / Glyph tofu (□)`** | Requested font family (`Montserrat-Bold`, `Helvetica Neue`) not installed on host OS | Query system fonts via `matplotlib.font_manager.findfont` or `fc-list`. Fallback to standard cross-platform fallbacks: Windows (`Arial.ttf` / `segoeui.ttf`), macOS (`Helvetica.ttc`), Linux (`DejaVuSans.ttf` / `FreeSans.ttf`). |
| **`Audio / Video Desynchronization`** | Variable Frame Rate (VFR) in mobile/screen recordings or naive audio cutting | Run `project_analyzer.py` / `ffprobe` to check `is_vfr`. If VFR: transcode input to Constant Frame Rate (CFR) first (`ffmpeg -i in.mp4 -vsync cfr -r 30 cfr_temp.mp4`). Never use `-af silenceremove` on video; use `silence_remover.py` frame-aligned cut lists. |
| **`Corrupt / Missing Keyframe at Cut Point`** | Cutting long-GOP streams without re-encoding causes frozen first frames or macroblocking | Always decode and re-encode around cut boundaries or smart-render GOPs. Ensure cut points snap to exact video frame intervals using `Fraction(frame_index, fps)`. |
| **`aerender hanging / modal dialog freeze`** | AE waiting for missing font dialog, plugin license alert, or modal prompt | Execute `aerender` with `-close` parameter. Set environment variable `AE_DISABLE_ALERTS=1`. If process does not exit within timeout, kill PID, log the missing asset, and execute via Mode A (`ae_ai_cli.py auto` Python/FFmpeg). |
| **`ExtendScript COM Dispatch Error`** | Script attempted `win32com.client.Dispatch("AfterEffects.Application")` on Windows (non-existent COM server) | Switch immediately to CLI invocation: `subprocess.run(["C:\\Program Files\\Adobe\\Adobe After Effects <ver>\\Support Files\\AfterFX.exe", "-r", script_path])`. |
| **`16-bpc Color Value Blowout / Inversion`** | Assuming 16-bit integer max is `65535` instead of AE's internal `32768` (`0x8000`) | Scale all 16-bit channel maths by `32768.0` for full white. In 32-bit linear float, preserve unclamped HDR values (> 1.0) and apply tone-mapping only at the final export stage. |

---

## 18. Self-Verification & Quality Assurance Checklist

Before marking any autonomous video, audio, or motion graphics task complete, execute this QA validation checklist:

1. **Duration & Frame Count Match:**
   - Verify `output_duration == expected_duration` within $\pm 1$ frame tolerance ($\le 1 / \text{fps}$ seconds).
   - Confirm audio stream duration matches video stream duration (`abs(audio_len - video_len) < 0.05s`) to prevent player hang or looping artifacts.
2. **Audio Loudness & Dynamics Compliance:**
   - Measure via `python scripts/audio_engine.py measure <output>`:
     - Streaming / YouTube / Podcasts: $-14.0 \pm 1.0\text{ LUFS}$, True Peak $\le -1.0\text{ dBTP}$.
     - Broadcast / TV: $-24.0 \pm 1.0\text{ LUFS}$ (EBU R128), True Peak $\le -1.0\text{ dBTP}$.
     - Social / Mobile Shorts: $-16.0 \pm 1.0\text{ LUFS}$, True Peak $\le -1.5\text{ dBTP}$.
   - Confirm zero clipped samples and clean J/L-cut audio crossfades at all edit points ($15\text{–}30\text{ ms}$).
3. **Visual Quality & Alpha Integrity:**
   - Check pixel aspect ratio (`SAR 1:1` for digital web).
   - Check color range and transfer characteristics (`bt709` for SDR HD, `smpte2084`/`bt2020` for HDR).
   - If rendering transparent overlays: verify straight alpha vs premultiplied alpha composition to eliminate dark fringes around text edges.
4. **Platform Delivery Specs:**
   - YouTube / Web: H.264/H.265 High Profile, CRF 17–19, `yuv420p`, `-movflags +faststart` (web-optimized moov atom at file start).
   - TikTok / Reels / Shorts: `1080×1920` (9:16), captions strictly inside verified safe zone ($y \in [269, 1245]$).
   - Broadcast / Archive: ProRes 422 HQ or Avid DNxHR HQX, uncompressed 24-bit 48kHz PCM audio.


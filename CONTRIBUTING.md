# Contributing to `ae-ai-skill`

Thank you for contributing to **ae-ai-skill**! This repository pairs a universal AI skill (`SKILL.md`, prompts, and platform adapters) with a modular Python/FFmpeg/OpenCV execution engine and native After Effects ExtendScript generator.

---

## Development Setup

### 1. Clone and Create a Virtual Environment

```bash
git clone https://github.com/ae-ai-skill/ae-ai-skill.git
cd ae-ai-skill
python -m venv .venv

# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

### 2. Install Package + Dev Dependencies

```bash
pip install -e ".[dev]"
# Optional ML/VAD dependencies (Silero VAD, WebRTC VAD, Whisper)
pip install -e ".[ml]"
```

Ensure **FFmpeg** (`ffmpeg` and `ffprobe`) is installed and available on your `PATH` (or via `imageio-ffmpeg`).

### 3. Verify Syntax and Run Tests

```bash
python -m py_compile scripts/*.py
pytest -v
```

---

## Adding a New After Effects Effect

1. **Implement the open-source algorithm** in [`scripts/effects_engine.py`](scripts/effects_engine.py):
   - Work internally in **32-bit float linear-light (`float32`)** whenever possible so highlights (`> 1.0`) and blurs avoid dark sRGB haloing.
   - Expose both a clean Python method (e.g. inside `ColorCorrection`, `BlurEffects`, `DistortEffects`, `StylizeEffects`, `KeyingEffects`, or `GenerateEffects`) and register it in `EffectsPipeline`.
2. **Map the native AE `matchName`** in [`scripts/extendscript_generator.py`](scripts/extendscript_generator.py):
   - Add the canonical locale-independent `matchName` (verified against After Effects' Scripting DOM, never localized UI display names) to `AE_EFFECT_MATCH_NAMES` and parameter aliases to `AE_EFFECT_PARAM_ALIASES`.
3. **Document the effect** in [`resources/effects-catalog.md`](resources/effects-catalog.md) with parameter ranges, Python equivalent, and verified FFmpeg filter flags.
4. **Add unit tests** in [`tests/test_effects_engine.py`](tests/test_effects_engine.py) using synthetic NumPy test frames.

---

## Adding a New AE Expression Function or Proxy

1. Implement the function or proxy member inside [`scripts/ae_expression_runner.py`](scripts/ae_expression_runner.py) using safe AST/sandboxed evaluation (never raw `eval()` with exposed Python builtins).
2. Match After Effects JavaScript semantics (`1`-based layer/key indices, `thisComp.frameDuration`, deterministic `seedRandom(seed, timeless)`).
3. Document syntax, edge cases, and Python examples in [`resources/expressions-reference.md`](resources/expressions-reference.md).
4. Add unit tests verifying numerical parity over sample timelines (`eval-expr` CLI and unit test assertions).

---

## Adding or Updating an AI Platform Adapter

1. Keep platform prompt files in [`prompts/`](prompts/) and config/integration adapters in [`platform-adapters/`](platform-adapters/).
2. Verify that all referenced CLI commands match [`scripts/ae_ai_cli.py`](scripts/ae_ai_cli.py) (`auto`, `analyze`, `cut-silence`, `effects`, `mograph`, `audio`, `render`, `batch`, `export-jsx`, `eval-expr`).
3. If adding MCP tools, update both `platform-adapters/mcp_server.py` and `platform-adapters/mcp-server.json` and run `python -m py_compile platform-adapters/mcp_server.py`.

---

## Pull Request Guidelines

- Branch from `main` using descriptive names (`feat/keylight-despill`, `fix/silence-vfr-sync`, `docs/ollama-adapter`).
- Follow PEP 8 / Ruff formatting (`line-length = 100`), include type annotations and concise docstrings on public classes/functions.
- Never commit large binary media files (`.mp4`, `.mov`, `.wav`, `.aep`). Generate synthetic frames or tiny audio buffers programmatically inside `tests/`.
- Ensure `python -m py_compile` and `pytest -v` pass with zero errors before opening a PR.

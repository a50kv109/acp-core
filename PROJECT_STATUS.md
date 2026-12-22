# ACP 2.0 Project Status

**Current Stage:** Stage 5.1 — `ACP Math` pilot completed (pending GitHub Sync push verification in user environment).  
**Last Updated:** 2026-12-22

## Component Status

| Component | Path | Version | Status | Notes |
|---|---|---|---|---|
| ACP v1.0.0 Baseline | `src/core/reflex.py`, `tests/test_reflex.py` | `1.0.0` | **FROZEN / UNCHANGED** | Preserved as historical checkpoint (3/3 tests passing) |
| Stage 4 — ACP Core | `acp-core/` | core `2.0.0` / contract `2.0.0` | **ACCEPTED** | Zero third-party deps; 20/20 tests passing |
| Stage 5.1 — ACP Math | `acp-math/` | block `1.0.0` | **IMPLEMENTED & VERIFIED** | `triangle.heron_area`, Kahan stability fix, 17 golden vectors |
| ACP Engineering | — | — | **NOT IMPLEMENTED** | Planned next stage after user approval |
| ACP Creative | — | — | **NOT IMPLEMENTED** | Planned future domain |
| ACP Robotics | — | — | **NOT IMPLEMENTED** | Planned future domain |
| Composition (`chain` / `aggregate`) | — | — | **NOT IMPLEMENTED** | Deferred; only `StepRecord` data contract exists in `acp-core` |
| Web Showcase (React/Vite) | `src/App.tsx`, `package.json` | `0.0.0` | **ISOLATED / OPTIONAL** | Not a dependency of `acp-core` or `acp-math` |

## Known Limitations

- `pip` / `ensurepip` / `setuptools` are not installed in the AI Studio sandbox container; actual `pip install ./acp-core ./acp-math` must be verified in a clean local virtualenv or CI.
- `.git/` metadata inside the sandbox is incomplete (`HEAD`/`config`/`index` missing), so Git commits/pushes must be executed through the AI Studio **GitHub Sync** panel.
- `python3.10` in the container has a system library error (`XML_SetHashSalt16Bytes`); verification runs on `python3` (`3.11.2`).
- Existing `STATUS.md` reflects the archived `v1.0.0` baseline and is preserved untouched.

## Next Planned Steps

1. User completes GitHub Sync push and reviews Stage 5.1.
2. Verify `pip install ./acp-core ./acp-math` in a clean virtualenv / CI.
3. Upon approval, proceed to `ACP Engineering` (adapting `ReflexEngine` without modifying `acp-core` or `src/core/reflex.py`).

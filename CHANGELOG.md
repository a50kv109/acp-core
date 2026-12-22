# Changelog

## [acp-math 1.0.0] - 2026-12-22
### Added
- Standalone `acp-math` pilot domain package implementing `triangle.heron_area` solely on `acp-core`'s public API (`acp-core>=2.0.0,<3.0.0`).
- Explicit `TriangleConfig` (`degeneracy_eps`, optional `near_degenerate_ratio`) and `TriangleInput` contracts.
- 17 independently derived Golden Vectors in `acp-math/tests/golden_vectors/triangle_heron.json` with automated loader tests (`test_golden_vectors.py`).
- Numerical stability regression tests covering needle triangles, extreme small/large scales, overflow, underflow, `degeneracy_eps` boundaries, and all 5 ACP statuses.

### Fixed
- Replaced naive Heron subtraction with Kahan's sorted-side factored square-root formula and cancellation-safe `min_margin = z - (x - y)` to eliminate precision loss on thin needle triangles (e.g. `(1e5, 1e5, 1e-3)` relative error reduced from `~1.07e-8` to `~1.42e-16`).
- Added explicit `NUMERIC_UNDERFLOW` error handling when a valid triangle's area underflows binary64 to `0.0`.
- Updated `DEFAULT_TRIANGLE_SPEC.golden_vectors_ref` to `tests/golden_vectors/triangle_heron.json`.

## [acp-core 2.0.0] - 2026-12-22
### Added
- Standalone zero-dependency `acp-core` package (`src`-layout, `pyproject.toml`, `README.md`).
- Orthogonal result dimensions (`ExecutionOutcome`, `InputValidity`, `DomainEvaluation`) and neutral summary `Status` derivation.
- Immutable contracts (`BlockKind`, `BlockSpec`, `ToleranceSpec`, `CheckOutcome`, `DiagnosticItem`, `ComputationReport`, `StepRecord`).
- Independent `CORE_VERSION`, `CONTRACT_VERSION`, `block_version`, SemVer parsing, and compatibility checks.
- Controlled `safe_invoke()` boundary with defensive snapshotting, non-finite scanning (including `set`/`frozenset`), validator output type checks, canonical RFC 8259 JSON serialization, and optional `config_fingerprint`.

## [1.0.0] - 2026-07-08
### Added
- Initial canonical repository structure.
- Basic project documentation.
- Standard Engineering State Model.
- Frozen Core Reflex Engine for local state evaluation.
- Standardized Engineering Report Protocol.

## Capabilities
- Fast, low-latency reflexive diagnostics.
- Deterministic and repeatable state-to-decision mapping.
- Zero-memory operation for perfect replayability.

# acp-math

Independent pilot mathematical domain for **ACP 2.0**, implemented solely on top of the public API of `acp-core` without modifying `acp-core` or `ACP v1.0.0`.

## Purpose & Architectural Position

`acp-math` proves that domain-specific computation, numerical tolerances, validation rules, and golden verification vectors can live in an independent package connected to `acp-core` via `BlockSpec`, `ComputationBlock`, `ComputationReport`, `CheckOutcome`, `DiagnosticItem`, `StepRecord`, and `safe_invoke()`.

- **Package:** `acp-math` `1.0.0`
- **Block ID:** `triangle.heron_area`
- **Domain:** `triangle` *(matches the first segment of `BlockSpec.id` required by `acp-core` contract `2.0.0`)*
- **Block version (`block_version`):** `1.0.0`
- **Contract version (`contract_version`):** `2.0.0`
- **Runtime dependencies:** `acp-core>=2.0.0,<3.0.0` (no third-party runtime dependencies)
- **Web dependency:** none (does not depend on React/Vite)

## Implemented Block: `triangle.heron_area`

### Input Contract

Accepts a mapping (`{"a": ..., "b": ..., "c": ...}`) or `TriangleInput(a, b, c)`:

| Field | Type | Constraints | Unit |
|---|---|---|---|
| `a` | `int \| float` | Finite, strictly `> 0`, `bool` rejected | `length` |
| `b` | `int \| float` | Finite, strictly `> 0`, `bool` rejected | `length` |
| `c` | `int \| float` | Finite, strictly `> 0`, `bool` rejected | `length` |

### Configuration (`TriangleConfig`)

Also accepts a mapping or `None` (uses defaults below):

| Parameter | Default | Semantics |
|---|---|---|
| `degeneracy_eps` | `1e-9` | Explicit non-negative finite threshold in **length units** (same unit as `a`, `b`, `c`) |
| `near_degenerate_ratio` | `None` | Optional non-negative finite dimensionless ratio compared against `min_inequality_margin / max(a, b, c)` |

### Formula & Numerical Stability

For valid non-degenerate triangles, perimeter and semiperimeter are:

$$P = a + b + c, \qquad p = \frac{P}{2}$$

Area uses the algebraically equivalent, numerically stable **Kahan form of Heron's formula** with sorted sides $x \ge y \ge z$ and factored square roots:

$$S = \frac{1}{4}\sqrt{x + (y + z)}\,\sqrt{z - (x - y)}\,\sqrt{z + (x - y)}\,\sqrt{x + (y - z)}$$

The minimum inequality margin is computed without catastrophic cancellation as `min_margin = z - (x - y)`. Factored square roots avoid intermediate overflow on large finite sides (e.g., `3e150, 4e150, 5e150`). If arithmetic still overflows (`+inf`) or underflows a valid triangle's area to `0.0`, the block returns `ERROR` (`NUMERIC_OVERFLOW` / `NUMERIC_UNDERFLOW`).

### Status Semantics

| Condition | `execution_outcome` | `input_validity` | `domain_evaluation` | `status` | `payload` |
|---|---|---|---|---|---|
| Missing field, wrong type, `bool`, `NaN`, `±Infinity`, side `<= 0`, invalid config | `COMPLETED` | `INVALID` | `NOT_EVALUATED` | `INVALID_INPUT` | `None` |
| `min_margin < -degeneracy_eps` | `COMPLETED` | `VALID` | `VIOLATION` | `VIOLATION` | `geometry_state="IMPOSSIBLE"`, `perimeter`, `semiperimeter`, `area=None` |
| `-degeneracy_eps <= min_margin <= degeneracy_eps` | `COMPLETED` | `VALID` | `VIOLATION` | `VIOLATION` | `geometry_state="DEGENERATE"`, `perimeter`, `semiperimeter`, `area=None` |
| `min_margin > degeneracy_eps` and `near_degenerate_ratio` exceeded | `COMPLETED` | `VALID` | `DEGRADED` | `DEGRADED` | `geometry_state="VALID"`, `perimeter`, `semiperimeter`, `area` |
| `min_margin > degeneracy_eps` (and ratio ok or disabled) | `COMPLETED` | `VALID` | `VALID` | `VALID` | `geometry_state="VALID"`, `perimeter`, `semiperimeter`, `area` |
| Perimeter/margin/area overflow or valid-triangle area underflow | `FAILED` | `VALID` | `NOT_EVALUATED` | `ERROR` | `None` (`NUMERIC_OVERFLOW` / `NUMERIC_UNDERFLOW`) |

## Usage

```python
from acp_core import safe_invoke
from acp_math import TriangleConfig, TriangleHeronAreaBlock

block = TriangleHeronAreaBlock()
report = safe_invoke(
    block,
    {"a": 3.0, "b": 4.0, "c": 5.0},
    TriangleConfig(degeneracy_eps=1e-9),
)
print(report.to_json())
```

## Golden Vectors & Tests

Golden Vectors are stored in `tests/golden_vectors/triangle_heron.json` (17 independently derived cases using closed-form geometry and 50-digit `Decimal` arithmetic, covering all 5 ACP statuses and numerical boundary/scale cases).

Run from the repository root:

```bash
PYTHONPATH=acp-core/src:acp-math/src python3 -B -m unittest discover -s acp-math/tests -v
```

## Installation

```bash
pip install ./acp-core ./acp-math
```

## Known Limitations

- In this AI Studio container environment, `pip`/`ensurepip`/`setuptools` are not installed, so real `pip install ./acp-core ./acp-math` should be verified in a clean local virtualenv or CI.
- For very small side scales (e.g., `3e-10`), callers must scale `degeneracy_eps` explicitly via `TriangleConfig` (the default `1e-9` is absolute in length units).
- Angles and triangle classification (`equilateral` / `isosceles` / `scalene`) are not part of `triangle.heron_area` `1.0.0`.
- `BlockSpec.domain` is `"triangle"` (matching the `"triangle."` prefix of `triangle.heron_area`).

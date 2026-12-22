# ACP 2.0 Architecture

ACP 2.0 separates a minimal, domain-independent computational core from independent domain modules, while keeping `ACP v1.0.0` preserved as a historical baseline.

```text
+-------------------------------------------------------+
|              Independent Domain Packages              |
|  acp-math (implemented: triangle.heron_area 1.0.0)    |
|  [planned: ACP Engineering, ACP Creative, Robotics]   |
+---------------------------+---------------------------+
                            | depends only on public API
                            v
+-------------------------------------------------------+
|                 acp-core (2.0.0)                      |
|  contract_version = 2.0.0 | zero 3rd-party deps       |
|  - versions.py    (CORE/CONTRACT_VERSION, SemVer)     |
|  - statuses.py    (3 orthogonal dims + 5 Status)      |
|  - validation.py  (finite checks, canonical JSON)     |
|  - models.py      (BlockSpec, ComputationReport, ...) |
|  - invocation.py  (ComputationBlock, safe_invoke)     |
+-------------------------------------------------------+

Preserved Legacy Baseline (untouched):
  src/core/reflex.py (ACP v1.0.0)

Optional / Isolated UI Showcase (no dependency from ACP packages):
  index.html, src/App.tsx, src/components/, src/i18n.ts, package.json
```

## Key Architectural Invariants

1. **Zero domain leakage:** `acp-core` contains no geometry, engineering, music, robotics, or web logic.
2. **Orthogonal result dimensions:** every `ComputationReport` preserves `execution_outcome` (`COMPLETED | FAILED`), `input_validity` (`VALID | INVALID | NOT_CHECKED`), and `domain_evaluation` (`VALID | DEGRADED | VIOLATION | NOT_EVALUATED`), deriving summary `status` (`VALID | DEGRADED | VIOLATION | INVALID_INPUT | ERROR`).
3. **Independent versioning:** `contract_version`, `core_version`, and `block_version` are strict SemVer (`MAJOR.MINOR.PATCH`) values checked via `is_contract_compatible()`.
4. **Domain-owned numerical tolerances:** tolerances such as `degeneracy_eps` live in domain configuration (`TriangleConfig`), never hidden inside `acp-core`.
5. **Deferred features:** `chain()`, `aggregate()`, `ACP Engineering`, `ACP Creative`, and `ACP Robotics` are intentionally not yet implemented.

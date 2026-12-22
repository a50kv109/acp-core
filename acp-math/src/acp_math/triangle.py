"""Geometric computation block: triangle.heron_area (ACP Math pilot domain).

Built solely on the public API of acp-core without modifying the core.
"""
from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from acp_core import (
    CONTRACT_VERSION,
    CORE_VERSION,
    BlockKind,
    BlockSpec,
    CheckOutcome,
    CheckSeverity,
    ComputationReport,
    DiagnosticCategory,
    DiagnosticItem,
    DiagnosticLevel,
    DomainEvaluation,
    ExecutionOutcome,
    InputValidity,
    Status,
    ToleranceSpec,
    derive_status,
    is_finite_number,
    normalize_zero,
)

TRIANGLE_BLOCK_ID = "triangle.heron_area"
TRIANGLE_DOMAIN = "triangle"
TRIANGLE_BLOCK_VERSION = "1.0.0"

_REQUIRED_SIDES = ("a", "b", "c")


@dataclass(frozen=True, slots=True)
class TriangleInput:
    """Typed immutable input holding the three side lengths of a triangle."""

    a: float
    b: float
    c: float


@dataclass(frozen=True, slots=True)
class TriangleConfig:
    """Explicit domain parameters for triangle.heron_area.

    degeneracy_eps is expressed in length units (same unit as sides a, b, c).
    near_degenerate_ratio is an optional dimensionless threshold compared against
    min_inequality_margin / max(a, b, c).
    """

    degeneracy_eps: float = 1e-9
    near_degenerate_ratio: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "degeneracy_eps": float(normalize_zero(self.degeneracy_eps))
            if is_finite_number(self.degeneracy_eps)
            else self.degeneracy_eps,
            "near_degenerate_ratio": (
                float(normalize_zero(self.near_degenerate_ratio))
                if self.near_degenerate_ratio is not None
                and is_finite_number(self.near_degenerate_ratio)
                else self.near_degenerate_ratio
            ),
        }


DEFAULT_TRIANGLE_SPEC = BlockSpec(
    id=TRIANGLE_BLOCK_ID,
    domain=TRIANGLE_DOMAIN,
    block_version=TRIANGLE_BLOCK_VERSION,
    contract_version=CONTRACT_VERSION,
    kind=BlockKind.EVALUATOR,
    deterministic=True,
    stateless=True,
    units={
        "a": "length",
        "b": "length",
        "c": "length",
        "area": "length^2",
        "degeneracy_eps": "length",
        "perimeter": "length",
        "semiperimeter": "length",
    },
    input_schema_ref="schemas/triangle_input.json",
    config_schema_ref="schemas/triangle_config.json",
    output_schema_ref="schemas/triangle_output.json",
    failure_codes=(
        "DEGENERATE_TRIANGLE",
        "INVALID_CONFIG",
        "INVALID_TYPE",
        "MISSING_FIELD",
        "NEAR_DEGENERATE_TRIANGLE",
        "NON_FINITE_INPUT",
        "NON_POSITIVE_SIDE",
        "NUMERIC_OVERFLOW",
        "NUMERIC_UNDERFLOW",
        "TRIANGLE_INEQUALITY_VIOLATED",
    ),
    golden_vectors_ref="tests/golden_vectors/triangle_heron.json",
    numeric_tolerance=ToleranceSpec(abs_tol=1e-9, rel_tol=1e-12),
)


def _extract_sides_and_validate(
    input_data: Any,
) -> tuple[tuple[float, float, float] | None, list[DiagnosticItem]]:
    diags: list[DiagnosticItem] = []

    if isinstance(input_data, TriangleInput):
        raw = {"a": input_data.a, "b": input_data.b, "c": input_data.c}
    elif isinstance(input_data, Mapping):
        raw = input_data
    else:
        return None, [
            DiagnosticItem(
                code="INVALID_TYPE",
                category=DiagnosticCategory.INPUT,
                level=DiagnosticLevel.ERROR,
                field="input",
                message=(
                    f"Expected mapping or TriangleInput, got {type(input_data).__name__}"
                ),
            )
        ]

    values: list[float] = []
    for side in _REQUIRED_SIDES:
        if side not in raw:
            diags.append(
                DiagnosticItem(
                    code="MISSING_FIELD",
                    category=DiagnosticCategory.INPUT,
                    level=DiagnosticLevel.ERROR,
                    field=f"input.{side}",
                    message=f"Required side '{side}' is missing",
                )
            )
            continue

        val = raw[side]
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            diags.append(
                DiagnosticItem(
                    code="INVALID_TYPE",
                    category=DiagnosticCategory.INPUT,
                    level=DiagnosticLevel.ERROR,
                    field=f"input.{side}",
                    message=(
                        f"Side '{side}' must be a finite real number (not bool), "
                        f"got {type(val).__name__}"
                    ),
                )
            )
            continue

        fval = float(val)
        if not math.isfinite(fval):
            diags.append(
                DiagnosticItem(
                    code="NON_FINITE_INPUT",
                    category=DiagnosticCategory.INPUT,
                    level=DiagnosticLevel.ERROR,
                    field=f"input.{side}",
                    message=f"Side '{side}' must be finite, got {val!r}",
                )
            )
            continue

        if fval <= 0.0:
            diags.append(
                DiagnosticItem(
                    code="NON_POSITIVE_SIDE",
                    category=DiagnosticCategory.INPUT,
                    level=DiagnosticLevel.ERROR,
                    field=f"input.{side}",
                    message=f"Side '{side}' must be strictly positive, got {fval}",
                )
            )
            continue

        values.append(float(normalize_zero(fval)))

    if diags:
        return None, diags
    return (values[0], values[1], values[2]), []


def _parse_and_validate_config(
    config: Any,
) -> tuple[TriangleConfig | None, list[DiagnosticItem]]:
    if config is None:
        return TriangleConfig(), []

    if isinstance(config, TriangleConfig):
        eps = config.degeneracy_eps
        near_ratio = config.near_degenerate_ratio
    elif isinstance(config, Mapping):
        eps = config.get("degeneracy_eps", 1e-9)
        near_ratio = config.get("near_degenerate_ratio", None)
    else:
        return None, [
            DiagnosticItem(
                code="INVALID_CONFIG",
                category=DiagnosticCategory.INPUT,
                level=DiagnosticLevel.ERROR,
                field="config",
                message=(
                    f"Expected TriangleConfig, mapping, or None, got {type(config).__name__}"
                ),
            )
        ]

    diags: list[DiagnosticItem] = []
    if not (is_finite_number(eps) and eps >= 0):
        diags.append(
            DiagnosticItem(
                code="INVALID_CONFIG",
                category=DiagnosticCategory.INPUT,
                level=DiagnosticLevel.ERROR,
                field="config.degeneracy_eps",
                message=f"degeneracy_eps must be a finite non-negative number, got {eps!r}",
            )
        )

    if near_ratio is not None and not (is_finite_number(near_ratio) and near_ratio >= 0):
        diags.append(
            DiagnosticItem(
                code="INVALID_CONFIG",
                category=DiagnosticCategory.INPUT,
                level=DiagnosticLevel.ERROR,
                field="config.near_degenerate_ratio",
                message=(
                    "near_degenerate_ratio must be a finite non-negative number or None, "
                    f"got {near_ratio!r}"
                ),
            )
        )

    if diags:
        return None, diags

    return (
        TriangleConfig(
            degeneracy_eps=float(normalize_zero(eps)),
            near_degenerate_ratio=(
                float(normalize_zero(near_ratio)) if near_ratio is not None else None
            ),
        ),
        [],
    )


class TriangleHeronAreaBlock:
    """Deterministic validator/evaluator for triangles using Heron's formula."""

    def __init__(self, spec: BlockSpec | None = None) -> None:
        self._spec = spec if spec is not None else DEFAULT_TRIANGLE_SPEC

    @property
    def spec(self) -> BlockSpec:
        return self._spec

    def validate_input(self, input_data: Any, config: Any) -> tuple[DiagnosticItem, ...]:
        _, input_diags = _extract_sides_and_validate(input_data)
        _, config_diags = _parse_and_validate_config(config)
        return tuple(input_diags + config_diags)

    def compute(self, input_data: Any, config: Any) -> ComputationReport[dict[str, Any]]:
        # 1–2. Re-validate types, finiteness, config, and strict positivity
        # (ensures direct compute() calls obey the same contract as safe_invoke()).
        sides, input_diags = _extract_sides_and_validate(input_data)
        parsed_cfg, config_diags = _parse_and_validate_config(config)
        all_input_diags = input_diags + config_diags
        if all_input_diags or sides is None or parsed_cfg is None:
            return ComputationReport(
                contract_version=CONTRACT_VERSION,
                core_version=CORE_VERSION,
                block_id=self._spec.id,
                block_version=self._spec.block_version,
                execution_outcome=ExecutionOutcome.COMPLETED,
                input_validity=InputValidity.INVALID,
                domain_evaluation=DomainEvaluation.NOT_EVALUATED,
                status=Status.INVALID_INPUT,
                confidence=None,
                payload=None,
                checks=(),
                diagnostics=tuple(all_input_diags),
            )

        a, b, c = sides
        eps = parsed_cfg.degeneracy_eps

        # 3. Check all three triangle inequalities in length units.
        # Compute cancellation-safe minimum margin using sorted sides x >= y >= z.
        z, y, x = sorted((a, b, c))
        raw_ab = (a + b) - c
        raw_bc = (b + c) - a
        raw_ca = (c + a) - b
        min_margin = z - (x - y)

        # 5–6. Perimeter and semiperimeter (checked for numeric overflow).
        perimeter = a + b + c
        semiperimeter = perimeter / 2.0
        if not (
            math.isfinite(raw_ab)
            and math.isfinite(raw_bc)
            and math.isfinite(raw_ca)
            and math.isfinite(min_margin)
            and math.isfinite(perimeter)
            and math.isfinite(semiperimeter)
        ):
            return ComputationReport(
                contract_version=CONTRACT_VERSION,
                core_version=CORE_VERSION,
                block_id=self._spec.id,
                block_version=self._spec.block_version,
                execution_outcome=ExecutionOutcome.FAILED,
                input_validity=InputValidity.VALID,
                domain_evaluation=DomainEvaluation.NOT_EVALUATED,
                status=Status.ERROR,
                confidence=None,
                payload=None,
                checks=(),
                diagnostics=(
                    DiagnosticItem(
                        code="NUMERIC_OVERFLOW",
                        category=DiagnosticCategory.EXECUTION,
                        level=DiagnosticLevel.ERROR,
                        field="input",
                        message="Arithmetic overflow while computing perimeter or inequality margins",
                    ),
                ),
            )

        checks: list[CheckOutcome] = [
            CheckOutcome(
                id="triangle.inequality_ab",
                passed=raw_ab > eps,
                severity=CheckSeverity.VIOLATION,
                observed=raw_ab,
                limit=eps,
                margin=raw_ab - eps,
                unit="length",
            ),
            CheckOutcome(
                id="triangle.inequality_bc",
                passed=raw_bc > eps,
                severity=CheckSeverity.VIOLATION,
                observed=raw_bc,
                limit=eps,
                margin=raw_bc - eps,
                unit="length",
            ),
            CheckOutcome(
                id="triangle.inequality_ca",
                passed=raw_ca > eps,
                severity=CheckSeverity.VIOLATION,
                observed=raw_ca,
                limit=eps,
                margin=raw_ca - eps,
                unit="length",
            ),
        ]

        # 4. Determine geometric state strictly separating VIOLATION from INVALID_INPUT.
        diagnostics: list[DiagnosticItem] = []

        if min_margin < -eps:
            geometry_state = "IMPOSSIBLE"
            domain_eval = DomainEvaluation.VIOLATION
            area: float | None = None
            degenerate = True
            valid_triangle = False
            diagnostics.append(
                DiagnosticItem(
                    code="TRIANGLE_INEQUALITY_VIOLATED",
                    category=DiagnosticCategory.DOMAIN,
                    level=DiagnosticLevel.ERROR,
                    field="input",
                    message=(
                        f"Triangle inequality violated (min_margin={min_margin}, "
                        f"degeneracy_eps={eps})"
                    ),
                )
            )
        elif min_margin <= eps:
            geometry_state = "DEGENERATE"
            domain_eval = DomainEvaluation.VIOLATION
            area = None
            degenerate = True
            valid_triangle = False
            diagnostics.append(
                DiagnosticItem(
                    code="DEGENERATE_TRIANGLE",
                    category=DiagnosticCategory.DOMAIN,
                    level=DiagnosticLevel.ERROR,
                    field="input",
                    message=(
                        f"Triangle is degenerate within degeneracy_eps={eps} "
                        f"(min_margin={min_margin})"
                    ),
                )
            )
        else:
            geometry_state = "VALID"
            degenerate = False
            valid_triangle = True
            # 7. Numerically stable Kahan form of Heron's formula (sorted x >= y >= z):
            #    S = 0.25 * sqrt((x + (y + z)) * (z - (x - y)) * (z + (x - y)) * (x + (y - z)))
            # Factored square roots avoid intermediate overflow on large finite sides
            # and eliminate catastrophic cancellation on needle triangles.
            t1 = x + (y + z)
            t2 = z - (x - y)
            t3 = z + (x - y)
            t4 = x + (y - z)
            if t1 < 0.0:
                t1 = 0.0
            if t2 < 0.0:
                t2 = 0.0
            if t3 < 0.0:
                t3 = 0.0
            if t4 < 0.0:
                t4 = 0.0
            area = (
                0.25
                * math.sqrt(t1)
                * math.sqrt(t2)
                * math.sqrt(t3)
                * math.sqrt(t4)
            )
            if not math.isfinite(area):
                return ComputationReport(
                    contract_version=CONTRACT_VERSION,
                    core_version=CORE_VERSION,
                    block_id=self._spec.id,
                    block_version=self._spec.block_version,
                    execution_outcome=ExecutionOutcome.FAILED,
                    input_validity=InputValidity.VALID,
                    domain_evaluation=DomainEvaluation.NOT_EVALUATED,
                    status=Status.ERROR,
                    confidence=None,
                    payload=None,
                    checks=tuple(checks),
                    diagnostics=(
                        DiagnosticItem(
                            code="NUMERIC_OVERFLOW",
                            category=DiagnosticCategory.EXECUTION,
                            level=DiagnosticLevel.ERROR,
                            field="area",
                            message="Arithmetic overflow while computing Heron area",
                        ),
                    ),
                )
            if area == 0.0:
                return ComputationReport(
                    contract_version=CONTRACT_VERSION,
                    core_version=CORE_VERSION,
                    block_id=self._spec.id,
                    block_version=self._spec.block_version,
                    execution_outcome=ExecutionOutcome.FAILED,
                    input_validity=InputValidity.VALID,
                    domain_evaluation=DomainEvaluation.NOT_EVALUATED,
                    status=Status.ERROR,
                    confidence=None,
                    payload=None,
                    checks=tuple(checks),
                    diagnostics=(
                        DiagnosticItem(
                            code="NUMERIC_UNDERFLOW",
                            category=DiagnosticCategory.EXECUTION,
                            level=DiagnosticLevel.ERROR,
                            field="area",
                            message="Arithmetic underflow to 0.0 while computing area of valid triangle",
                        ),
                    ),
                )
            area = float(normalize_zero(area))

            max_side = max(a, b, c)
            ratio = min_margin / max_side
            if parsed_cfg.near_degenerate_ratio is not None:
                near_ok = ratio > parsed_cfg.near_degenerate_ratio
                checks.append(
                    CheckOutcome(
                        id="triangle.near_degeneracy_ratio",
                        passed=near_ok,
                        severity=CheckSeverity.WARNING,
                        observed=ratio,
                        limit=parsed_cfg.near_degenerate_ratio,
                        margin=ratio - parsed_cfg.near_degenerate_ratio,
                        unit="dimensionless",
                    )
                )
                if not near_ok:
                    domain_eval = DomainEvaluation.DEGRADED
                    diagnostics.append(
                        DiagnosticItem(
                            code="NEAR_DEGENERATE_TRIANGLE",
                            category=DiagnosticCategory.DOMAIN,
                            level=DiagnosticLevel.WARNING,
                            field="input",
                            message=(
                                f"Triangle is valid but near-degenerate "
                                f"(ratio={ratio} <= {parsed_cfg.near_degenerate_ratio})"
                            ),
                        )
                    )
                else:
                    domain_eval = DomainEvaluation.VALID
            else:
                domain_eval = DomainEvaluation.VALID

        status = derive_status(
            ExecutionOutcome.COMPLETED,
            InputValidity.VALID,
            domain_eval,
        )
        return ComputationReport(
            contract_version=CONTRACT_VERSION,
            core_version=CORE_VERSION,
            block_id=self._spec.id,
            block_version=self._spec.block_version,
            execution_outcome=ExecutionOutcome.COMPLETED,
            input_validity=InputValidity.VALID,
            domain_evaluation=domain_eval,
            status=status,
            confidence=None,
            payload={
                "area": area,
                "degenerate": degenerate,
                "geometry_state": geometry_state,
                "min_inequality_margin": float(normalize_zero(min_margin)),
                "perimeter": float(normalize_zero(perimeter)),
                "semiperimeter": float(normalize_zero(semiperimeter)),
                "sides": {"a": a, "b": b, "c": c},
                "valid_triangle": valid_triangle,
            },
            checks=tuple(checks),
            diagnostics=tuple(diagnostics),
        )

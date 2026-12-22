"""Verification tests for ACP Math pilot domain (triangle.heron_area)."""
from __future__ import annotations

import copy
import json
import math
import unittest

from acp_core import (
    CONTRACT_VERSION,
    CORE_VERSION,
    BlockKind,
    DiagnosticCategory,
    DomainEvaluation,
    ExecutionOutcome,
    InputValidity,
    Status,
    StepRecord,
    safe_invoke,
)
from acp_math import (
    TRIANGLE_BLOCK_ID,
    TRIANGLE_BLOCK_VERSION,
    TRIANGLE_DOMAIN,
    TriangleConfig,
    TriangleHeronAreaBlock,
    TriangleInput,
)


class TestTriangleHeronArea(unittest.TestCase):
    def setUp(self) -> None:
        self.block = TriangleHeronAreaBlock()
        self.cfg = TriangleConfig(degeneracy_eps=1e-9)

    def test_equilateral_side_2(self) -> None:
        # Independent formula for equilateral triangle: S = (sqrt(3) / 4) * a^2 = sqrt(3)
        expected_area = math.sqrt(3.0)
        report = safe_invoke(self.block, {"a": 2, "b": 2, "c": 2}, self.cfg)

        self.assertEqual(report.status, Status.VALID)
        self.assertEqual(report.execution_outcome, ExecutionOutcome.COMPLETED)
        self.assertEqual(report.input_validity, InputValidity.VALID)
        self.assertEqual(report.domain_evaluation, DomainEvaluation.VALID)
        self.assertEqual(report.payload["geometry_state"], "VALID")
        self.assertTrue(report.payload["valid_triangle"])
        self.assertFalse(report.payload["degenerate"])
        self.assertAlmostEqual(report.payload["perimeter"], 6.0, places=12)
        self.assertAlmostEqual(report.payload["semiperimeter"], 3.0, places=12)
        self.assertAlmostEqual(report.payload["area"], expected_area, places=12)

    def test_right_triangle_3_4_5(self) -> None:
        # Independent formula: S = 0.5 * 3 * 4 = 6.0
        report = safe_invoke(self.block, {"a": 3.0, "b": 4.0, "c": 5.0}, self.cfg)

        self.assertEqual(report.status, Status.VALID)
        self.assertAlmostEqual(report.payload["perimeter"], 12.0, places=12)
        self.assertAlmostEqual(report.payload["semiperimeter"], 6.0, places=12)
        self.assertAlmostEqual(report.payload["area"], 6.0, places=12)
        self.assertEqual(len(report.checks), 3)
        self.assertTrue(all(chk.passed for chk in report.checks))

    def test_triangle_5_5_6(self) -> None:
        # Independent formula: base=6, height=sqrt(5^2 - 3^2)=4 -> S = 0.5 * 6 * 4 = 12.0
        report = safe_invoke(self.block, TriangleInput(5.0, 5.0, 6.0), self.cfg)

        self.assertEqual(report.status, Status.VALID)
        self.assertAlmostEqual(report.payload["perimeter"], 16.0, places=12)
        self.assertAlmostEqual(report.payload["semiperimeter"], 8.0, places=12)
        self.assertAlmostEqual(report.payload["area"], 12.0, places=12)

    def test_isosceles_triangle(self) -> None:
        # Equal sides = 10, base = 12 -> height = sqrt(10^2 - 6^2) = 8 -> S = 48.0
        report = safe_invoke(self.block, {"a": 10.0, "b": 10.0, "c": 12.0}, self.cfg)

        self.assertEqual(report.status, Status.VALID)
        self.assertAlmostEqual(report.payload["perimeter"], 32.0, places=12)
        self.assertAlmostEqual(report.payload["semiperimeter"], 16.0, places=12)
        self.assertAlmostEqual(report.payload["area"], 48.0, places=12)

    def test_degenerate_1_2_3_is_violation_not_invalid_input(self) -> None:
        report = safe_invoke(self.block, {"a": 1.0, "b": 2.0, "c": 3.0}, self.cfg)

        self.assertEqual(report.execution_outcome, ExecutionOutcome.COMPLETED)
        self.assertEqual(report.input_validity, InputValidity.VALID)
        self.assertEqual(report.domain_evaluation, DomainEvaluation.VIOLATION)
        self.assertEqual(report.status, Status.VIOLATION)
        self.assertIsNotNone(report.payload)
        self.assertEqual(report.payload["geometry_state"], "DEGENERATE")
        self.assertFalse(report.payload["valid_triangle"])
        self.assertTrue(report.payload["degenerate"])
        self.assertAlmostEqual(report.payload["perimeter"], 6.0, places=12)
        self.assertAlmostEqual(report.payload["semiperimeter"], 3.0, places=12)
        self.assertIsNone(report.payload["area"])
        self.assertEqual(report.diagnostics[0].category, DiagnosticCategory.DOMAIN)
        self.assertEqual(report.diagnostics[0].code, "DEGENERATE_TRIANGLE")

    def test_degenerate_ieee754_boundary_0_1_0_2_0_3(self) -> None:
        # 0.1 + 0.2 - 0.3 == 5.55e-17 > 0 in IEEE-754; explicit eps catches it cleanly.
        report = safe_invoke(self.block, {"a": 0.1, "b": 0.2, "c": 0.3}, self.cfg)
        self.assertEqual(report.status, Status.VIOLATION)
        self.assertEqual(report.payload["geometry_state"], "DEGENERATE")
        self.assertIsNone(report.payload["area"])

    def test_impossible_triangle_1_2_4(self) -> None:
        report = safe_invoke(self.block, {"a": 1.0, "b": 2.0, "c": 4.0}, self.cfg)

        self.assertEqual(report.execution_outcome, ExecutionOutcome.COMPLETED)
        self.assertEqual(report.input_validity, InputValidity.VALID)
        self.assertEqual(report.domain_evaluation, DomainEvaluation.VIOLATION)
        self.assertEqual(report.status, Status.VIOLATION)
        self.assertEqual(report.payload["geometry_state"], "IMPOSSIBLE")
        self.assertFalse(report.payload["valid_triangle"])
        self.assertTrue(report.payload["degenerate"])
        self.assertAlmostEqual(report.payload["perimeter"], 7.0, places=12)
        self.assertAlmostEqual(report.payload["semiperimeter"], 3.5, places=12)
        self.assertIsNone(report.payload["area"])
        self.assertEqual(report.diagnostics[0].code, "TRIANGLE_INEQUALITY_VIOLATED")

    def test_zero_side_is_invalid_input(self) -> None:
        for sides in ({"a": 0, "b": 4, "c": 5}, {"a": 3, "b": 0.0, "c": 5}, {"a": 3, "b": 4, "c": -0.0}):
            with self.subTest(sides=sides):
                report = safe_invoke(self.block, sides, self.cfg)
                self.assertEqual(report.status, Status.INVALID_INPUT)
                self.assertEqual(report.input_validity, InputValidity.INVALID)
                self.assertEqual(report.domain_evaluation, DomainEvaluation.NOT_EVALUATED)
                self.assertIsNone(report.payload)
                self.assertEqual(report.diagnostics[0].code, "NON_POSITIVE_SIDE")

    def test_negative_side_is_invalid_input(self) -> None:
        report = safe_invoke(self.block, {"a": -3.0, "b": 4.0, "c": 5.0}, self.cfg)
        self.assertEqual(report.status, Status.INVALID_INPUT)
        self.assertEqual(report.input_validity, InputValidity.INVALID)
        self.assertIsNone(report.payload)
        self.assertEqual(report.diagnostics[0].code, "NON_POSITIVE_SIDE")
        self.assertEqual(report.diagnostics[0].field, "input.a")

    def test_nan_and_infinity_rejected(self) -> None:
        for bad in (float("nan"), math.inf, -math.inf):
            with self.subTest(bad=bad):
                report = safe_invoke(self.block, {"a": bad, "b": 4.0, "c": 5.0}, self.cfg)
                self.assertEqual(report.status, Status.INVALID_INPUT)
                self.assertEqual(report.input_validity, InputValidity.INVALID)
                self.assertIsNone(report.payload)

    def test_invalid_types_and_missing_fields(self) -> None:
        bad_inputs = (
            "not-a-mapping",
            None,
            123,
            {"a": 3.0, "b": 4.0},
            {"a": True, "b": 4.0, "c": 5.0},
            {"a": "3.0", "b": 4.0, "c": 5.0},
            {"a": 3.0, "b": False, "c": 5.0},
        )
        for bad in bad_inputs:
            with self.subTest(bad=bad):
                report = safe_invoke(self.block, bad, self.cfg)
                self.assertEqual(report.status, Status.INVALID_INPUT)
                self.assertEqual(report.input_validity, InputValidity.INVALID)
                self.assertIsNone(report.payload)

    def test_invalid_config_rejected(self) -> None:
        for bad_cfg in (
            TriangleConfig(degeneracy_eps=-1e-6),
            TriangleConfig(degeneracy_eps=True),  # type: ignore[arg-type]
            TriangleConfig(near_degenerate_ratio=-0.1),
            "bad-config",
        ):
            with self.subTest(bad_cfg=bad_cfg):
                report = safe_invoke(self.block, {"a": 3.0, "b": 4.0, "c": 5.0}, bad_cfg)
                self.assertEqual(report.status, Status.INVALID_INPUT)
                self.assertIsNone(report.payload)

    def test_near_degenerate_optional_degraded_status(self) -> None:
        cfg = TriangleConfig(degeneracy_eps=1e-9, near_degenerate_ratio=1e-2)
        # 10, 10, 19.99 -> min_margin = 0.01, ratio = 0.01 / 19.99 ≈ 0.0005 <= 0.01 -> DEGRADED
        report = safe_invoke(self.block, {"a": 10.0, "b": 10.0, "c": 19.99}, cfg)
        self.assertEqual(report.status, Status.DEGRADED)
        self.assertEqual(report.domain_evaluation, DomainEvaluation.DEGRADED)
        self.assertTrue(report.payload["valid_triangle"])
        self.assertGreater(report.payload["area"], 0.0)
        self.assertEqual(report.diagnostics[0].code, "NEAR_DEGENERATE_TRIANGLE")

    def test_reproducibility_and_no_mutation(self) -> None:
        raw_in = {"a": 3.0, "b": 4.0, "c": 5.0}
        raw_in_copy = copy.deepcopy(raw_in)

        r1 = safe_invoke(self.block, raw_in, self.cfg, include_config_fingerprint=True)
        _ = safe_invoke(self.block, {"a": 1.0, "b": 2.0, "c": 4.0}, self.cfg)
        r2 = safe_invoke(self.block, raw_in, self.cfg, include_config_fingerprint=True)

        self.assertEqual(r1.to_json(), r2.to_json())
        self.assertEqual(raw_in, raw_in_copy)

    def test_acp_report_contract_and_step_record(self) -> None:
        spec = self.block.spec
        self.assertEqual(spec.id, TRIANGLE_BLOCK_ID)
        self.assertEqual(spec.domain, TRIANGLE_DOMAIN)
        self.assertEqual(spec.block_version, TRIANGLE_BLOCK_VERSION)
        self.assertEqual(spec.contract_version, CONTRACT_VERSION)
        self.assertEqual(spec.kind, BlockKind.EVALUATOR)

        report = safe_invoke(self.block, {"a": 3.0, "b": 4.0, "c": 5.0}, self.cfg)
        parsed = json.loads(report.to_json())
        self.assertEqual(parsed["contract_version"], CONTRACT_VERSION)
        self.assertEqual(parsed["core_version"], CORE_VERSION)
        self.assertEqual(parsed["block_id"], "triangle.heron_area")
        self.assertEqual(parsed["block_version"], "1.0.0")
        self.assertEqual(parsed["status"], "VALID")

        step = StepRecord(
            index=0,
            block_id=report.block_id,
            block_version=report.block_version,
            contract_version=report.contract_version,
            status=report.status,
            executed=True,
            report=report,
        )
        self.assertEqual(step.to_dict()["status"], "VALID")

    def test_kahan_needle_stability(self) -> None:
        # Regression: naive Heron lost precision (~1e-8 rel error) on thin needle triangles.
        r1 = safe_invoke(self.block, {"a": 1e5, "b": 1e5, "c": 1e-3}, self.cfg)
        self.assertEqual(r1.status, Status.VALID)
        self.assertAlmostEqual(r1.payload["area"], 50.0, delta=50.0 * 1e-12)

        r2 = safe_invoke(
            self.block,
            {"a": 7.0, "b": 7.0, "c": 1e-7},
            TriangleConfig(degeneracy_eps=1e-12),
        )
        self.assertEqual(r2.status, Status.VALID)
        self.assertAlmostEqual(r2.payload["area"], 3.5e-7, delta=3.5e-7 * 1e-12)

    def test_extreme_scales_overflow_and_underflow(self) -> None:
        # Very small sides with default eps=1e-9 are classified DEGENERATE.
        r_small_default = safe_invoke(
            self.block, {"a": 3e-10, "b": 4e-10, "c": 5e-10}, TriangleConfig(degeneracy_eps=1e-9)
        )
        self.assertEqual(r_small_default.status, Status.VIOLATION)
        self.assertEqual(r_small_default.payload["geometry_state"], "DEGENERATE")

        # Same triangle with scaled eps is VALID with accurate area.
        r_small_scaled = safe_invoke(
            self.block, {"a": 3e-10, "b": 4e-10, "c": 5e-10}, TriangleConfig(degeneracy_eps=1e-18)
        )
        self.assertEqual(r_small_scaled.status, Status.VALID)
        self.assertTrue(math.isclose(r_small_scaled.payload["area"], 6e-20, rel_tol=1e-12))

        # Large finite triangle fitting in binary64 without overflow.
        r_large = safe_invoke(self.block, {"a": 3e150, "b": 4e150, "c": 5e150}, self.cfg)
        self.assertEqual(r_large.status, Status.VALID)
        self.assertTrue(math.isclose(r_large.payload["area"], 6e300, rel_tol=1e-12))

        # Overflow on perimeter / intermediate sums.
        r_overflow = safe_invoke(self.block, {"a": 3e307, "b": 4e307, "c": 5e307}, self.cfg)
        self.assertEqual(r_overflow.status, Status.ERROR)
        self.assertEqual(r_overflow.execution_outcome, ExecutionOutcome.FAILED)
        self.assertEqual(r_overflow.input_validity, InputValidity.VALID)
        self.assertEqual(r_overflow.domain_evaluation, DomainEvaluation.NOT_EVALUATED)
        self.assertEqual(r_overflow.diagnostics[0].code, "NUMERIC_OVERFLOW")

        # Underflow to 0.0 for valid tiny triangle.
        r_underflow = safe_invoke(
            self.block, {"a": 1e-200, "b": 1e-200, "c": 1e-200}, TriangleConfig(degeneracy_eps=0.0)
        )
        self.assertEqual(r_underflow.status, Status.ERROR)
        self.assertEqual(r_underflow.execution_outcome, ExecutionOutcome.FAILED)
        self.assertEqual(r_underflow.input_validity, InputValidity.VALID)
        self.assertEqual(r_underflow.domain_evaluation, DomainEvaluation.NOT_EVALUATED)
        self.assertEqual(r_underflow.diagnostics[0].code, "NUMERIC_UNDERFLOW")

    def test_degeneracy_eps_band_and_all_five_statuses(self) -> None:
        r_deg_band = safe_invoke(self.block, {"a": 1.0, "b": 1.0, "c": 2.0 + 1e-10}, self.cfg)
        self.assertEqual(r_deg_band.status, Status.VIOLATION)
        self.assertEqual(r_deg_band.payload["geometry_state"], "DEGENERATE")

        r_imp_band = safe_invoke(self.block, {"a": 1.0, "b": 1.0, "c": 2.0 + 1e-8}, self.cfg)
        self.assertEqual(r_imp_band.status, Status.VIOLATION)
        self.assertEqual(r_imp_band.payload["geometry_state"], "IMPOSSIBLE")

        r_valid = safe_invoke(self.block, {"a": 3.0, "b": 4.0, "c": 5.0}, self.cfg)
        r_degraded = safe_invoke(
            self.block,
            {"a": 10.0, "b": 10.0, "c": 19.99},
            TriangleConfig(degeneracy_eps=1e-9, near_degenerate_ratio=0.01),
        )
        r_invalid = safe_invoke(self.block, {"a": -1.0, "b": 4.0, "c": 5.0}, self.cfg)
        r_error = safe_invoke(self.block, {"a": 3e307, "b": 4e307, "c": 5e307}, self.cfg)

        self.assertEqual(
            (r_valid.status, r_degraded.status, r_imp_band.status, r_invalid.status, r_error.status),
            (Status.VALID, Status.DEGRADED, Status.VIOLATION, Status.INVALID_INPUT, Status.ERROR),
        )


if __name__ == "__main__":
    unittest.main()

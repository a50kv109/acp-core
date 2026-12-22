"""Golden-vector verification tests for triangle.heron_area."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from acp_core import approx_equal, safe_invoke
from acp_math import TriangleConfig, TriangleHeronAreaBlock

_VECTORS_PATH = Path(__file__).parent / "golden_vectors" / "triangle_heron.json"


class TestTriangleGoldenVectors(unittest.TestCase):
    def test_all_golden_vectors(self) -> None:
        raw = json.loads(_VECTORS_PATH.read_text(encoding="utf-8"))
        block = TriangleHeronAreaBlock()

        self.assertEqual(raw["block_id"], block.spec.id)
        self.assertEqual(raw["block_version"], block.spec.block_version)
        self.assertEqual(raw["contract_version"], block.spec.contract_version)

        vectors = raw["vectors"]
        self.assertGreaterEqual(len(vectors), 1)
        seen_ids: set[str] = set()
        seen_statuses: set[str] = set()

        for vec in vectors:
            vid = vec["id"]
            self.assertNotIn(vid, seen_ids, f"Duplicate golden vector id: {vid}")
            seen_ids.add(vid)

            cfg = TriangleConfig(
                degeneracy_eps=vec["config"]["degeneracy_eps"],
                near_degenerate_ratio=vec["config"]["near_degenerate_ratio"],
            )
            with self.subTest(vector_id=vid, description=vec["description"]):
                report = safe_invoke(block, vec["input"], cfg)
                seen_statuses.add(report.status.value)

                self.assertEqual(report.status.value, vec["expected_status"])
                self.assertEqual(
                    report.execution_outcome.value,
                    vec["expected_execution_outcome"],
                )
                self.assertEqual(
                    report.input_validity.value,
                    vec["expected_input_validity"],
                )
                self.assertEqual(
                    report.domain_evaluation.value,
                    vec["expected_domain_evaluation"],
                )

                expected_state = vec["expected_geometry_state"]
                expected_perimeter = vec["expected_perimeter"]
                expected_area = vec["expected_area"]
                abs_tol = vec["abs_tol"]
                rel_tol = vec["rel_tol"]

                if expected_state is None:
                    self.assertIsNone(report.payload)
                else:
                    self.assertIsNotNone(report.payload)
                    self.assertEqual(report.payload["geometry_state"], expected_state)
                    self.assertTrue(
                        approx_equal(
                            report.payload["perimeter"],
                            expected_perimeter,
                            abs_tol=abs_tol,
                            rel_tol=rel_tol,
                        ),
                        f"Perimeter mismatch: got {report.payload['perimeter']!r}, "
                        f"expected {expected_perimeter!r}",
                    )
                    if expected_area is None:
                        self.assertIsNone(report.payload["area"])
                    else:
                        self.assertIsNotNone(report.payload["area"])
                        self.assertTrue(
                            approx_equal(
                                report.payload["area"],
                                expected_area,
                                abs_tol=abs_tol,
                                rel_tol=rel_tol,
                            ),
                            f"Area mismatch: got {report.payload['area']!r}, "
                            f"expected {expected_area!r}",
                        )

        self.assertEqual(
            seen_statuses,
            {"VALID", "DEGRADED", "VIOLATION", "INVALID_INPUT", "ERROR"},
        )


if __name__ == "__main__":
    unittest.main()

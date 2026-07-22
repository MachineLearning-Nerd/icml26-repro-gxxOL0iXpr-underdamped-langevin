#!/usr/bin/env python3
"""Independent fail-closed audit of the published Claim 5 falsification."""
from __future__ import annotations

import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "outputs" / "claim5_falsification.json"
EXPECTED_DIMS = [1, 2, 8, 64, 1024]
EXPECTED_SCALES = [1.01, 1.1, 2.0, 10.0]


def main() -> None:
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    assert report["schema"] == "gxx-claim5-falsification-v1"
    assert report["assumptions"]["all_lemma_assumptions_satisfied"] is True
    assert report["summary"]["dimensions"] == EXPECTED_DIMS
    assert report["summary"]["variance_scales"] == EXPECTED_SCALES
    assert len(report["cases"]) == len(EXPECTED_DIMS) * len(EXPECTED_SCALES)

    seen: set[tuple[int, float]] = set()
    for case in report["cases"]:
        d = int(case["dimension"])
        s = float(case["variance_scale"])
        assert d in EXPECTED_DIMS and s in EXPECTED_SCALES
        assert (d, s) not in seen
        seen.add((d, s))

        # Independent derivation from the 2d-dimensional Gaussian KL formula.
        joint_dimension = 2 * d
        kl = 0.5 * joint_dimension * (s - 1.0 - math.log(s))
        lhs = d * s
        claimed_rhs = d + kl
        exact_gap = d * math.log(s)
        assert math.isclose(case["kl_mu_pi"], kl, rel_tol=1e-13, abs_tol=1e-13)
        assert math.isclose(case["gradient_lhs"], lhs, rel_tol=0.0, abs_tol=1e-13)
        assert math.isclose(case["momentum_lhs"], lhs, rel_tol=0.0, abs_tol=1e-13)
        assert math.isclose(case["claimed_rhs"], claimed_rhs, rel_tol=1e-13, abs_tol=1e-13)
        assert math.isclose(lhs - claimed_rhs, exact_gap, rel_tol=1e-13, abs_tol=1e-13)
        assert exact_gap > 0.0
        assert lhs > claimed_rhs

    assert len(seen) == 20
    assert report["summary"]["both_literal_bounds_falsified_in_every_case"] is True
    assert report["summary"]["assessment"] == "falsified_literal_claim"
    print("PASS: independent audit reproduced 20/20 valid-assumption counterexamples")
    print("PASS: both inequalities fail by d*log(s)>0 in every audited case")


if __name__ == "__main__":
    main()

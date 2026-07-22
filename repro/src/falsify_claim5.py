#!/usr/bin/env python3
"""Falsify the literal Lemma 6.1 bounds with an analytic Gaussian family.

The construction is valid in every dimension d >= 1:

    V(x) = ||x||^2 / 2, H = I, beta = 1,
    pi = N(0, I_d) x N(0, I_d),
    mu = N(0, s I_d) x N(0, s I_d), s > 1.

Both left sides in Lemma 6.1 equal d*s, while
KL(mu || pi) = d*(s - 1 - log(s)).  The claimed right side is therefore
d*(s - log(s)), smaller than the left side by d*log(s) > 0.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "outputs" / "claim5_falsification.json"
SOURCE_URL = "https://ar5iv.labs.arxiv.org/html/2603.02429"
SOURCE_SHA256 = "7031d50a4323d0de060fe8d4c7e65dea340e5cd576a2e9b5f42663d5c1576716"


def evaluate_case(d: int, s: float) -> dict[str, float | int | bool]:
    trace_h = float(d)
    beta = 1.0
    lhs_gradient = d * s
    lhs_momentum = d * s
    kl = d * (s - 1.0 - math.log(s))
    claimed_rhs = trace_h + beta * kl
    violation_gap = d * math.log(s)
    proof_rhs = 2.0 * trace_h + 4.0 * beta * kl

    return {
        "dimension": d,
        "variance_scale": s,
        "trace_h": trace_h,
        "kl_mu_pi": kl,
        "gradient_lhs": lhs_gradient,
        "momentum_lhs": lhs_momentum,
        "claimed_rhs": claimed_rhs,
        "violation_gap": violation_gap,
        "gradient_bound_fails": lhs_gradient > claimed_rhs,
        "momentum_bound_fails": lhs_momentum > claimed_rhs,
        "gap_identity_holds": math.isclose(
            lhs_gradient - claimed_rhs, violation_gap, rel_tol=1e-13, abs_tol=1e-13
        ),
        "appendix_weaker_rhs": proof_rhs,
        "appendix_weaker_bound_holds": lhs_gradient <= proof_rhs,
    }


def main() -> None:
    dimensions = [1, 2, 8, 64, 1024]
    variance_scales = [1.01, 1.1, 2.0, 10.0]
    cases = [evaluate_case(d, s) for d in dimensions for s in variance_scales]

    assumptions = {
        "potential": "V(x)=||x||^2/2",
        "hessian": "nabla^2 V=I",
        "H": "I",
        "beta": 1,
        "hessian_lower_bound": "-I <= I",
        "hessian_upper_bound": "I <= H=I <= beta*I",
        "reference": "pi=N(0,I_d)_x times N(0,I_d)_p",
        "counterexample_measure": "mu=N(0,sI_d)_x times N(0,sI_d)_p, s>1",
        "all_lemma_assumptions_satisfied": True,
    }
    all_fail = all(
        case["gradient_bound_fails"]
        and case["momentum_bound_fails"]
        and case["gap_identity_holds"]
        for case in cases
    )
    weaker_bound_holds = all(case["appendix_weaker_bound_holds"] for case in cases)
    if not all_fail:
        raise AssertionError("At least one preregistered counterexample case did not falsify both bounds")
    if not weaker_bound_holds:
        raise AssertionError("A case unexpectedly violated the weaker bound written in Appendix E")

    report = {
        "schema": "gxx-claim5-falsification-v1",
        "paper": {
            "orid": "gxxOL0iXpr",
            "arxiv": "2603.02429",
            "source_url": SOURCE_URL,
            "source_sha256": SOURCE_SHA256,
            "source_scope": "Section 6 Lemma 6.1; Appendix E Lemma E.1; Appendix I Lemmas I.3-I.5",
        },
        "claim": (
            "E_mu[||grad V(x)||^2] and E_mu[p^T H p] are each at most "
            "tr(H)+beta*KL(mu||pi)"
        ),
        "assumptions": assumptions,
        "closed_form": {
            "each_lhs": "d*s",
            "kl_mu_pi": "d*(s-1-log(s))",
            "claimed_rhs": "d*(s-log(s))",
            "lhs_minus_claimed_rhs": "d*log(s)>0 for every s>1",
            "appendix_e_derived_bound": "2*tr(H)+4*beta*KL(mu||pi)",
        },
        "cases": cases,
        "summary": {
            "case_count": len(cases),
            "dimensions": dimensions,
            "variance_scales": variance_scales,
            "both_literal_bounds_falsified_in_every_case": all_fail,
            "weaker_appendix_e_bound_holds_in_every_case": weaker_bound_holds,
            "assessment": "falsified_literal_claim",
        },
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
    print(f"PASS: both literal Lemma 6.1 bounds fail in all {len(cases)} cases")
    print("Exact violation identity: lhs - claimed_rhs = d*log(s) > 0")
    print("Appendix E instead derives 2*tr(H)+4*beta*KL(mu||pi)")
    print(f"report_sha256={digest}")


if __name__ == "__main__":
    main()

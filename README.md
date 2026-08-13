# ICML 2026 reproduction: dimension-independent ULMC KL convergence

This repository audits *Dimension-Independent Convergence of Underdamped Langevin Monte Carlo in KL Divergence* by Shiyuan Zhang, Qiwei Di, Xuheng Li, and Quanquan Gu. It preserves the original clean-room Gaussian checks and adds a source-pinned exact audit of the paper’s Claim 5 / Lemma 6.1.

## Paper and status

- Paper: [arXiv:2603.02429](https://arxiv.org/abs/2603.02429) · [official PDF](https://arxiv.org/pdf/2603.02429)
- Competition/OpenReview identifier: `gxxOL0iXpr`
- Authors: Shiyuan Zhang, Qiwei Di, Xuheng Li, and Quanquan Gu
- Audited paper version: arXiv v1, submitted 2026-03-02
- Local HTML audit snapshot: [ar5iv source](https://ar5iv.labs.arxiv.org/html/2603.02429), SHA-256 `7031d50a4323d0de060fe8d4c7e65dea340e5cd576a2e9b5f42663d5c1576716`
- Overall status: **MIXED_RESULTS**
- Evidence-release gate: **PASSED**. Strict universal paper-claim gate: **NOT_READY**.
- Historical official result before this local audit: **6/12**. The current external judge status is pending; no score increase is claimed.

The paper studies underdamped Langevin dynamics and its ULMC discretizations for Gibbs targets. Its central contribution is a KL-divergence analysis whose complexity depends on `tr(H)`, where `H` upper-bounds the Hessian, rather than explicitly on ambient dimension `d`. The repository’s finite Gaussian checks are useful diagnostics, not a replacement for the paper’s full theorem proofs or discretization experiments.

## Claim-by-claim evidence

| Claim | Paper statement | How this repository produces evidence | Current verdict and limitation |
| --- | --- | --- | --- |
| 1 | Theorem 4.3: strongly convex standard ULMC reaches KL `<= epsilon^2` with `O~(kappa^(3/2) beta^(-1/2) tr(H)^(1/2) / epsilon)` iterations. | `repro/src/verify_ulmc.py::c1_kl_convergence` runs 2,000 particles on one diagonal Gaussian at steps `50, 200, 800`. | **INCONCLUSIVE_PROXY**. The KL values are `[2.9503, 0.9388, 1.0124]`; this is one finite proxy and does not test the theorem schedule or asymptotic bound. |
| 2 | Dimension-free dependence enters through `tr(H)` rather than `d`, including the paper’s Gaussian mechanism. | `verify_ulmc.py::c2_dimension_free` fixes `tr(H)=6`, compares `d=4,6,8`, and checks the analytic identity `tr(A)=tr(H)`. | **INCONCLUSIVE_PROXY**. Ratios were `1.004, 1.017, 0.974`; this does not establish the theorem for arbitrary targets or dimensions. |
| 3 | Theorem 5.2: strongly convex randomized midpoint discretization improves the KL complexity to `O~(kappa [beta^(-1)tr(H)]^(1/3) epsilon^(-2/3))`. | `verify_ulmc.py::c3_randomized_midpoint` compares Euler ULMC with a finer Euler step as a stated proxy. | **INCONCLUSIVE_PROXY**. The actual randomized midpoint algorithm is not implemented; a finer Euler step is not a reproduction of RMD. |
| 4 | Theorems 4.4 and 5.4 extend dimension-free KL guarantees to the general convex case `alpha=0`; RMD improves the epsilon exponent from 4 to 3. | `verify_ulmc.py::c4_non_strongly_convex` measures covariance error on a diagonal Gaussian. | **INCONCLUSIVE_PROXY**. The smallest tested eigenvalue is `0.01`, not zero, so this is not an `alpha=0` target; covariance error is also not the theorem’s KL guarantee. |
| 5 | Lemma 6.1 claims both `E_mu[||grad V(x)||^2]` and `E_mu[p^T H p]` are at most `tr(H) + beta KL(mu||pi)`. | `repro/src/falsify_claim5.py` derives an exact Gaussian family; `repro/src/audit_claim5_falsification.py` independently checks all 20 cases. | **FALSIFIED_AS_WRITTEN**. For `V=||x||^2/2`, `H=I`, `beta=1`, and variance scale `s>1`, each left side is `ds`, the claimed right side is `d(s-1-log s)+d`, and the gap is exactly `d log(s)>0`. Appendix E instead yields a weaker bound. |
| 6 | The paper obtains better ULMC iteration complexity than overdamped LMC when `tr(H) << d`. | `verify_ulmc.py::c6_ulmc_vs_overdamped` compares one ULMC/LMC Gaussian run at `d=12`, `tr(H)=4`, and 400 steps. | **INCONCLUSIVE_PROXY**. One sample comparison does not reproduce a complexity theorem or establish the claimed regime generally. |

The exact Claim 5 result is the only literal theorem-level falsification in this repository. The other five claims remain unestablished here, not disproved.

## Reproduce and verify

```bash
# Exact Claim 5 audit; standard-library only.
python3 repro/src/falsify_claim5.py
python3 repro/src/audit_claim5_falsification.py

# Historical Gaussian proxy suite; not the authoritative paper-claim verdict.
python3 repro/src/verify_ulmc.py
```

`outputs/claim5_falsification.json` is the authoritative local counterexample report. `outputs/verdict.json` and `outputs/verify_run.log` are historical proxy outputs; their `6/6` line must not be read as six verified paper claims.

## Branch guide

| Final branch | Purpose | Status |
| --- | --- | --- |
| [`main`](https://github.com/MachineLearning-Nerd/icml26-underdamped-langevin-kl-convergence/tree/main) | Canonical documentation, source manifest, audit report, gate, and code | Current public branch; the only branch in the final repository. |

The original repository had only `master`; there are no OpenResearch experiment branches to preserve. The mapping and identity policy are recorded in [`BRANCH_AUDIT.md`](BRANCH_AUDIT.md).

## Repository map

- [`repro/src/ulmc.py`](repro/src/ulmc.py) — Gaussian ULMC/LMC simulator and parametric KL diagnostic.
- [`repro/src/verify_ulmc.py`](repro/src/verify_ulmc.py) — historical six-check Gaussian proxy suite.
- [`repro/src/falsify_claim5.py`](repro/src/falsify_claim5.py) — exact Lemma 6.1 counterexample generator.
- [`repro/src/audit_claim5_falsification.py`](repro/src/audit_claim5_falsification.py) — independent fail-closed counterexample checker.
- [`docs/claim5_source_and_falsification_audit.md`](docs/claim5_source_and_falsification_audit.md) — source anchors, derivation, and scope.
- [`outputs/`](outputs/) — retained proxy output and authoritative Claim 5 JSON; see [`outputs/README.md`](outputs/README.md).
- [`.trackio/logbook/`](.trackio/logbook/) — experiment narrative with the current mixed-result interpretation.

## Citation

```bibtex
@article{zhang2026dimension,
  title   = {Dimension-Independent Convergence of Underdamped Langevin Monte Carlo in KL Divergence},
  author  = {Zhang, Shiyuan and Di, Qiwei and Li, Xuheng and Gu, Quanquan},
  journal = {arXiv preprint arXiv:2603.02429},
  year    = {2026},
  url     = {https://arxiv.org/abs/2603.02429}
}
```

## Thank you

Thank you to Shiyuan Zhang, Qiwei Di, Xuheng Li, and Quanquan Gu for making the ULMC/KL convergence analysis available for independent study. This repository is an independent reproduction audit and is not affiliated with or endorsed by the paper’s authors.

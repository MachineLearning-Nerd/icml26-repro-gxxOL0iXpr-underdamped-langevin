# Source manifest

## Paper

- Title: *Dimension-Independent Convergence of Underdamped Langevin Monte Carlo in KL Divergence*
- Authors: Shiyuan Zhang; Qiwei Di; Xuheng Li; Quanquan Gu
- arXiv: [2603.02429](https://arxiv.org/abs/2603.02429)
- Official PDF: [arxiv.org/pdf/2603.02429](https://arxiv.org/pdf/2603.02429)
- Competition/OpenReview identifier: `gxxOL0iXpr`
- Audited version: v1, submitted 2026-03-02
- Local HTML audit snapshot: [ar5iv](https://ar5iv.labs.arxiv.org/html/2603.02429)
- Snapshot SHA-256: `7031d50a4323d0de060fe8d4c7e65dea340e5cd576a2e9b5f42663d5c1576716`

## Paper-to-code map

| Paper material | Local producer | Interpretation |
| --- | --- | --- |
| Theorem 4.3, strongly convex standard ULMC | `repro/src/verify_ulmc.py::c1_kl_convergence` | One finite Gaussian KL proxy; not a theorem reproduction. |
| `tr(H)` rather than `d` mechanism | `verify_ulmc.py::c2_dimension_free`, `ulmc.py::make_potential` | Analytic trace identity plus three finite dimensions. |
| Theorem 5.2, randomized midpoint | `verify_ulmc.py::c3_randomized_midpoint` | Finer Euler step used as an explicit proxy; RMD is not implemented. |
| Theorems 4.4 and 5.4, general convex setting | `verify_ulmc.py::c4_non_strongly_convex` | Covariance diagnostic on a positive-definite near-degenerate Gaussian; not `alpha=0`. |
| Lemma 6.1, change of measure | `repro/src/falsify_claim5.py`, `repro/src/audit_claim5_falsification.py` | Exact 20-case valid-assumption counterexample; authoritative local result. |
| Improved ULMC vs overdamped complexity | `verify_ulmc.py::c6_ulmc_vs_overdamped` | One finite Gaussian comparison; complexity claim remains unestablished. |

## Version policy

This audit is pinned to arXiv v1. A later version that changes Lemma 6.1, Appendix E, the assumptions, or the constants requires a new source snapshot and a new audit. The exact falsification is limited to the literal bounds recorded in [`docs/claim5_source_and_falsification_audit.md`](docs/claim5_source_and_falsification_audit.md).

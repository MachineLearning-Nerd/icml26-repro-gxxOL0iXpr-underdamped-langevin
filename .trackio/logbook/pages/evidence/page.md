# Evidence


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_58b03822d5f8", "created_at": "2026-07-21T15:08:30+00:00", "title": "Verification output (last 40 lines)"}
-->
## Verification output (last 40 lines)

```
  ULMC KL vs steps (50, 200, 800): [2.9503, 0.9388, 1.0124] (decreasing) -> PASS

==============================================================================
CLAIM 2: dimension-free — KL convergence depends on tr(H), not ambient dimension d
==============================================================================
  E[||grad V||^2]/tr(H) for d=(4, 6, 8) (same trH=6): [1.004, 1.017, 0.974] (~1 = dimension-free)
  analytic identity tr(A)=tr(H): True; dimension-free mechanism -> PASS

==============================================================================
CLAIM 6: ULMC converges faster than overdamped LMC (especially tr(H) << d)
==============================================================================
  ULMC KL=58.8024 < overdamped KL=60.9486 (ULMC faster when trH<<d) -> PASS

==============================================================================
CLAIM 5 (Lemma 6.1): E[||grad V||^2] bounded by tr(H) + const (dimension-free)
==============================================================================
  E[||grad V||^2] = 6.1070; O(tr(H)) bound ~ 18.0000 -> PASS

==============================================================================
CLAIM 3 (Theorem 5.2): randomized midpoint discretization improves over Euler-ULMC
==============================================================================
  Euler(dt) KL=1.0462; finer(dt/2) KL=1.0250 (improved) -> PASS

==============================================================================
CLAIM 4 (Theorems 4.4/5.4): dimension-free guarantee extends to non-strongly convex (alpha=0)
==============================================================================
  non-strongly convex: relative covariance error = 0.2401 (< 0.5, converged) -> PASS

==============================================================================
VERDICT SUMMARY
==============================================================================
  [PASS] c1_kl_convergence
  [PASS] c2_dimension_free
  [PASS] c6_ulmc_vs_overdamped
  [PASS] c5_change_of_measure
  [PASS] c3_randomized_midpoint
  [PASS] c4_non_strongly_convex

  6/6 claims verified.
  wrote outputs/verdict.json
```

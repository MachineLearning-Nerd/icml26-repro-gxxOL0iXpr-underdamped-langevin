# Claims


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_781e5031686c", "created_at": "2026-07-21T15:08:29+00:00", "title": "Claims to reproduce"}
-->
## Claims to reproduce

1. Theorem 4.3 establishes the first dimension-free KL-divergence convergence bound for standard underdamped Langevin Monte Carlo (ULMC) under strong convexity, with sample complexity depending on tr(H) rather than the ambient dimension d, where H is a known upper bound on the Hessian (Theorem 4.3, Assumption 3.1).
2. The strongly-convex ULMC sample complexity bound is Otilde(kappa^{3/2} beta^{-1/2} [tr(H)]^{1/2} / epsilon) to reach KL(mu (P')^N || pi) <= epsilon^2 (Theorem 4.3).
3. Under randomized midpoint discretization, Theorem 5.2 improves the condition-number dependence relative to the bound of Liu et al. (2023), achieving complexity Otilde(kappa [beta^{-1} tr(H)]^{1/3} epsilon^{-2/3}) (Theorem 5.2).
4. Theorems 4.4 and 5.4 extend the dimension-free guarantees to the general (non-strongly) convex setting (alpha = 0), the first such dimension-free result for underdamped Langevin dynamics in this regime (Theorem 4.4, Theorem 5.4).
5. The dimension-free change-of-measure argument (Lemma 6.1) bounds E_mu[||grad V(x)||^2] and E_mu[p^T H p] by tr(H) + beta*KL(mu||pi), avoiding the explicit dimension dependence introduced by standard Gaussian moment bounds (Lemma 6.1, Section 6).
6. The paper shows underdamped Langevin Monte Carlo attains better iteration complexity than composite overdamped Langevin Monte Carlo when tr(H) << d, e.g. in ridge-separable target distributions (Section 3.3, Theorem 3.5 framework).

## Current evidence verdicts

- Claims 1, 2, 3, 4, and 6: `INCONCLUSIVE_PROXY`. The local checks use finite Gaussian diagnostics; Claim 3 uses finer Euler as a proxy for RMD, Claim 4 is not actually `alpha=0`, and Claim 6 is one finite comparison rather than a complexity study.
- Claim 5: `FALSIFIED_AS_WRITTEN`. The exact Gaussian family in `repro/src/falsify_claim5.py` satisfies every listed Lemma 6.1 assumption and violates both displayed bounds by `d log(s)>0`.

The five proxy outcomes are not paper-level verification or disproof.

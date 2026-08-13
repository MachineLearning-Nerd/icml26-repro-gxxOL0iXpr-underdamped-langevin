# Audit report

## Scope

The repository contains a historical six-check Gaussian suite and a later source-pinned audit. The six checks are useful diagnostics, but they do not all implement the paper’s algorithms or theorem quantities. The only current literal theorem-level result is the Claim 5 / Lemma 6.1 counterexample.

## Claim 1 — strongly convex standard ULMC

The paper’s Theorem 4.3 gives a dimension-free KL complexity for standard ULMC in the strongly convex setting. The local producer runs 2,000 particles on one diagonal Gaussian with `d=6`, fixed `dt=0.02`, and steps `50, 200, 800`. The recorded KL values are `[2.9503, 0.9388, 1.0124]`. The check only requires the final value to be below a multiple of the first; it does not implement the paper’s step-size schedule or verify a complexity law. Verdict: `INCONCLUSIVE_PROXY`.

## Claim 2 — trace dependence

The paper’s dimension-free mechanism replaces explicit ambient dimension with `tr(H)`. The local producer fixes `tr(A)=tr(H)=6`, samples dimensions `4, 6, 8`, and observes gradient-to-trace ratios `[1.004, 1.017, 0.974]`, while checking the analytic identity `tr(A)=tr(H)`. This supports the Gaussian identity only; it does not reproduce the universal KL bound. Verdict: `INCONCLUSIVE_PROXY`.

## Claim 3 — randomized midpoint

Theorem 5.2 concerns the randomized midpoint discretization and its `epsilon^(-2/3)` complexity. The local check compares Euler ULMC at `dt` with Euler ULMC at `dt/2` and labels the finer step a proxy. Since no randomized midpoint implementation is present, the paper algorithm and its rate are not reproduced. Verdict: `INCONCLUSIVE_PROXY`.

## Claim 4 — general convex case

Theorems 4.4 and 5.4 cover the `alpha=0` general convex setting. The local check uses a diagonal matrix with minimum eigenvalue `0.01`, then checks a relative covariance error. That target is positive definite rather than genuinely non-strongly convex, and covariance error is not the theorem’s KL statement. Verdict: `INCONCLUSIVE_PROXY`.

## Claim 5 — Lemma 6.1

The literal lemma claims, under `-beta I <= Hessian(V) <= H <= beta I`,

```text
E_mu[||grad V(x)||^2] <= tr(H) + beta KL(mu||pi)
E_mu[p^T H p]       <= tr(H) + beta KL(mu||pi).
```

For every `d >= 1` and `s > 1`, choose:

```text
V(x) = ||x||^2/2, H = I, beta = 1
pi = N(0,I_d)_x x N(0,I_d)_p
mu = N(0,sI_d)_x x N(0,sI_d)_p.
```

All listed assumptions hold. Both left sides equal `d*s`; the joint Gaussian KL is `d*(s-1-log(s))`; therefore the claimed right side is `d*(s-log(s))`. Each inequality fails by exactly `d*log(s)>0`. The preregistered matrix contains 20 cases over `d={1,2,8,64,1024}` and `s={1.01,1.1,2,10}`. The independent checker reproduces all 20 violations.

Appendix E’s displayed rearrangement instead yields the weaker `2*tr(H)+4*beta*KL(mu||pi)` bound. This audit falsifies the literal lemma statement, not the weaker bound or every downstream theorem that may use repaired constants. Verdict: `FALSIFIED_AS_WRITTEN`.

## Claim 6 — ULMC versus overdamped LMC

The paper’s claim is an iteration-complexity comparison in regimes where `tr(H) << d`. The local check compares one 400-step ULMC run with one 400-step overdamped LMC run at `d=12`, `tr(H)=4`, and observes KL `58.8024 < 60.9486`. This is a single finite comparison, not a complexity sweep or proof reproduction. Verdict: `INCONCLUSIVE_PROXY`.

## Reproduction commands

```bash
python3 repro/src/falsify_claim5.py
python3 repro/src/audit_claim5_falsification.py
python3 repro/src/verify_ulmc.py
```

See [`SOURCE_MANIFEST.md`](SOURCE_MANIFEST.md) for the source-to-code map and [`outputs/README.md`](outputs/README.md) for output provenance.

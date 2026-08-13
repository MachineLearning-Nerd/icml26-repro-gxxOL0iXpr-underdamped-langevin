# Status

## Current result

| Area | Status |
| --- | --- |
| Evidence release | PASSED |
| Claims 1–4 | INCONCLUSIVE_PROXY |
| Claim 5 / Lemma 6.1 | FALSIFIED_AS_WRITTEN |
| Claim 6 | INCONCLUSIVE_PROXY |
| Overall | MIXED_RESULTS |
| Historical official result | 6/12 |
| Current external judge | Pending; no score increase claimed |

## Interpretation

The original six-check suite is a clean-room Gaussian diagnostic. It does not reproduce all theorem assumptions, schedules, discretizations, or complexity regimes. In particular:

- Claim 3 compares a finer Euler step with Euler ULMC; it does not implement the paper’s randomized midpoint discretization.
- Claim 4 uses a smallest Hessian eigenvalue of `0.01`, so it is not a genuinely `alpha=0` target, and it measures covariance error rather than the paper’s KL guarantee.
- Claim 6 compares one finite ULMC/LMC run; it does not establish an iteration-complexity separation.

Claim 5 is different. Its exact Gaussian family satisfies every listed Lemma 6.1 assumption and violates both displayed inequalities by exactly `d log(s)>0` for every `s>1`. Appendix E derives a weaker bound, so this audit falsifies the literal statement without claiming that the repaired constants are false.

## Verification commands

```bash
python3 repro/src/falsify_claim5.py
python3 repro/src/audit_claim5_falsification.py
python3 repro/src/verify_ulmc.py
```

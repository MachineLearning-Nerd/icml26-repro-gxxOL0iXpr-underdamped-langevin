# Claim 5 — literal Lemma 6.1 bounds are false


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_claim5_falsification_20260722", "created_at": "2026-07-22T17:51:19+00:00", "title": "Exact valid-assumption counterexample family"}
-->
## Result

**Local assessment: Claim 5 is falsified as literally stated.** The live judge
determines the official verdict.

The source-pinned audit used the ar5iv HTML for arXiv `2603.02429` (SHA-256
`7031d50a4323d0de060fe8d4c7e65dea340e5cd576a2e9b5f42663d5c1576716`),
covering Section 6, Appendix E, and Appendix I.

For every dimension `d >= 1` and every `s > 1`, choose

- `V(x)=||x||^2/2`, `H=I`, and `beta=1`;
- `pi=N(0,I_d)_x x N(0,I_d)_p`;
- `mu=N(0,sI_d)_x x N(0,sI_d)_p`.

These choices satisfy every stated assumption. Both quantities on the left of
Lemma 6.1 equal `d*s`, whereas

`KL(mu||pi)=d*(s-1-log(s))`.

The claimed right side is therefore `d*(s-log(s))`. Each inequality fails by
exactly `d*log(s)>0`. This contradiction holds analytically in every dimension;
it is not caused by Monte Carlo error, finite scale, or a discretized sampler.

## Executed audit

```bash
$ python3 repro/src/falsify_claim5.py
PASS: both literal Lemma 6.1 bounds fail in all 20 cases
Exact violation identity: lhs - claimed_rhs = d*log(s) > 0
Appendix E instead derives 2*tr(H)+4*beta*KL(mu||pi)
report_sha256=1156df266b6d78f09e6241e7c9355aa77866663968d98e34f8a07bccb0f34ef3

$ python3 repro/src/audit_claim5_falsification.py
PASS: independent audit reproduced 20/20 valid-assumption counterexamples
PASS: both inequalities fail by d*log(s)>0 in every audited case
```

The preregistered matrix covers `d={1,2,8,64,1024}` and
`s={1.01,1.1,2,10}`. The retained JSON contains both left sides, the joint
Gaussian KL, the claimed right side, the exact violation gap, and the weaker
Appendix E bound for all 20 cases.

## Why the paper proof does not establish the claim

Appendix E inserts `U=quantity/(4 beta)` into Donsker–Varadhan and uses the
Appendix I moment-generating bound. Its own displayed rearrangement yields

`2 tr(H) + 4 beta KL(mu||pi)`,

not the claimed `tr(H) + beta KL(mu||pi)`. All 20 counterexamples violate the
literal statement while satisfying that weaker Appendix E inequality.

## Artifacts

- `docs/claim5_source_and_falsification_audit.md`
- `repro/src/falsify_claim5.py`
- `repro/src/audit_claim5_falsification.py`
- `outputs/claim5_falsification.json`

The earlier `verification-run` page is preserved for provenance. Its Claim 5
check only compared a near-stationary sample to a loose multiple of `tr(H)`;
it did not test either literal inequality or a nonzero-KL measure.

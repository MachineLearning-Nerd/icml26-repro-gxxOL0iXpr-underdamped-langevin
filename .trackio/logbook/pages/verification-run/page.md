# Verification run

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_0f25034411c5", "created_at": "2026-07-21T15:08:34+00:00", "title": "Historical proxy and exact audit"}
-->
## Historical proxy suite

```bash
python3 repro/src/verify_ulmc.py
```

The original run completed in about 2.3 seconds and printed six `PASS` lines. Those lines are retained in `outputs/verify_run.log` as a historical regression surface. The checks are not theorem-level reproductions: one uses finer Euler as an RMD proxy, one uses a positive-definite matrix for the claimed `alpha=0` setting, and one compares a single ULMC/LMC run.

## Exact Claim 5 audit

```bash
python3 repro/src/falsify_claim5.py
python3 repro/src/audit_claim5_falsification.py
```

The exact audit passes all 20 valid-assumption counterexamples. See the dedicated [Claim 5 page](../claim5-falsification/page.md) and [`outputs/README.md`](../../../../outputs/README.md).

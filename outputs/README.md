# Output provenance

`claim5_falsification.json` is the authoritative local result. It contains the exact Gaussian formulas, all 20 cases, assumption record, violation identity, and the weaker Appendix E bound.

`verdict.json` and `verify_run.log` are historical outputs from the original six-check Gaussian proxy suite. Their `6/6 claims verified` line means six local toy checks passed; it does not mean six paper claims were reproduced. In particular, the old Claim 5 check used a loose multiple of `tr(H)` and did not test the literal nonzero-KL inequalities.

Run the independent exact audit with:

```bash
python3 repro/src/audit_claim5_falsification.py
```

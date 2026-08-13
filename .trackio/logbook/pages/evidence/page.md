# Evidence

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_58b03822d5f8", "created_at": "2026-07-21T15:08:30+00:00", "title": "Evidence provenance"}
-->
## Evidence provenance

The historical six-check output is retained for provenance. Its `6/6` line records six local Gaussian checks, not six reproduced paper claims.

| Route | Result |
| --- | --- |
| Historical proxy suite | Claims 1–4 and 6 are finite Gaussian/proxy checks; Claim 5 uses a loose `tr(H)` multiple and is not the literal lemma test. |
| Exact Claim 5 generator | 20 valid-assumption Gaussian cases violate both literal Lemma 6.1 inequalities. |
| Independent Claim 5 checker | Reproduces all 20 violations and the exact `d log(s)>0` gap. |

Authoritative result: [`outputs/claim5_falsification.json`](https://github.com/MachineLearning-Nerd/icml26-underdamped-langevin-kl-convergence/blob/main/outputs/claim5_falsification.json).

```bash
python3 repro/src/falsify_claim5.py
python3 repro/src/audit_claim5_falsification.py
```

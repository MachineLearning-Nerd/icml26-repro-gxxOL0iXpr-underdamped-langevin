# Repro — Dimension-Independent Convergence of Underdamped Langevin Monte Carlo
OpenReview `gxxOL0iXpr`. arXiv `2603.02429`. 6 claims/12 pts. Owner: loop12pt.

The 2026-07-22 source-pinned audit falsifies the literal Claim 5 / Lemma 6.1
bounds with an analytic Gaussian family. Both inequalities fail by exactly
`d log(s)>0` while all stated assumptions hold. See
`docs/claim5_source_and_falsification_audit.md` and the executable independent
checks under `repro/src/`.

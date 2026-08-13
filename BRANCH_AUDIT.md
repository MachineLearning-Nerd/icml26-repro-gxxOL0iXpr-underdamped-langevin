# Branch audit

## Final branch vocabulary

| Historical ref | Final ref | Purpose |
| --- | --- | --- |
| `master` | `main` | Canonical README, source manifest, audit report, gate, and reproduction code |

Expected final branch count: **1**. There were no `orx/*` or other experiment branches in the source repository.

## Identity policy

All reachable commits are normalized to:

```text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
```

The paper authors are credited in the citation and thank-you note; they are not represented as commit authors.

## Cleanup policy

The final remote must not retain `master`. Commit content is preserved; only the default branch name and commit attribution are normalized for the ICML collection.

# A one-shift test extending Hickerson and Kleber's criterion for translation invariant reductions

**Authors:** Haobo Ma, Wenlin Zhang

For Open Problem 0 of Hickerson and Kleber (1999, JIS Article 99.1.4, §4, after (4.2)), we extend their polynomial criterion to a one-shift test for reduction to zero by absolute differences of squares. For a nonempty multiset of k integers, every translate reduces to zero exactly when k is even and the specified translate admits a zero reduction of height at most k/2. Parity at each depth bounds the height, and a coefficient estimate determines the translate. We classify all such multisets through size six and show that eight is the smallest size of an asymmetric set of distinct integers with this property.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25568058](https://doi.org/10.5281/zenodo.25568058)
- Concept DOI: [https://doi.org/10.5281/zenodo.25568057](https://doi.org/10.5281/zenodo.25568057)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [hickerson-kleber-one-shift](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hickerson-kleber-one-shift?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A one-shift test extending Hickerson and Kleber's criterion for translation invariant reductions. Mathesis, version 1. https://doi.org/10.5281/zenodo.25568058

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc79bb363f1a6fb35ea597aa419415430412049b/D5/S3/Combinatorics/PolynomialTrees/HickersonKleberShiftZero.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc79bb363f1a6fb35ea597aa419415430412049b/D5/S3/Combinatorics/PolynomialTrees/HickersonKleberShiftZero.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc79bb363f1a6fb35ea597aa419415430412049b/D5/S3/Combinatorics/PolynomialTrees/HickersonKleberShiftZero.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.

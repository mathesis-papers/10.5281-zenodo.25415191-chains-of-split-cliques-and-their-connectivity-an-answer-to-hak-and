# Chains of split cliques and their connectivity: An answer to Hak and Kozerenko's Question 1

**Authors:** Haobo Ma, Wenlin Zhang

We answer the k=1 case of Question 1 in §7 of Hak and Kozerenko's Triameter, distance packings, and vertex connectivity (arXiv:2611.17259v1) by showing that a finite connected graph has triameter 4α−1 exactly when it consists of a central clique with three possibly empty chains of split cliques. A projection onto a triangle with attached paths gives a partition, and independent sets avoiding one part at a time force each part to be a clique. For a noncomplete graph of this form, vertex connectivity is the smallest maximum matching size over the interfaces between consecutive cliques.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25415192](https://doi.org/10.5281/zenodo.25415192)
- Concept DOI: [https://doi.org/10.5281/zenodo.25415191](https://doi.org/10.5281/zenodo.25415191)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [hak-kozerenko-2026-triameter-question-one](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hak-kozerenko-2026-triameter-question-one?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Chains of split cliques and their connectivity: An answer to Hak and Kozerenko's Question 1. Mathesis, version 3. https://doi.org/10.5281/zenodo.25415192

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6b8f8ac7e348407cbe2434a5ff8cdc860deda03d/D5/S3/Combinatorics/Graph/Triameter/CliqueChains.lean#L437) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6b8f8ac7e348407cbe2434a5ff8cdc860deda03d/D5/S3/Combinatorics/Graph/Triameter/CliqueChains.lean#L437) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.

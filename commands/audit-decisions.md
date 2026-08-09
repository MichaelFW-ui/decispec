---
description: "Audit Decision links, evidence locators, lifecycle, hashes, and plan coverage"
---

# Audit Decisions

Run the deterministic validator; do not substitute an LLM-only review for it.
If `$ARGUMENTS` is supplied, accept only `--spec <relative-directory>`,
`--format text|json`, and `--strict`; reject everything else and pass validated
arguments as separate process arguments.

```bash
python3 .specify/extensions/decispec/scripts/decispec.py audit --root . [validated arguments]
```

The command checks:

- Proposal and plan Decision links resolve to the declared record.
- Feature-local accepted/`needs-review` Decisions are covered by both artifacts.
- Brownfield Proposals have ready, sealed Recon with complete evidence locators,
  search coverage, a vertical slice, extension points, semantics, and no blocking
  Unknown.
- Required argumentation, precedent, new-surface, constraint-provenance, and
  evidence fields exist.
- Evidence paths stay inside the repository and exist in the working tree.
- Git revisions and historical evidence paths are inspectable when Git exists.
- Accepted Decision body hashes have not changed.
- Challenge and supersession relationships are bidirectional.
- Investigating/open Challenges, contradicted/missing evidence, and invalid
  statuses are visible.
- High-risk tasks are immediately followed by their `[Verify: Txxx]` falsification
  task when `tasks.md` exists.

Treat errors as blocking. Warnings are non-blocking during drafting, but run with
`--strict` at the implementation gate. Use `--format json` for CI.

After the deterministic audit, perform a semantic coverage review: locate every
Proposal sentence that makes a technical choice based on the existing system and
confirm it has an inline Decision link. Review warnings for normative
implementation language without `UR-*`, `EC-*`, or `D-*` provenance. Semantic
intent cannot be proven by a Markdown parser.

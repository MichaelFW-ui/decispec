---
description: "Audit Decision links, evidence locators, lifecycle, hashes, governance conflicts, and plan coverage"
---

# Audit Decisions

Run the deterministic validators; do not substitute an LLM-only review for them.
If `$ARGUMENTS` is supplied, accept only `--spec <relative-directory>`,
`--format text|json`, and `--strict`; reject everything else and pass validated
arguments as separate process arguments.

```bash
python3 .specify/extensions/decispec/scripts/decispec.py audit --root . [validated arguments]
python3 .specify/extensions/decispec/scripts/governance.py --root . [validated arguments]
```

The Decision validator checks:

- Proposal and plan Decision links resolve to the declared record.
- Feature-local accepted/`needs-review` Decisions are covered by both artifacts.
- Required argumentation sections and evidence fields exist.
- Evidence paths stay inside the repository and exist in the working tree.
- Git revisions and historical evidence paths are inspectable when Git exists.
- Accepted Decision body hashes have not changed.
- Challenge and supersession relationships are bidirectional.
- Open Challenges, contradicted/missing evidence, and invalid statuses are visible.

The governance validator additionally checks:

- Human Directive (`U-NNN`) and Objection (`O-NNN`) identities and lifecycle states.
- Directive authority is explicitly `human`.
- Objection targets and `objected_by` relationships are consistent.
- Resolved Objections have a final disposition and an explicit human ruling reference.
- Unresolved sovereign Objections are blocking rather than silently bypassed.

Treat errors as blocking. Warnings are non-blocking during drafting, but run with
`--strict` at the implementation gate. Use `--format json` for machine-readable
output from either validator.

After the deterministic audits, perform a semantic coverage review: locate every
Proposal sentence that makes a technical choice based on the existing system and
confirm it has an inline Decision link. Also check whether changed architecture or
evidence invalidates an assumption behind any active Human Directive. These
semantic steps cannot be proven by a Markdown parser.

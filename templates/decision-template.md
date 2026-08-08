---
id: D-XXX
status: draft
scope:
  - path/or/component
proposal: ../spec.md
evidence_base: WORKTREE
content_hash: pending
supersedes: []
superseded_by: []
depends_on: []
challenged_by: []
---

# D-XXX: Decision title

## Question

State one decision question. Keep one independently reversible decision per file.

## Decision

State the selected option and its boundary precisely.

## Existing-System Evidence

### E-001 — Evidence title

Type: observed

Path: `path/from/repository/root.ext`

Symbol: `Namespace.Type::Member`

Lines: `start-end`

Revision: `full-or-abbreviated-git-commit`

Claim: The narrow fact this evidence supports.

Observation:

Describe only what can be inspected directly at the cited source location.

Implication:

Explain the design consequence. If this goes beyond the source, label the claim
as `inferred`; if evidence is unavailable, label it `assumed`.

## Constraints

- C1. Constraint and its origin.

## Considered Options

### O-1 — Option name

Advantages:

- Benefit, with an Evidence or Constraint reference where applicable.

Disadvantages:

- Cost or failure mode, with an Evidence or Constraint reference where applicable.

Evidence supporting: E-XXX

Evidence against: E-XXX

### O-2 — Option name

Advantages:

- ...

Disadvantages:

- ...

Evidence supporting: E-XXX

Evidence against: E-XXX

## Rationale

### R-1 — Argument title

Claim type: inferred

Evidence: E-XXX

Argument: Connect the cited evidence and constraints to the selected option.

## Strongest Counterargument

Present the best version of the strongest alternative, including evidence that
supports it. Do not weaken it for convenience.

## Response

Answer the counterargument claim by claim. State any residual uncertainty.

## Rejected Alternatives

Record why each non-selected option lost and what change could make it viable.

## Risks

- Risk, likelihood/impact, mitigation, and owner or verification.

## Assumptions

- A-1 (`assumed`): assumption and how it will be tested.

## Uncertainties

- U-1: unresolved fact, consequence if wrong, and next evidence to collect.

## Revisit Conditions

- Re-open this decision if a concrete, observable condition occurs.

## Verification

- Evidence last read from the working tree on YYYY-MM-DD.
- Verification that proves implementation conforms to this decision.

<!--
When accepting the record, compute the immutable body hash with:
python3 .specify/extensions/decispec/scripts/decispec.py hash <file>
Place the printed value in content_hash. Relationship metadata may evolve without
changing this hash; changing the argument body requires a Challenge/new Decision.
-->

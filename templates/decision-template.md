---
id: D-XXX
status: draft
scope:
  - path/or/component
proposal: ../spec.md
recon: ../recon.md
recon_hash: pending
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

### C-001 — Constraint title

Origin: user-requirement | external-contract | constitution-policy | repository-invariant | accepted-decision | agent-proposed

Strength: hard | soft

Evidence: UR-XXX | EC-XXX | E-XXX | D-XXX | none

Constraint:

An `agent-proposed` constraint cannot be `hard`. A repository pattern is not a
hard constraint unless evidence shows that it is an invariant whose violation
would break existing behavior or a contract.

## Canonical Precedent

Recon evidence: RE-XXX

Closest existing implementation:

Entry point:

End-to-end execution path:

Extension points inspected:

Semantics provided by this path:

Reuse assessment:

State whether the selected option reuses, extends, composes with, subclasses,
reparents, configures, replaces, or bypasses the precedent. Treat
"canonical" as an inferred conclusion supported by Recon evidence, not as an
observation merely because one implementation was found.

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

## New Surface Area

Use `None: <reason>` when the selected option adds no architectural surface.
Otherwise create one block per new surface.

### S-001 — Surface title

Kind: manager | service | subsystem | component | pipeline | targeting-query | input | pickup | replication-network | other

Existing path:

Why extension is insufficient:

Shared semantics:

Divergent semantics:

Drift prevention:

Evidence: E-XXX | RE-XXX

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
- Re-open if implementation reveals a closer precedent, contradicting source
  evidence, or an unrecorded semantic cost of bypassing an existing path.

## Verification

- Evidence last read from the working tree on YYYY-MM-DD.
- Verification that proves implementation conforms to this decision.
- Verification that falsifies accidental bypass of preserved canonical semantics.

<!--
When accepting the record, compute the immutable body hash with:
python3 .specify/extensions/decispec/scripts/decispec.py hash <file>
Place the printed value in content_hash. Relationship metadata may evolve without
changing this hash; changing the argument body requires a Challenge/new Decision.
-->

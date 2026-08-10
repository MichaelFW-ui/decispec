# Evidence-backed Decision Protocol

The unit of governance is one technical question, not a feature and not an
entire architecture. A Proposal remains readable because it links contentious
claims to independently reviewable Decision Records.

## Artifact lifecycle

```text
Intent -> Proposal -> Decision discovery -> Investigation -> Audit
       -> Plan -> Tasks -> Implementation -> Reconciliation
```

Feature-local records live in `specs/<feature>/decisions/`. A stable constraint
that governs multiple features may be promoted to `docs/decisions/`; the old
record should link to the promoted or replacement record rather than disappear.

Decision statuses are `draft`, `proposed`, `accepted`, `needs-review`,
`superseded`, or `rejected`. Challenge statuses are `open` and `resolved`.
Resolved Challenge outcomes are `upheld`, `amended`, `superseded`, or
`withdrawn`.

## Human Directives and Objections

A Human Directive (`U-NNN`) records an explicit human-owned instruction or
constraint whose authority is above an ordinary technical Decision. Directives
may be feature-local under `specs/<feature>/directives/` or project-wide under
`docs/directives/`.

Directive statuses are `draft`, `active`, `amended`, `superseded`, and `retired`.
The front matter must declare `authority: human`. Agents may update relationship
metadata such as `objected_by`, but an agent must not silently rewrite an active
Directive or grant itself an exception.

An Objection (`O-NNN`) is the formal mechanism for reporting that current
evidence, architecture, behavior, or constraints materially conflict with a
Human Directive. Objections live in `specs/<feature>/objections/` or
`docs/objections/`.

Objection statuses are `draft`, `open`, `investigating`, `ready-for-ruling`,
`resolved`, and `withdrawn`. Final dispositions are `upheld`, `amended`,
`exception-granted`, `superseded`, `remanded`, or `withdrawn`; unresolved
Objections use `pending`.

An Objection must identify the invalidated assumption, provide evidence, present
credible directive-preserving alternatives, request the narrowest necessary
ruling, and steelman the directive. `risk_tier: sovereign` means implementation
in the affected scope remains blocked until the Objection is resolved by an
explicit human ruling. Agents may investigate and recommend; they may not
fabricate `ruling_ref` or treat agent consensus as human approval.

### Challenge versus Objection

- A **Challenge** contests an accepted technical Decision. It may result in a
  replacement Decision under the normal Decision lifecycle.
- An **Objection** contests the applicability or safety of a higher-authority
  Human Directive. Only a human ruling may amend, supersede, or grant an
  exception to that authority.

This distinction preserves both useful agent dissent and human sovereignty.

## Decision discovery rule

A claim needs a Decision link when all of these are true:

1. It selects or preserves a technical approach.
2. Another plausible implementation exists.
3. The choice relies on current code, architecture, behavior, constraints,
   ownership, or an established pattern.

Pure requirements and directly observable descriptions are not decisions. A
description becomes a decision when it is used to rule out an alternative.

## Epistemic labels

- `observed`: the cited source directly demonstrates the narrow claim.
- `inferred`: the claim follows from evidence plus stated reasoning.
- `assumed`: current evidence is insufficient; the record states how to test it.

Never upgrade an inference into an observation by changing the prose. Narrow the
claim or gather better evidence.

## Evidence identity and drift

Every evidence block records repository-relative path, symbol, line range, Git
revision, and a narrow claim. The revision preserves what the author saw; the
working-tree path reveals what exists now. Reconciliation classifies evidence as
`verified`, `stale`, `contradicted`, or `missing`.

Line numbers are navigation hints, not identity. Path + symbol + revision are the
durable locator. If a symbol disappears or no longer supports the claim, mark the
Decision `needs-review`; do not silently edit an accepted argument.

## No silent relitigation

An accepted Decision is a settled call. To reverse it:

1. Read its evidence, rationale, counterargument, and prior Challenges.
2. Create a Challenge with new evidence or a demonstrated reasoning defect.
3. Address each challenged rationale claim.
4. Resolve the Challenge as upheld, amended, superseded, or withdrawn.
5. For supersession, create a new Decision and maintain both relationship links.

The body hash makes unnoticed edits to accepted argumentation detectable while
leaving relationship fields in front matter free to evolve.

The same principle applies one level higher to Human Directives: changed facts
may justify an Objection, but they do not authorize silent disobedience.

## What is intentionally not recorded

Do not store private chain-of-thought, token-by-token deliberation, or an
exploration diary. Preserve the reviewable argument: question, evidence,
constraints, options, rationale, counterargument, response, assumptions,
uncertainties, risks, revisit conditions, objections, and human rulings.

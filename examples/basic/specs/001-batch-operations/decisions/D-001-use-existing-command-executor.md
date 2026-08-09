---
id: D-001
status: accepted
scope:
  - examples/basic/src
proposal: ../spec.md
recon: ../recon.md
recon_hash: sha256:87506c5a1fca808357e9ccd67224e02c7eac01b8d52e076661118c40f1c25635
evidence_base: WORKTREE
content_hash: sha256:8c51c8444852a829e56ee8e80f887de8243da992a024bda878814daa2b58c3ed
supersedes: []
superseded_by: []
depends_on: []
challenged_by: []
---

# D-001: Use the existing command executor

## Question

Should batch dispatch extend `CommandExecutor` or introduce a second owner?

## Decision

Add batch dispatch to the existing executor ownership boundary.

## Existing-System Evidence

### E-001 — Existing execution path owns validation

Type: observed

Path: `src/executor.py`

Symbol: `CommandExecutor.execute`

Lines: `5-7`

Revision: `WORKTREE`

Claim: The current execution entry point validates each command before running it.

Observation:

`execute` calls `validate` and only then calls the command's `run` method.

Implication:

Extending this class preserves the existing validation boundary; that ownership
conclusion is inferred from E-001 rather than directly stated by the source.

## Constraints

### C-001 — Preserve per-command validation

Origin: repository-invariant

Strength: hard

Evidence: E-001

Constraint: Every batch item must pass through current validation before running.

## Canonical Precedent

Recon evidence: RE-001

Closest existing implementation: `CommandExecutor.execute`

Entry point: `CommandExecutor.execute(command)`

End-to-end execution path: `execute -> validate -> command.run`

Extension points inspected: composition through the public scalar `execute` method

Semantics provided by this path: validation ordering and one dispatch owner

Reuse assessment: extend `CommandExecutor` and compose scalar `execute`; do not
bypass or replace the precedent

## Considered Options

### O-1 — Add a second batch executor

Advantages:

- Keeps scalar and batch code physically separate.

Disadvantages:

- Duplicates or bypasses the validation boundary shown by E-001.

Evidence supporting: none

Evidence against: E-001

### O-2 — Extend CommandExecutor

Advantages:

- Reuses the validation path shown by E-001.

Disadvantages:

- Increases the existing class surface.

Evidence supporting: E-001

Evidence against: none

## New Surface Area

None: the batch method extends the existing owner and calls the existing scalar
path rather than introducing a second architectural surface.

## Rationale

### R-1 — Preserve validation ownership

Claim type: inferred

Evidence: E-001

Argument: Extending the only observed validation path avoids creating a second
owner whose behavior could drift.

## Strongest Counterargument

A separate batch executor could isolate batching complexity and keep the scalar
class small.

## Response

The example batch operation only sequences scalar execution, so it does not yet
justify a second lifecycle. Revisit if batching gains independent transactions.

## Rejected Alternatives

The second executor is rejected because it creates duplicated ownership before a
distinct lifecycle exists.

## Risks

- The existing class may become too broad; monitor for batch-only state.

## Assumptions

- A-1 (`assumed`): batch execution needs no independent transaction lifecycle.

## Uncertainties

- U-1: failure semantics are intentionally omitted from this small example.

## Revisit Conditions

- Re-open if batch dispatch requires atomic rollback or independent scheduling.

## Verification

- Evidence last read from the working tree on 2026-08-08.
- Verify every batch item invokes `validate` before `run`.

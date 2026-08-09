---
status: draft
feature: ./spec.md
applicability: brownfield
evidence_base: WORKTREE
content_hash: pending
---

# System Reconnaissance

Reconnaissance is descriptive. It records current-system facts, evidence-backed
inferences, and unknowns; it does not select the implementation.

## Scope

Requested behavior being mapped:

Existing domains and ownership boundaries inspected:

## Evidence Register

### RE-001 — Evidence title

Type: observed

Path: `path/from/repository/root.ext`

Symbol: `Namespace.Type::Member`

Lines: `start-end`

Revision: `full-or-abbreviated-git-commit`

Claim: Narrow current-system fact supported by this location.

Observation:

Describe only what is directly inspectable. Put derived meaning in the relevant
section below, label it `inferred`, and cite this RE item.

## Closest Existing Precedent

| Candidate | Evidence | Why it is close | Authority signal | Confidence |
|-----------|----------|-----------------|------------------|------------|
| ... | RE-XXX | ... | callers/tests/framework ownership | high/medium/low |

Closest observed precedent:

Why it is the current best candidate (`inferred`):

Competing precedents inspected:

## Candidate Canonical Vertical Slice

Trace the closest precedent from entry point to final externally observable side
effect. Every row cites evidence; an incomplete slice remains an Unknown.

| Step | Evidence | Symbol / asset | Claim type | Narrow role |
|------|----------|----------------|------------|-------------|
| 1 | RE-XXX | `Namespace.Type::Member` | observed | ... |

End-to-end path (`inferred` from the rows above):

`Entry -> ... -> Final side effect`

## Existing Extension Points

| Extension point | Kind | Evidence | What it permits | Claim type |
|-----------------|------|----------|-----------------|------------|
| ... | virtual/delegate/event/Blueprint/interface/config/composition | RE-XXX | ... | observed/inferred |

## Preserved Semantics

| Semantic behavior | Evidence | Claim type | Where supplied |
|-------------------|----------|------------|----------------|
| ... | RE-XXX | observed/inferred | ... |

## Bypass Cost

This is an evidence-backed impact description, not a recommendation.

| Plausible bypass | Semantics duplicated, replaced, or lost | Evidence | Claim type | Confidence |
|------------------|------------------------------------------|----------|------------|------------|
| ... | ... | RE-XXX | inferred | high/medium/low |

## Unknowns

### U-001 — Unknown title

Impact: blocking | material | minor

Resolve by: before-decision | before-task | before-completion

Consequence if wrong:

Next evidence to collect:

## Search Coverage

Paths, symbols, and terms searched:

Callers, tests, assets, and configuration inspected:

Areas not inspected:

Negative evidence caveat:

Failure to find a precedent or hook is not proof that none exists.

## Decision Handoff

List unresolved choice questions without selecting an option.

- Q-001: ...

<!--
Set status to ready only when no blocking Unknown remains and the vertical slice,
extension points, preserved semantics, bypass cost, and search coverage are
reviewable. Compute content_hash with the decispec hash command. A Decision that
uses this Recon records the same hash in recon_hash.
-->

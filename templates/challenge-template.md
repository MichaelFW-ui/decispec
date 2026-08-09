---
id: C-XXX
target: D-XXX
status: open
outcome: pending
replacement: none
---

# C-XXX: Challenge title

Use this full template after an investigating Challenge has enough evidence for
formal assessment. For a low-cost implementation pause, start from
`challenge-stub-template.md` instead.

## Challenge

State exactly which settled call may now be wrong and why the challenge is being
opened. A changed preference is not new evidence.

## New Evidence

### EC-001 — New evidence title

Type: observed

Path: `path/from/repository/root.ext`

Symbol: `Namespace.Type::Member`

Lines: `start-end`

Revision: `full-or-abbreviated-git-commit`

Claim: The narrow fact this new evidence supports.

Observation:

Describe what is directly inspectable.

Implication:

Explain why this evidence changes or tests the original argument.

## Challenged Claims

### R-1 — Original argument title

Original claim:

Quote or accurately summarize the target Decision's claim.

Challenge:

Address the original reasoning directly.

Evidence: EC-XXX

Verdict: unchanged | weakened | refuted

## Alternative Proposed

Describe the replacement option, including its costs and migration implications.

## Strongest Defense of the Existing Decision

Present the strongest defense before assessing the challenge.

## Final Assessment

Compare the original and new evidence against the same constraints and criteria.

## Outcome

Use one of: `upheld`, `amended`, `superseded`, `withdrawn`. If superseded, create
the replacement Decision and update both directions of the relationship.

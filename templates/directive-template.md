---
id: U-XXX
status: draft
authority: human
scope:
  - path/or/component
strength: hard
content_hash: pending
objected_by: []
amended_by: []
---

# U-XXX: Human Directive title

## Directive

State the human-owned instruction or constraint precisely. Agents may cite and
object to this directive, but may not rewrite its meaning or grant themselves an
exception.

## Intent

Explain the outcome or invariant this directive protects.

## Assumptions

- A-1: State a premise that makes the directive practical under the current
  architecture or environment.

## Rebuttal Triggers

- Observable condition that should cause an agent to re-check whether an
  assumption still holds.

## Scope and Exceptions

State the exact scope. Record only exceptions explicitly granted by a human
ruling; do not infer exceptions from implementation convenience.

## Verification

Describe how a reviewer can tell whether implementation remains inside the
approved boundary.

<!--
When activating a Directive, seal its body with:
python3 .specify/extensions/decispec/scripts/decispec.py hash <file>
Relationship metadata may evolve. Changing the directive body requires an
explicit human amendment/ruling rather than a silent edit.
-->

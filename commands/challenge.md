---
description: "Challenge a settled Decision with explicit evidence and burden of proof"
---

# Challenge a Decision

Use `$ARGUMENTS` to identify the target Decision and proposed objection.

## Procedure

1. Resolve and read the target Decision, all of its Evidence and Rationale items,
   its dependencies, replacement history, and every prior Challenge.
2. State what changed: new source evidence, a falsified assumption, a triggered
   revisit condition, a changed constraint, or a concrete reasoning defect. A
   newly preferred style is insufficient.
3. Allocate the next unused `C-NNN` in the feature and copy
   `.specify/extensions/decispec/templates/challenge-template.md` to
   `challenges/C-NNN-short-title.md`.
4. Add new evidence using the same path + symbol + lines + revision discipline as
   a Decision. Address each affected `R-*` claim and give it a verdict.
5. Steelman the existing Decision before the final assessment.
6. Add `C-NNN` to the target's `challenged_by` list. Resolve with exactly one
   outcome:
   - `upheld`: retain the Decision unchanged.
   - `amended`: clarify non-decisive metadata; do not rewrite accepted reasoning.
   - `superseded`: create a replacement Decision and set both `supersedes` and
     `superseded_by` links.
   - `withdrawn`: preserve the Challenge and explain why it was withdrawn.
7. An open Challenge or a contradicted/missing evidence item puts the target into
   `needs-review` until resolved.
8. Run `/speckit.decispec.audit-decisions` and resolve every structural
   error.

Never erase the losing argument or edit history into apparent consensus.

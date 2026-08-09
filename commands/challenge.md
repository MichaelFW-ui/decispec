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
3. During implementation, minimize the cost of stopping bad work. Allocate the
   next `C-NNN`, copy `challenge-stub-template.md`, set status `investigating`,
   record contradictory evidence and affected tasks, add the backlink, set the
   target to `needs-review`, and pause the affected work. This is enough to stop;
   do not delay the pause while writing the full argument.
4. When investigation is ready for adjudication, expand the record using
   `challenge-template.md` and set status `open`.
5. Add new evidence using the same path + symbol + lines + revision discipline as
   a Decision. Address each affected `R-*` claim and give it a verdict.
6. Steelman the existing Decision before the final assessment.
7. Resolve with exactly one
   outcome:
   - `upheld`: retain the Decision unchanged.
   - `amended`: clarify non-decisive metadata; do not rewrite accepted reasoning.
   - `superseded`: create a replacement Decision and set both `supersedes` and
     `superseded_by` links.
   - `withdrawn`: preserve the Challenge and explain why it was withdrawn.
8. An investigating/open Challenge or a contradicted/missing evidence item puts
   the target into `needs-review` until resolved.
9. Run `/speckit.decispec.audit-decisions` and resolve every structural
   error.

Never erase the losing argument or edit history into apparent consensus.

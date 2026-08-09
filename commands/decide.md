---
description: "Investigate and record one evidence-backed technical decision"
---

# Decide

Create or complete one Decision Record. `$ARGUMENTS` may name a question,
Proposal claim, or draft Decision.

## Non-negotiable rules

1. One independently reversible question per Decision file.
2. Read the Proposal, relevant durable Decisions in `docs/decisions/`, the
   current implementation, and applicable `recon.md` before choosing an option.
3. A brownfield Decision is not ready until Recon is `ready`, its closest
   precedent and vertical slice are supported, and no blocking Unknown remains.
4. Existing accepted Decisions are settled calls under the evidence available
   when accepted. Reuse them or open a Challenge; never silently relitigate them.
5. Classify material claims as `observed`, `inferred`, or `assumed`.
6. Every `observed` claim needs repository-relative path, symbol, line range, Git
   revision, and a narrow claim. A line number alone is not durable evidence.
7. Every new architectural surface must compare itself with the closest existing
   path and explain why extension is insufficient and how drift is prevented.
8. Preserve structured argumentation, not private reasoning or an exploration
   diary.

## Procedure

1. Resolve the active feature directory. Prefer the current Spec Kit feature;
   otherwise use the single feature under `specs/` that is not complete. Stop if
   the target is genuinely ambiguous.
2. Read `spec.md` (the Proposal; `proposal.md` is also supported), applicable
   `recon.md`, its existing Decision links, every Decision in the feature, and
   relevant durable Decisions.
3. For brownfield work, verify the Recon eligibility gate. If Recon is missing,
   draft, stale, or incomplete, run the Recon command before deciding.
4. Restate the question and identify at least two plausible options. Begin with
   the precedent candidates in Recon, then inspect execution paths, ownership,
   callers, tests, contracts, extension points, and failure behavior.
5. For every bypass option, list the semantics it duplicates, replaces, or loses.
6. Allocate the next unused `D-NNN` in the feature. Copy
   `.specify/extensions/decispec/templates/decision-template.md` to
   `decisions/D-NNN-short-title.md` and complete every section.
7. Record the Recon path and its current content hash. For greenfield work use
   `recon: none` and `recon_hash: none`, and explain the negative precedent search.
8. For each important argument, cite `E-*`, `RE-*`, a stated constraint, or label it
   `assumed`. Keep observations narrower than their implications.
9. Steelman the strongest rejected option. Record its advantages, disadvantages,
   risks, and the condition that would make it preferable.
10. Add an inline relative `[D-NNN](...)` link exactly where the Proposal makes the
   choice, then add/update its Decision Index row.
11. Leave status `draft` while evidence or review is incomplete. To accept it,
   compute the body hash and set `content_hash`:

   ```bash
   python3 .specify/extensions/decispec/scripts/decispec.py hash specs/<feature>/decisions/D-NNN-short-title.md
   ```

12. Run the audit and fix every error:

   ```bash
   python3 .specify/extensions/decispec/scripts/decispec.py audit --root . --spec specs/<feature>
   ```

## Completion report

Report the Decision link, selected option, precedent considered, new surface
area, strongest counterargument, evidence confidence, unresolved uncertainties,
and audit result.

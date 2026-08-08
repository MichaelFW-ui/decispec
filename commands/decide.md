---
description: "Investigate and record one evidence-backed technical decision"
---

# Decide

Create or complete one Decision Record. `$ARGUMENTS` may name a question,
Proposal claim, or draft Decision.

## Non-negotiable rules

1. One independently reversible question per Decision file.
2. Read the Proposal, relevant durable Decisions in `docs/decisions/`, and the
   current implementation before choosing an option.
3. Existing accepted Decisions are settled calls. Reuse them or open a Challenge;
   never silently relitigate them.
4. Classify material claims as `observed`, `inferred`, or `assumed`.
5. Every `observed` claim needs repository-relative path, symbol, line range, Git
   revision, and a narrow claim. A line number alone is not durable evidence.
6. Preserve structured argumentation, not private reasoning or an exploration
   diary.

## Procedure

1. Resolve the active feature directory. Prefer the current Spec Kit feature;
   otherwise use the single feature under `specs/` that is not complete. Stop if
   the target is genuinely ambiguous.
2. Read `spec.md` (the Proposal; `proposal.md` is also supported), its existing
   Decision links, every Decision in the feature, and relevant durable Decisions.
3. Restate the question and identify at least two plausible options. Search the
   codebase for execution paths, ownership, callers, tests, contracts, and failure
   behavior that can discriminate between them.
4. Allocate the next unused `D-NNN` in the feature. Copy
   `.specify/extensions/decispec/templates/decision-template.md` to
   `decisions/D-NNN-short-title.md` and complete every section.
5. For each important argument, cite `E-*`, a stated constraint, or label it
   `assumed`. Keep observations narrower than their implications.
6. Steelman the strongest rejected option. Record its advantages, disadvantages,
   risks, and the condition that would make it preferable.
7. Add an inline relative `[D-NNN](...)` link exactly where the Proposal makes the
   choice, then add/update its Decision Index row.
8. Leave status `draft` while evidence or review is incomplete. To accept it,
   compute the body hash and set `content_hash`:

   ```bash
   python3 .specify/extensions/decispec/scripts/decispec.py hash specs/<feature>/decisions/D-NNN-short-title.md
   ```

9. Run the audit and fix every error:

   ```bash
   python3 .specify/extensions/decispec/scripts/decispec.py audit --root . --spec specs/<feature>
   ```

## Completion report

Report the Decision link, selected option, strongest counterargument, evidence
confidence, unresolved uncertainties, and audit result.

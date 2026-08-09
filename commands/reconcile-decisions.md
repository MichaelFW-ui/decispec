---
description: "Re-read evidence and reconcile accepted Decisions with implementation"
---

# Reconcile Decisions

Reconcile the active feature after implementation, or the scope named by
`$ARGUMENTS`.

1. Run the deterministic audit first. Preserve its output.
2. Read applicable Recon and every accepted or `needs-review` Decision linked by
   the Proposal and plan. If Recon changed materially, compare its current hash
   with each Decision's accepted `recon_hash`.
3. For each Evidence item, inspect both views:
   - the recorded revision (`git show <revision>:<path>`), representing what the
     decision author saw;
   - the current working tree, representing the implementation now.
4. Classify current evidence:
   - `verified`: the current source still supports the claim;
   - `stale`: the locator changed, but the claim remains supported elsewhere;
   - `contradicted`: current source conflicts with the claim;
   - `missing`: the evidence cannot be inspected.
5. Verify the implementation against the Decision's constraints, risks, and
   Verification section. Evidence existence alone does not prove conformance.
6. Refresh navigation-only metadata for stale evidence. Do not rewrite the body
   of an accepted Decision to conceal a material change.
7. If Recon or an accepted argument no longer holds, set `status: needs-review`
   and create an investigating Challenge immediately. If implementation
   intentionally changed the choice, resolve by superseding it with a new
   Decision.
8. Re-run the audit with `--strict` and report each Decision as VERIFIED, STALE,
   CHALLENGED, or INVALID, with the exact evidence IDs responsible.

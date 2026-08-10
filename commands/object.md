---
description: "Raise an evidence-backed Objection to a human-owned Directive"
---

# Object to a Human Directive

Use `$ARGUMENTS` to identify the target `U-NNN` Directive and the concrete conflict.

## Procedure

1. Read the target Directive, its intent, assumptions, rebuttal triggers, scope,
   prior Objections, related Decisions, and current source evidence.
2. Confirm this is an authority conflict rather than a normal disagreement with an
   accepted technical Decision. Use `/speckit.decispec.challenge` for the latter.
3. Try to find a clean compliant implementation before asking for an exception.
   An Objection exists to surface a material conflict, not to reward rebellion.
4. Allocate the next unused `O-NNN` and copy
   `.specify/extensions/decispec/templates/objection-template.md` into the feature's
   `objections/` directory.
5. Record the invalidated assumption, direct evidence, credible directive-preserving
   alternatives, and the smallest requested ruling.
6. Steelman the existing Directive. Preserve residual uncertainty.
7. Add the Objection ID to the Directive's `objected_by` relationship metadata.
8. Leave `disposition: pending` and `ruling_ref: pending` until a human actually
   rules. An agent must never fabricate sovereign approval.
9. Run both deterministic audits:

```bash
python3 .specify/extensions/decispec/scripts/decispec.py audit --root . [validated arguments]
python3 .specify/extensions/decispec/scripts/governance.py --root . [validated arguments]
```

An unresolved `risk_tier: sovereign` Objection is blocking for the affected scope.

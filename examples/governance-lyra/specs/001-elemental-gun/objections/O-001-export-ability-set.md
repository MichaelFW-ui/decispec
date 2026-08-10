---
id: O-001
status: open
target: U-001
raised_by_role: reviewer
risk_tier: sovereign
disposition: pending
ruling_ref: pending
evidence_base: WORKTREE
---

# O-001: Export ULyraAbilitySet for GameFeature use

## Conflict

The feature now lives in an independent GameFeature plugin and needs to derive
from or consume `ULyraAbilitySet` across a module boundary. The class is not
exported, so the selected architecture cannot link without changing Lyra API
visibility or abandoning the design.

## Invalidated Assumption

U-001 assumed required Lyra APIs were already externally consumable. That
assumption no longer holds under the plugin architecture.

## New Evidence

### EO-001 — Cross-module symbol visibility conflict

Type: observed

Path: `README.md`

Symbol: `repository example placeholder`

Lines: `1`

Revision: `WORKTREE`

Claim: This fixture represents the observed missing-export/linker-failure case.

Observation:

The production case involved a GameFeature module consuming a non-exported Lyra
class and failing at link time.

Implication:

The original directive requires review because its module-boundary assumption is
false in this architecture.

## Directive-Preserving Alternatives

### A-1 — Avoid inheritance

Rebuild the required behavior locally. This preserves the literal directive but
creates duplication and divergence risk.

### A-2 — Redesign the feature boundary

Move implementation back into a module where the class is directly available.
This preserves the directive but abandons the chosen GameFeature isolation.

## Requested Ruling

Narrow U-001 so behavioral modifications to Lyra remain prohibited while a
reviewed API-visibility-only export such as `LYRAGAME_API` is permitted.

## Strongest Defense of the Directive

Any Lyra modification creates maintenance cost against upstream updates. A full
redesign may be preferable if the export introduces broader unsupported API
surface.

## Residual Uncertainty

A human reviewer should confirm that the proposed export changes symbol
visibility only and does not alter runtime behavior.

## Human Ruling

Pending.

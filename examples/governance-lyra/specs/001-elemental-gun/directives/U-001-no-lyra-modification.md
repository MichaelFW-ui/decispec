---
id: U-001
status: active
authority: human
scope:
  - Plugins/GameFeatures/ElementalGun
strength: hard
content_hash: pending
objected_by:
  - O-001
amended_by: []
---

# U-001: Do not modify Lyra core

## Directive

Do not modify Lyra core while implementing the ElementalGun feature.

## Intent

Keep the feature isolated from upstream Lyra behavior changes.

## Assumptions

- A-1: Required Lyra APIs are already consumable across module boundaries.

## Rebuttal Triggers

- A linker failure is caused by symbol visibility.
- A required Lyra API is private or non-exported.
- Preserving the directive would require duplicating substantial Lyra behavior.

## Scope and Exceptions

No exception exists while O-001 remains unresolved.

## Verification

Review the changed paths and any human ruling associated with O-001.

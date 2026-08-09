<!-- decispec preamble -->

## Decision-aware Task Contract (MANDATORY)

Read the Proposal, applicable Recon, plan, and all linked Decisions before
generating tasks. A task that implements or verifies a settled choice MUST carry
its `[D-XXX]` link. Do not generate work that contradicts an accepted Decision;
open a Challenge first.

Mark architecture-sensitive integration work with `[Risk: high]`. Immediately
follow each such task with the cheapest executable falsification task, marked
`[Verify: Txxx]` using the implementation task ID. The verification must state
what evidence would falsify the architecture and cover relevant canonical path,
framework-owned data, callbacks, lifecycle, prediction, or network behavior.

{CORE_TEMPLATE}

<!-- decispec completion gate -->

Ensure the task list includes explicit Decision verification, valid adjacent
`[Verify: Txxx]` pairs, and an end-of-feature reconciliation task. The mandatory
after-implement hook executes reconciliation; do not schedule a duplicate run.

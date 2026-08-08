<!-- decispec preamble -->

## Decision-aware Task Contract (MANDATORY)

Read the Proposal, plan, and all linked Decisions before generating tasks. A task
that implements or verifies a settled choice MUST carry its `[D-XXX]` link. Do
not generate work that contradicts an accepted Decision; open a Challenge first.

{CORE_TEMPLATE}

<!-- decispec completion gate -->

Ensure the task list includes explicit verification for Decision constraints and
an end-of-feature `__SPECKIT_COMMAND_DECISPEC_RECONCILE_DECISIONS__` task.

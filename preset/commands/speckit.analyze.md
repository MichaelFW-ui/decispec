<!-- decispec preamble -->

## Decision Analysis Contract (MANDATORY)

In addition to the core cross-artifact analysis, inspect Decision coverage and
integrity. Run `__SPECKIT_COMMAND_DECISPEC_AUDIT_DECISIONS__`, then check
semantically for Proposal choices that rely on the existing system but lack an
inline Decision link.

{CORE_TEMPLATE}

<!-- decispec completion gate -->

Report unlinked choices, unsupported `observed` claims, missing options,
unanswered counterarguments, unreflected plan consequences, open Challenges,
and implementation tasks that contradict accepted Decisions. Deterministic audit
errors are CRITICAL; semantic gaps are HIGH.

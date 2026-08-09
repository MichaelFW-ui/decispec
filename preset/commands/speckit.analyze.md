<!-- decispec preamble -->

## Decision Analysis Contract (MANDATORY)

In addition to the core cross-artifact analysis, inspect Decision coverage and
integrity. Run `__SPECKIT_COMMAND_DECISPEC_AUDIT_DECISIONS__`, then check
semantically for Proposal choices that rely on the existing system but lack an
inline Decision link.

For brownfield work, inspect Recon readiness and whether the closest precedent,
vertical slice, extension points, preserved semantics, bypass costs, and search
gaps are credible. Compare every new architectural surface with the existing
path. Report an unexplained parallel path or unattributed normative
implementation constraint as HIGH.

{CORE_TEMPLATE}

<!-- decispec completion gate -->

Report unlinked choices, unsupported `observed` claims, missing options,
unanswered counterarguments, unreflected plan consequences, open Challenges,
investigating Challenges, invalid verification pairs, unjustified parallel paths,
and implementation tasks that contradict accepted Decisions. Deterministic audit
errors are CRITICAL; semantic gaps are HIGH.

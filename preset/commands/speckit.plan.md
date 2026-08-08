<!-- decispec preamble -->

## Decision Gate (MANDATORY)

Before planning, run `__SPECKIT_COMMAND_DECISPEC_AUDIT_DECISIONS__` and
read every linked Decision. Accepted records are settled constraints. If the plan
needs to reverse one, invoke `__SPECKIT_COMMAND_DECISPEC_CHALLENGE__`
before continuing. Do not silently choose a rejected option.

{CORE_TEMPLATE}

<!-- decispec completion gate -->

The final plan MUST link every feature-local accepted or `needs-review` Decision,
map the selected option to concrete implementation consequences, and turn risks,
uncertainties, revisit conditions, and verification clauses into plan work. Run
the deterministic audit again before reporting success.

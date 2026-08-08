## Decision Conformance *(mandatory)*

Before finalizing the plan:

- Run `/speckit.decispec.audit-decisions` and resolve every error.
- Read every Decision linked by the Proposal; do not silently reconsider an
  accepted decision.
- Link every accepted or `needs-review` Decision used by the plan.
- Map implementation steps to the relevant Decision IDs and evidence IDs.
- Turn uncertainty, risk, revisit, and verification clauses into explicit tasks.
- If implementation requires reversing a settled call, stop planning and create
  a Challenge with `/speckit.decispec.challenge`.

### Decision Implementation Map

| Decision | Plan consequence | Verification |
|----------|------------------|--------------|
| [D-XXX](./decisions/D-XXX-short-title.md) | [components/interfaces affected] | [test or inspection] |

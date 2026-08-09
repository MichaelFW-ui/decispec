## Decision Conformance *(mandatory)*

Before finalizing the plan:

- Run `/speckit.decispec.audit-decisions` and resolve every error.
- Read every Decision linked by the Proposal; do not silently reconsider an
  accepted decision.
- For brownfield work, read ready Recon and record the Recon hash used by the
  plan. Review any drift before implementation.
- Link every accepted or `needs-review` Decision used by the plan.
- Map implementation steps to the relevant Decision IDs and evidence IDs.
- Turn uncertainty, risk, revisit, and verification clauses into explicit tasks.
- If implementation requires reversing a settled call, stop planning and create
  a Challenge with `/speckit.decispec.challenge`.
- Inventory new architectural surfaces and compare each with the closest existing
  path; link the Decision that justifies any parallel path.

Recon hash: `sha256:...` | not-applicable

### Decision Implementation Map

| Decision | Plan consequence | Verification |
|----------|------------------|--------------|
| [D-XXX](./decisions/D-XXX-short-title.md) | [components/interfaces affected] | [test or inspection] |

### Parallel Path Review

| Existing path | Proposed path | Why coexistence is necessary | Shared/divergent semantics | Drift prevention | Decision |
|---------------|---------------|------------------------------|----------------------------|------------------|----------|
| ... | ... | ... | ... | ... | [D-XXX](...) |

Use `None: <reason>` when no parallel path is proposed.

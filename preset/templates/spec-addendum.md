## Decision Discovery *(mandatory)*

### System Context

Applicability: brownfield | greenfield

Recon: [System Reconnaissance](./recon.md) | not-applicable

Rationale:

Brownfield means the change extends, integrates with, replaces, or depends on an
existing execution path. It requires ready Recon before technical Decisions.

Treat this specification as the feature **Proposal**. Every technical choice that
depends on existing code, architecture, behavior, constraints, ownership, or an
established implementation pattern MUST be an inline Markdown link to one
Decision Record under `./decisions/` (or a durable record under
`docs/decisions/`).

A sentence such as “reuse the existing execution subsystem” is a decision when
another plausible design could introduce a manager, service, component, or
parallel execution path. Replace the unsupported choice with, for example:

```markdown
Batch operations reuse the editor execution subsystem
[D-004](./decisions/D-004-use-editor-execution-subsystem.md).
```

Do not use “the existing system already …” as design justification unless the
linked Decision contains inspectable source evidence. Classify every material
claim as `observed`, `inferred`, or `assumed`. Use
`/speckit.decispec.decide` to investigate missing records. Do not save
private model thought or exploratory monologue; save the structured argument.

### Decision Index

| Decision | Proposal claim | Status |
|----------|----------------|--------|
| [D-XXX](./decisions/D-XXX-short-title.md) | [claim supported by this record] | draft |

If no technical choice depends on the existing system, state why under this
heading instead of deleting it.

<!-- decispec preamble -->

## Reconnaissance and Decision Discovery Contract (MANDATORY)

While producing the specification, treat `spec.md` as the Proposal. Distinguish
requirements and observations from technical choices. Every choice that relies
on existing code, architecture, behavior, constraints, ownership, or established
patterns MUST be an inline link to an independent Decision Record.

After the core command has established the feature directory and before accepting
technical Decisions:

1. Add the System Context block and classify the change as `brownfield` or
   `greenfield`. For brownfield work, create or refresh `recon.md` with
   `__SPECKIT_COMMAND_DECISPEC_RECON__` before accepting a technical Decision.
2. Read relevant code and durable records under `docs/decisions/`.
3. For every proposed-change sentence, ask whether a plausible alternative exists
   and whether the sentence chooses among alternatives using the existing system.
4. Reuse an applicable accepted Decision or invoke
   `__SPECKIT_COMMAND_DECISPEC_DECIDE__`. Do not invent implementation
   rationale inside the Proposal.
5. Attribute normative implementation language to a `UR-*`/`FR-*` user
   requirement, `EC-*` external contract, or accepted `[D-*]` Decision. An
   unattributed `MUST`, `shall`, `only`, `independent`, `directly`, or “do not
   modify” style restriction is not proven merely because it sounds prudent.
6. Use `observed`, `inferred`, and `assumed` precisely. Never present an inference
   as something the code directly proves.
7. Keep the Proposal clean: one-sentence choices link to the complete argument.

{CORE_TEMPLATE}

<!-- decispec completion gate -->

Before reporting success, ensure every Decision link resolves, the Decision Index
and System Context are current, applicable Recon is ready, and the deterministic
audit passes. Semantically scan for unlinked choices, unjustified parallel paths,
and normative implementation claims; the validator only identifies candidates.

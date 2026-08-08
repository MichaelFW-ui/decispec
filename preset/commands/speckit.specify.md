<!-- decispec preamble -->

## Decision Discovery Contract (MANDATORY)

While producing the specification, treat `spec.md` as the Proposal. Distinguish
requirements and observations from technical choices. Every choice that relies
on existing code, architecture, behavior, constraints, ownership, or established
patterns MUST be an inline link to an independent Decision Record.

Before completing the command:

1. Read relevant code and durable records under `docs/decisions/`.
2. For every proposed-change sentence, ask whether a plausible alternative exists
   and whether the sentence chooses among alternatives using the existing system.
3. Reuse an applicable accepted Decision or invoke
   `__SPECKIT_COMMAND_DECISPEC_DECIDE__`. Do not invent implementation
   rationale inside the Proposal.
4. Use `observed`, `inferred`, and `assumed` precisely. Never present an inference
   as something the code directly proves.
5. Keep the Proposal clean: one-sentence choices link to the complete argument.

{CORE_TEMPLATE}

<!-- decispec completion gate -->

Before reporting success, ensure every Decision link resolves, the Decision Index
is current, and the deterministic audit passes. A semantic scan for unlinked
technical choices is still required because the validator cannot infer prose
meaning.

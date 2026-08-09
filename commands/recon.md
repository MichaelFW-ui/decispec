---
description: "Map the existing system and prove decision readiness before selecting an implementation"
---

# Recon

Create or refresh `recon.md` for one feature. Reconnaissance is descriptive
evidence. It establishes what the current system does before a Decision may
prescribe what the new system should do.

## Non-negotiable rules

1. Do not select a solution. Avoid `should`, implementation `MUST`, and other
   prescriptive architecture language.
2. Find the closest working precedents and trace the best candidate vertically
   from entry point to final side effect. Calling it canonical is an inference
   that requires authority signals such as callers, tests, framework ownership,
   or durable Decisions.
3. Inspect extension points before replacement paths: inheritance, virtual/native
   hooks, delegates, events, interfaces, Blueprint hooks, data assets,
   configuration, composition, and existing subsystem APIs.
4. Record existing semantics and evidence-backed bypass costs, including
   validation, state, lifecycle, prediction, replication, caching, error handling,
   effects, and observability where relevant.
5. Record directly inspected facts as `RE-*` evidence with path, symbol, lines,
   revision, and a narrow claim. Label derived conclusions `inferred` and cite the
   supporting `RE-*`; put unresolved facts under Unknowns.
6. If no close precedent is found, record search coverage and negative evidence.
   Failure to find something is not proof that it does not exist.

## Procedure

1. Resolve the active feature after Spec Kit has created its directory. Read the
   Proposal only for requested behavior and boundaries; do not treat its technical
   choices as evidence.
2. Read relevant durable Decisions under `docs/decisions/`.
3. Search for candidate precedents and trace callers, ownership, assets,
   configuration, tests, contracts, failure behavior, and final side effects.
4. Copy `.specify/extensions/decispec/templates/recon-template.md` to
   `specs/<feature>/recon.md` and complete every required section.
5. Keep status `draft` while the vertical slice is incomplete or a blocking
   Unknown remains. Set `ready` only after computing `content_hash` with the
   Decispec `hash` command.
6. Hand choice questions to the Decide command. Do not answer them in Recon.

## Completion report

Report the Recon path and status, closest precedent candidate, vertical slice,
extension points, preserved semantics, bypass costs, search gaps, and Unknowns.

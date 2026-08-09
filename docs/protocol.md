# Evidence-backed Decision Protocol

The unit of governance is one technical question, not a feature and not an
entire architecture. A Proposal remains readable because it links contentious
claims to independently reviewable Decision Records.

## Artifact lifecycle

```text
Intent -> Proposal draft -> System Reconnaissance -> Decision discovery
       -> Investigation -> Audit -> Plan -> Tasks
       -> Guarded Implementation -> Reconciliation
```

Feature-local records live in `specs/<feature>/decisions/`. A stable constraint
that governs multiple features may be promoted to `docs/decisions/`; the old
record should link to the promoted or replacement record rather than disappear.

Recon statuses are `draft`, `ready`, and `stale`. Decision statuses are `draft`,
`proposed`, `accepted`, `needs-review`, `superseded`, or `rejected`. Challenge
statuses are `investigating`, `open`, and `resolved`.
Resolved Challenge outcomes are `upheld`, `amended`, `superseded`, or
`withdrawn`.

## Artifact roles

- Recon is descriptive and refreshable. It records `observed` facts,
  evidence-backed `inferred` system meaning, and explicit Unknowns. It cannot
  select the implementation.
- A Decision is normative and sealed when accepted. It selects one option under a
  specific Recon and evidence snapshot.
- Plan and Tasks operationalize accepted Decisions. They do not silently create
  new architecture.
- Challenge is the only route for changing a settled call. Reconciliation checks
  implementation and current evidence against the accepted record.

## Decision eligibility for brownfield work

A Proposal declares its System Context as `brownfield` or `greenfield`.
Brownfield work requires `recon.md` before a non-draft Decision. Recon becomes
`ready` only when:

1. The closest working precedents and competing candidates were inspected.
2. The best candidate is traced from entry point to final side effect.
3. Existing extension points and framework-owned semantics are recorded.
4. Plausible bypass costs and search coverage are visible.
5. No Unknown with `Impact: blocking` remains.
6. Evidence uses repository path, symbol, lines, revision, and a narrow claim.

Calling a precedent canonical is an inferred conclusion, not an observed fact.
The Decision records the Recon body hash it used; Recon drift therefore reopens
the eligibility question instead of silently changing the accepted basis.

## Decision discovery rule

A claim needs a Decision link when all of these are true:

1. It selects or preserves a technical approach.
2. Another plausible implementation exists.
3. The choice relies on current code, architecture, behavior, constraints,
   ownership, or an established pattern.

Pure requirements and directly observable descriptions are not decisions. A
description becomes a decision when it is used to rule out an alternative.

## Epistemic labels

- `observed`: the cited source directly demonstrates the narrow claim.
- `inferred`: the claim follows from evidence plus stated reasoning.
- `assumed`: current evidence is insufficient; the record states how to test it.

Never upgrade an inference into an observation by changing the prose. Narrow the
claim or gather better evidence.

## Evidence identity and drift

Every evidence block records repository-relative path, symbol, line range, Git
revision, and a narrow claim. The revision preserves what the author saw; the
working-tree path reveals what exists now. Reconciliation classifies evidence as
`verified`, `stale`, `contradicted`, or `missing`.

Line numbers are navigation hints, not identity. Path + symbol + revision are the
durable locator. If a symbol disappears or no longer supports the claim, mark the
Decision `needs-review`; do not silently edit an accepted argument.

## No silent relitigation

An accepted Decision is a settled call. To reverse it:

1. Read its evidence, rationale, counterargument, and prior Challenges.
2. Create a Challenge with new evidence or a demonstrated reasoning defect.
3. Address each challenged rationale claim.
4. Resolve the Challenge as upheld, amended, superseded, or withdrawn.
5. For supersession, create a new Decision and maintain both relationship links.

The body hash makes unnoticed edits to accepted argumentation detectable while
leaving relationship fields in front matter free to evolve.

An implementation discovery may first create an `investigating` Challenge. This
low-cost state requires only the target, contradictory evidence, affected tasks,
and why work paused. It blocks strict completion but does not require the full
rebuttal before the Agent stops unsafe work. Promotion to `open` requires the
complete Challenge argument.

## Constraint provenance and architectural surface

Each constraint records `Origin`, `Strength`, `Evidence`, and the constraint
itself. Origins are user requirement, external contract, constitution/policy,
repository invariant, accepted Decision, or agent proposal. An agent proposal can
never be hard without a separate Decision. A repository pattern is not a hard
constraint unless evidence shows that violating it breaks behavior or a contract.

Every new manager, service, subsystem, component, pipeline, targeting/query,
input, pickup, or replication/network path is a reviewable surface. The Decision
records the existing path, why extension is insufficient, shared and divergent
semantics, and drift prevention. Parallel paths are permitted, but never free.

## Implementation as evidence

Accepted Decisions bind implementation under the evidence available when they
were accepted. Implementation produces new source and runtime evidence. A closer
precedent, contradiction, falsified assumption, unjustified parallel path, invalid
constraint, lost framework semantic, or failed conformance probe pauses the
affected task and opens an investigating Challenge.

High-risk integration tasks use `[Risk: high]` and are immediately followed by a
`[Verify: Txxx]` task that states `Falsifies:` and `Expected:`. The goal is to
disprove a bad architecture at the cheapest executable boundary, not merely show
that the happy path runs.

## What is intentionally not recorded

Do not store private chain-of-thought, token-by-token deliberation, or an
exploration diary. Preserve the reviewable argument: question, evidence,
constraints, options, rationale, counterargument, response, assumptions,
uncertainties, risks, and revisit conditions.

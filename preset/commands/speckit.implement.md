<!-- decispec preamble -->

## Implementation Evidence Guard (MANDATORY)

Implementation is an evidence-producing phase. Before changing code, read the
Proposal, applicable `recon.md`, plan, tasks, and every linked Decision. Run the
`__SPECKIT_COMMAND_DECISPEC_AUDIT_DECISIONS__` command with `--strict`; do not
begin with an invalid or stale evidence base, an unresolved Challenge, or a
brownfield feature lacking ready Recon.

Accepted Decisions are binding under the evidence available when accepted. They
are not permission to ignore stronger evidence discovered during implementation.
Pause the affected task and invoke
`__SPECKIT_COMMAND_DECISPEC_CHALLENGE__` to create an `investigating`
Challenge before continuing that task when newly inspected code or runtime
behavior:

1. contradicts Decision evidence or a material assumption;
2. reveals a closer precedent or extension point the Decision did not inspect;
3. exposes an unjustified parallel implementation of existing behavior;
4. invalidates a hard constraint or shows that it was agent-proposed;
5. reveals previously unrecorded semantics lost by bypassing an existing path; or
6. makes the Decision verification unable to prove conformance.

Create the lightweight Challenge from `challenge-stub-template.md`, set the
target Decision to `needs-review`, record the affected task IDs, and stop that
work. Independent work may continue only when it does not depend on the
challenged Decision. Do not silently work around the contradiction or defer it to
end-of-feature reconciliation. Refresh Recon when the system map changes.

Execute `[Verify: Txxx]` falsification tasks immediately after their associated
`[Risk: high]` task. Test architecture conformance as well as visible behavior.

{CORE_TEMPLATE}

<!-- decispec completion gate -->

Before reporting completion, confirm the mandatory `after_implement` reconcile
hook succeeded, no investigating/open Challenge remains, all evidence is current,
and architecture-conformance verification passed.

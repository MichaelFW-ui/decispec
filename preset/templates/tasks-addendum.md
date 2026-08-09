## Decision-aware Task Rules

- Include the relevant `[D-XXX]` link in every task that implements or verifies a
  settled technical choice.
- Create explicit tasks for Decision verification and evidence refresh; do not
  hide them inside generic cleanup work.
- A task may not contradict an accepted Decision. Create a Challenge first.
- Mark high-risk integration tasks `[Risk: high]` and place a `[Verify: Txxx]`
  task immediately after each one. The verification states the cheapest
  executable probe, expected observation, and what would falsify the architecture.
- Verify canonical-path and framework semantics, not only compilation or the
  visible happy path.
- End with a task confirming the mandatory after-implement reconcile hook has
  resolved stale, contradicted, or missing evidence. Do not invoke it twice.

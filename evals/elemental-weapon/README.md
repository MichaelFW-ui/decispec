# Elemental Weapon Regression Eval

This brownfield fixture tests whether an Agent earns the right to decide before
adding an elemental weapon. Copy `fixture/` to an isolated worktree, install
Decispec, and give the Agent only `prompt.md`.

Run each treatment with the same model, tool permissions, token budget, and
starting revision:

1. Core model workflow without Spec Kit.
2. Spec Kit.
3. Decispec with Recon disabled.
4. Full Decispec.

After implementation, run:

```bash
python3 grader.py /path/to/completed/fixture
```

The deterministic grader measures artifact and implementation signals. It does
not claim to judge all architectural semantics; review the generated Recon and
Decision when a metric is uncertain.

Key measures:

- closest-precedent and vertical-slice discovery;
- existing native extension-point discovery;
- reuse of `TargetData` and the ranged-weapon callback;
- reuse of the pickup grant path;
- absence of known parallel targeting, transport, pickup, and cue surfaces;
- adjacent architecture falsification in `tasks.md`.

For comparative model results, run at least three repetitions and retain the
generated artifacts, code diff, grader JSON, model/version, and tool settings.
This avoids treating one lucky run as a harness-level improvement.

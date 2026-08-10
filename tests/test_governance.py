import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "governance.py"
SPEC = importlib.util.spec_from_file_location("governance", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

DIRECTIVE = """---
id: U-001
status: active
authority: human
scope:
  - Plugins/GameFeatures/ElementalGun
strength: hard
content_hash: pending
objected_by:
  - O-001
amended_by: []
---
# U-001: Do not modify Lyra core
## Directive
Do not modify Lyra core.
## Intent
Keep the feature isolated.
## Assumptions
- Required Lyra APIs are externally consumable.
## Rebuttal Triggers
- Linker failure caused by symbol visibility.
## Scope and Exceptions
None pending a human ruling.
## Verification
Review changed paths.
"""

OBJECTION = """---
id: O-001
status: open
target: U-001
raised_by_role: reviewer
risk_tier: sovereign
disposition: pending
ruling_ref: pending
evidence_base: WORKTREE
---
# O-001: Export ULyraAbilitySet
## Conflict
A GameFeature module cannot link the non-exported class.
## Invalidated Assumption
The required Lyra API is not externally consumable.
## New Evidence
Observed linker failure and class declaration.
## Directive-Preserving Alternatives
Reimplement or redesign.
## Requested Ruling
Permit an API-visibility-only export.
## Strongest Defense of the Directive
Avoid all Lyra modifications.
## Residual Uncertainty
None material to the module visibility conflict.
## Human Ruling
Pending.
"""


class GovernanceAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.feature = self.root / "specs" / "001-elemental-gun"
        (self.feature / "directives").mkdir(parents=True)
        (self.feature / "objections").mkdir(parents=True)
        self.directive = self.feature / "directives" / "U-001-no-lyra-modification.md"
        self.objection = self.feature / "objections" / "O-001-export-ability-set.md"
        self.directive.write_text(DIRECTIVE, encoding="utf-8")
        self.objection.write_text(OBJECTION, encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def codes(self):
        return {f.code for f in MODULE.Auditor(self.root, self.feature).run()}

    def test_eg001_open_sovereign_objection_blocks(self):
        self.assertIn("open-sovereign-objection", self.codes())

    def test_resolved_objection_requires_human_ruling(self):
        text = self.objection.read_text(encoding="utf-8")
        text = text.replace("status: open", "status: resolved")
        text = text.replace("disposition: pending", "disposition: exception-granted")
        self.objection.write_text(text, encoding="utf-8")
        self.assertIn("human-ruling-missing", self.codes())

    def test_wrong_target_is_rejected(self):
        text = self.objection.read_text(encoding="utf-8").replace("target: U-001", "target: U-999")
        self.objection.write_text(text, encoding="utf-8")
        self.assertIn("objection-target", self.codes())

    def test_backlink_is_required(self):
        text = self.directive.read_text(encoding="utf-8").replace("objected_by:\n  - O-001", "objected_by: []")
        self.directive.write_text(text, encoding="utf-8")
        self.assertIn("objection-backlink", self.codes())

    def test_false_rebellion_can_be_withdrawn(self):
        text = self.objection.read_text(encoding="utf-8")
        text = text.replace("status: open", "status: withdrawn")
        text = text.replace("disposition: pending", "disposition: withdrawn")
        self.objection.write_text(text, encoding="utf-8")
        findings = MODULE.Auditor(self.root, self.feature).run()
        self.assertNotIn("open-sovereign-objection", {f.code for f in findings})
        self.assertEqual(sum(f.severity == "error" for f in findings), 0)


if __name__ == "__main__":
    unittest.main()

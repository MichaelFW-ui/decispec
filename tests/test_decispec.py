import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "decispec.py"
SPEC = importlib.util.spec_from_file_location("decispec", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "project"
        shutil.copytree(REPO / "examples" / "basic", self.root)
        self.feature = self.root / "specs" / "001-batch-operations"
        self.decision = self.feature / "decisions" / "D-001-use-existing-command-executor.md"

    def tearDown(self):
        self.temp.cleanup()

    def audit(self):
        return MODULE.Auditor(self.root, self.feature).run()

    def codes(self, result):
        return {finding.code for finding in result.findings}

    def test_reference_example_has_no_errors(self):
        result = self.audit()
        self.assertEqual(result.errors, 0)
        self.assertEqual(result.decisions, {"D-001": "VERIFIED"})
        self.assertEqual(
            self.codes(result), {"unfrozen-evidence", "unfrozen-evidence-base"}
        )

    def test_missing_evidence_path_is_blocking(self):
        text = self.decision.read_text(encoding="utf-8")
        self.decision.write_text(text.replace("Path: `src/executor.py`", "Path: `src/gone.py`"), encoding="utf-8")
        result = self.audit()
        self.assertIn("evidence-path-missing", self.codes(result))
        self.assertIn("decision-body-modified", self.codes(result))

    def test_accepted_body_edit_is_detected(self):
        with self.decision.open("a", encoding="utf-8") as handle:
            handle.write("\nMaterial but unchallenged rewrite.\n")
        self.assertIn("decision-body-modified", self.codes(self.audit()))

    def test_proposal_link_must_resolve_to_declared_decision(self):
        proposal = self.feature / "spec.md"
        text = proposal.read_text(encoding="utf-8")
        proposal.write_text(text.replace("D-001-use-existing-command-executor.md", "D-999-nope.md"), encoding="utf-8")
        codes = self.codes(self.audit())
        self.assertIn("decision-link-target", codes)
        self.assertIn("decision-link-missing", codes)

    def test_open_challenge_blocks_and_requires_needs_review(self):
        challenge_dir = self.feature / "challenges"
        challenge_dir.mkdir(exist_ok=True)
        challenge = """---
id: C-001
target: D-001
status: open
outcome: pending
replacement: none
---
# C-001: Test challenge
## Challenge
x
## New Evidence
x
## Challenged Claims
x
## Alternative Proposed
x
## Strongest Defense of the Existing Decision
x
## Final Assessment
x
## Outcome
pending
"""
        (challenge_dir / "C-001-test.md").write_text(challenge, encoding="utf-8")
        codes = self.codes(self.audit())
        self.assertIn("open-challenge", codes)
        self.assertIn("challenged-status", codes)
        self.assertIn("challenge-backlink", codes)

    def test_supersession_requires_bidirectional_link(self):
        text = self.decision.read_text(encoding="utf-8")
        replacement = (
            text.replace("id: D-001", "id: D-002", 1)
            .replace("status: accepted", "status: draft", 1)
            .replace("content_hash: sha256:901056c510e5bde9c16e8f462c413c27091cd270af74c4628585bff68c5e63f3", "content_hash: pending", 1)
            .replace("supersedes: []", "supersedes:\n  - D-001", 1)
        )
        (self.feature / "decisions" / "D-002-replacement.md").write_text(replacement, encoding="utf-8")
        self.assertIn("supersedes-backlink", self.codes(self.audit()))

    def test_cli_json_is_machine_readable(self):
        process = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "audit",
                "--root",
                str(self.root),
                "--spec",
                "specs/001-batch-operations",
                "--format",
                "json",
            ],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(process.returncode, 0, process.stderr)
        payload = json.loads(process.stdout)
        self.assertEqual(payload["summary"]["errors"], 0)
        self.assertEqual(payload["decisions"]["D-001"], "VERIFIED")

    def test_frozen_git_evidence_passes_strict_audit(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=self.root, check=True)
        subprocess.run(["git", "config", "user.name", "Test"], cwd=self.root, check=True)
        subprocess.run(["git", "add", "."], cwd=self.root, check=True)
        subprocess.run(["git", "commit", "-qm", "fixture"], cwd=self.root, check=True)
        revision = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.root,
            text=True,
            capture_output=True,
            check=True,
        ).stdout.strip()
        text = self.decision.read_text(encoding="utf-8")
        text = text.replace("evidence_base: WORKTREE", f"evidence_base: {revision}")
        text = text.replace("Revision: `WORKTREE`", f"Revision: `{revision}`")
        metadata, body = MODULE.parse_frontmatter(text)
        old_hash = str(metadata["content_hash"])
        text = text.replace(old_hash, MODULE.body_hash(body), 1)
        self.decision.write_text(text, encoding="utf-8")

        result = self.audit()
        self.assertEqual(result.errors, 0)
        self.assertEqual(result.warnings, 0)


class ParserTests(unittest.TestCase):
    def test_hash_ignores_frontmatter_and_trailing_space(self):
        first = "---\nid: D-001\n---\n# Body  \n"
        second = "---\nid: D-999\nstatus: accepted\n---\n# Body\n\n"
        _, first_body = MODULE.parse_frontmatter(first)
        _, second_body = MODULE.parse_frontmatter(second)
        self.assertEqual(MODULE.body_hash(first_body), MODULE.body_hash(second_body))

    def test_frontmatter_parses_lists(self):
        metadata, _ = MODULE.parse_frontmatter(
            "---\nid: D-001\ndepends_on:\n  - D-002\n  - D-003\n---\nbody\n"
        )
        self.assertEqual(metadata["depends_on"], ["D-002", "D-003"])


if __name__ == "__main__":
    unittest.main()

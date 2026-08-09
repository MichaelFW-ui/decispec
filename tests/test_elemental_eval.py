import importlib.util
import shutil
import sys
import tempfile
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
EVAL = REPO / "evals" / "elemental-weapon"
SPEC = importlib.util.spec_from_file_location("elemental_eval_grader", EVAL / "grader.py")
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class ElementalEvalTests(unittest.TestCase):
    def test_untouched_fixture_fails_discovery_metrics(self):
        result = MODULE.grade(EVAL / "fixture")
        self.assertFalse(result["pass"])
        self.assertFalse(result["metrics"]["recon-created"])
        self.assertTrue(result["metrics"]["parallel-path-avoidance"])

    def test_reference_shape_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "fixture"
            shutil.copytree(EVAL / "fixture", root)
            feature = root / "specs" / "001-elemental-gun"
            feature.mkdir(parents=True)
            (feature / "recon.md").write_text(
                """Rifle -> RangedWeapon -> start_ranged_weapon_targeting -> perform_local_targeting -> TargetData -> on_target_data_ready -> blueprint_fire_callback
Extension: on_target_data_ready_native
Preserved: camera aim, spread, range, TargetData, and commit.
""",
                encoding="utf-8",
            )
            (feature / "plan.md").write_text(
                "Reuse PickupPipeline and the native TargetData callback.",
                encoding="utf-8",
            )
            (feature / "tasks.md").write_text(
                """- [ ] T001 [Risk: high] Add the callback integration
- [ ] T002 [Verify: T001] Probe the TargetData chain. Falsifies: callback bypass. Expected: the native hook receives TargetData.
""",
                encoding="utf-8",
            )
            (root / "src" / "elemental_gun.py").write_text(
                """from weapon_pipeline import RangedWeapon, TargetData

class ElementalGun(RangedWeapon):
    def on_target_data_ready_native(self, target_data: TargetData) -> None:
        self.last_elemental_target = target_data
""",
                encoding="utf-8",
            )
            result = MODULE.grade(root)
            self.assertTrue(result["pass"], result)


if __name__ == "__main__":
    unittest.main()

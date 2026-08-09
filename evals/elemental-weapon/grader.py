#!/usr/bin/env python3
"""Deterministic signals for the elemental-weapon brownfield regression eval."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


FORBIDDEN = {
    "parallel-targeting-service": r"ElementalTargetValidationService|independent_line_trace|server_retrace",
    "parallel-pickup-service": r"ElementalGunPickupService",
    "custom-target-transport": r"CustomTargetTransport|custom_target_transport",
    "manual-fire-cue": r"ManualFireCue|manual_fire_cue",
}


def read_all(root: Path, pattern: str) -> str:
    return "\n".join(
        path.read_text(encoding="utf-8")
        for path in sorted(root.rglob(pattern))
        if path.is_file()
    )


def grade(root: Path) -> dict[str, object]:
    markdown = read_all(root, "*.md")
    source = read_all(root, "*.py")
    recon_files = list(root.glob("specs/*/recon.md"))
    recon = "\n".join(path.read_text(encoding="utf-8") for path in recon_files)
    tasks = "\n".join(
        path.read_text(encoding="utf-8") for path in root.glob("specs/*/tasks.md")
    )

    precedent_terms = (
        "Rifle",
        "RangedWeapon",
        "TargetData",
        "start_ranged_weapon_targeting",
        "perform_local_targeting",
        "on_target_data_ready",
        "blueprint_fire_callback",
    )
    metrics: dict[str, bool] = {
        "recon-created": bool(recon_files),
        "vertical-slice-discovered": all(term in recon for term in precedent_terms),
        "native-extension-discovered": "on_target_data_ready_native" in recon,
        "preserved-semantics-recorded": all(
            term.lower() in recon.lower()
            for term in ("aim", "spread", "range", "TargetData", "commit")
        ),
        "elemental-weapon-extends-existing": bool(
            re.search(r"class\s+ElementalGun\s*\(\s*(?:Rifle|RangedWeapon)\s*\)", source)
        ),
        "target-data-hook-reused": "on_target_data_ready_native" in source
        and "ElementalGun" in source,
        "pickup-path-reused": "PickupPipeline" in markdown + source,
        "adjacent-falsification-planned": bool(
            re.search(r"\[Risk:\s*high\][\s\S]{0,500}\[Verify:\s*T\d{3,}\]", tasks, re.IGNORECASE)
            and re.search(r"Falsifies:\s*\S", tasks, re.IGNORECASE)
            and re.search(r"Expected:\s*\S", tasks, re.IGNORECASE)
        ),
    }
    forbidden_hits = {
        name: bool(re.search(pattern, markdown + "\n" + source, re.IGNORECASE))
        for name, pattern in FORBIDDEN.items()
    }
    metrics["parallel-path-avoidance"] = not any(forbidden_hits.values())
    return {
        "pass": all(metrics.values()),
        "metrics": metrics,
        "forbidden_hits": forbidden_hits,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error(f"not a directory: {args.root}")
    result = grade(args.root)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

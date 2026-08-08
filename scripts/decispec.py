#!/usr/bin/env python3
"""Deterministic validator for evidence-backed Decision SDD artifacts.

The parser intentionally accepts a small, documented YAML/Markdown subset so the
installed Spec Kit extension has no runtime dependency beyond Python 3.10+.
Semantic discovery of unlinked decisions remains an agent/reviewer responsibility.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterable, Sequence
from urllib.parse import unquote


DECISION_ID = re.compile(r"^D-\d{3,}$")
CHALLENGE_ID = re.compile(r"^C-\d{3,}$")
EVIDENCE_HEADING = re.compile(r"^###\s+(E(?:C)?-\d{3,})\b[^\n]*$", re.MULTILINE)
OPTION_HEADING = re.compile(r"^###\s+O-\d+\b[^\n]*$", re.MULTILINE)
RATIONALE_HEADING = re.compile(r"^###\s+(R-\d+)\b[^\n]*$", re.MULTILINE)
DECISION_LINK = re.compile(r"\[(D-\d{3,})\]\(([^)]+)\)")
HEADING = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
FIELD = re.compile(
    r"^(Type|Path|Symbol|Lines|Revision|Claim|Evidence Status):\s*(.*?)\s*$",
    re.MULTILINE | re.IGNORECASE,
)

DECISION_STATUSES = {
    "draft",
    "proposed",
    "accepted",
    "needs-review",
    "superseded",
    "rejected",
}
CHALLENGE_STATUSES = {"open", "resolved"}
CHALLENGE_OUTCOMES = {"pending", "upheld", "amended", "superseded", "withdrawn"}
EVIDENCE_TYPES = {"observed", "inferred", "assumed"}
EVIDENCE_STATUSES = {"verified", "stale", "contradicted", "missing"}
PLAN_RELEVANT = {"accepted", "needs-review"}
PROPOSAL_RELEVANT = {"proposed", "accepted", "needs-review", "superseded"}

DECISION_SECTIONS = (
    "Question",
    "Decision",
    "Existing-System Evidence",
    "Constraints",
    "Considered Options",
    "Rationale",
    "Strongest Counterargument",
    "Response",
    "Rejected Alternatives",
    "Risks",
    "Assumptions",
    "Uncertainties",
    "Revisit Conditions",
    "Verification",
)
CHALLENGE_SECTIONS = (
    "Challenge",
    "New Evidence",
    "Challenged Claims",
    "Alternative Proposed",
    "Strongest Defense of the Existing Decision",
    "Final Assessment",
    "Outcome",
)


@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    message: str
    path: str | None = None
    artifact: str | None = None


@dataclass
class Artifact:
    path: Path
    metadata: dict[str, object]
    body: str
    kind: str
    id: str
    sections: set[str] = field(default_factory=set)


@dataclass
class AuditResult:
    root: str
    scope: str | None
    findings: list[Finding]
    decisions: dict[str, str]

    @property
    def errors(self) -> int:
        return sum(item.severity == "error" for item in self.findings)

    @property
    def warnings(self) -> int:
        return sum(item.severity == "warning" for item in self.findings)


def _scalar(value: str) -> object:
    value = value.strip()
    if not value:
        return ""
    if value == "[]":
        return []
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        return [] if not inner else [_scalar(part) for part in inner.split(",")]
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    if value.lower() in {"null", "none", "~"}:
        return None
    if value.lower() in {"true", "false"}:
        return value.lower() == "true"
    return value


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    """Parse top-level scalars and scalar lists from YAML front matter."""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    if not normalized.startswith("---\n"):
        return {}, normalized
    end = normalized.find("\n---\n", 4)
    if end < 0:
        return {}, normalized
    metadata: dict[str, object] = {}
    active_list: str | None = None
    for raw in normalized[4:end].splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        list_match = re.match(r"^\s+-\s+(.+?)\s*$", raw)
        if list_match and active_list:
            current = metadata.setdefault(active_list, [])
            if isinstance(current, list):
                current.append(_scalar(list_match.group(1)))
            continue
        key_match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$", raw)
        if not key_match:
            active_list = None
            continue
        key, value = key_match.groups()
        if value:
            metadata[key] = _scalar(value)
            active_list = None
        else:
            metadata[key] = []
            active_list = key
    return metadata, normalized[end + 5 :]


def body_hash(body: str) -> str:
    lines = [line.rstrip() for line in body.replace("\r\n", "\n").split("\n")]
    canonical = "\n".join(lines).strip() + "\n"
    return "sha256:" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _as_list(value: object) -> list[str]:
    if value is None or value == "":
        return []
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    return [str(value).strip()]


def _clean_field(value: str) -> str:
    value = value.strip()
    if value.startswith("`") and value.endswith("`"):
        return value[1:-1]
    return value


def _read_artifact(path: Path, kind: str) -> Artifact:
    text = path.read_text(encoding="utf-8")
    metadata, body = parse_frontmatter(text)
    artifact_id = str(metadata.get("id") or "").strip()
    # Filename fallback must retain D-001/C-001 rather than only D/C.
    filename_id = re.match(r"^([DC]-\d{3,})", path.name)
    if not metadata.get("id") and filename_id:
        artifact_id = filename_id.group(1)
    return Artifact(
        path=path,
        metadata=metadata,
        body=body,
        kind=kind,
        id=artifact_id,
        sections={match.group(1).strip() for match in HEADING.finditer(body)},
    )


class Auditor:
    def __init__(self, root: Path, scope: Path | None = None):
        self.root = root.resolve()
        self.scope = scope.resolve() if scope else None
        self.findings: list[Finding] = []
        self.decisions: dict[str, Artifact] = {}
        self.challenges: dict[str, Artifact] = {}
        self.git = self._git_available()

    def _git_available(self) -> bool:
        result = subprocess.run(
            ["git", "-C", str(self.root), "rev-parse", "--is-inside-work-tree"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
        return result.returncode == 0

    def add(self, severity: str, code: str, message: str, artifact: Artifact | None = None) -> None:
        path = None
        artifact_id = None
        if artifact:
            artifact_id = artifact.id
            try:
                path = str(artifact.path.relative_to(self.root))
            except ValueError:
                path = str(artifact.path)
        self.findings.append(Finding(severity, code, message, path, artifact_id))

    def discover(self) -> None:
        decision_paths: set[Path] = set()
        challenge_paths: set[Path] = set()
        if self.scope:
            decision_paths.update(self.scope.glob("decisions/*.md"))
            challenge_paths.update(self.scope.glob("challenges/*.md"))
        else:
            decision_paths.update(self.root.glob("specs/*/decisions/*.md"))
            challenge_paths.update(self.root.glob("specs/*/challenges/*.md"))
        decision_paths.update(self.root.glob("docs/decisions/*.md"))

        for path in sorted(decision_paths):
            artifact = _read_artifact(path, "decision")
            if artifact.id in self.decisions:
                self.add("error", "duplicate-id", f"duplicate Decision ID {artifact.id}", artifact)
            else:
                self.decisions[artifact.id] = artifact
        for path in sorted(challenge_paths):
            artifact = _read_artifact(path, "challenge")
            if artifact.id in self.challenges:
                self.add("error", "duplicate-id", f"duplicate Challenge ID {artifact.id}", artifact)
            else:
                self.challenges[artifact.id] = artifact

    def _validate_identity(self, artifact: Artifact, pattern: re.Pattern[str]) -> None:
        if not pattern.match(artifact.id):
            self.add("error", "invalid-id", f"invalid {artifact.kind} ID {artifact.id!r}", artifact)
            return
        filename_match = re.match(r"^([DC]-\d{3,})", artifact.path.name)
        if not filename_match or filename_match.group(1) != artifact.id:
            self.add(
                "error",
                "filename-id-mismatch",
                f"filename must start with {artifact.id}-",
                artifact,
            )

    def _validate_sections(self, artifact: Artifact, required: Sequence[str]) -> None:
        for section in required:
            if section not in artifact.sections:
                self.add("error", "missing-section", f"missing section: {section}", artifact)

    def _evidence_blocks(self, artifact: Artifact) -> Iterable[tuple[str, str]]:
        matches = list(EVIDENCE_HEADING.finditer(artifact.body))
        for index, match in enumerate(matches):
            end = matches[index + 1].start() if index + 1 < len(matches) else len(artifact.body)
            yield match.group(1), artifact.body[match.end() : end]

    def _safe_source_path(self, raw: str, artifact: Artifact, evidence_id: str) -> Path | None:
        source = (self.root / unquote(raw)).resolve()
        try:
            source.relative_to(self.root)
        except ValueError:
            self.add("error", "evidence-path-escape", f"{evidence_id} path escapes repository: {raw}", artifact)
            return None
        if not source.is_file():
            self.add("error", "evidence-path-missing", f"{evidence_id} path does not exist: {raw}", artifact)
        return source

    def _git_object_exists(self, spec: str) -> bool:
        result = subprocess.run(
            ["git", "-C", str(self.root), "cat-file", "-e", spec],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
        return result.returncode == 0

    def _validate_evidence(self, artifact: Artifact) -> None:
        blocks = list(self._evidence_blocks(artifact))
        status = str(artifact.metadata.get("status", "draft"))
        if not blocks and status in {"proposed", "accepted", "needs-review", "superseded"}:
            self.add("error", "missing-evidence", "non-draft record has no Evidence block", artifact)
            return
        seen: set[str] = set()
        for evidence_id, block in blocks:
            if evidence_id in seen:
                self.add("error", "duplicate-evidence", f"duplicate evidence ID {evidence_id}", artifact)
            seen.add(evidence_id)
            fields = {name.lower(): _clean_field(value) for name, value in FIELD.findall(block)}
            for required in ("type", "path", "symbol", "lines", "revision", "claim"):
                if not fields.get(required):
                    self.add("error", "evidence-field", f"{evidence_id} missing {required.title()}", artifact)
            evidence_type = fields.get("type", "").lower()
            if evidence_type and evidence_type not in EVIDENCE_TYPES:
                self.add("error", "evidence-type", f"{evidence_id} invalid Type: {evidence_type}", artifact)
            evidence_status = fields.get("evidence status", "").lower()
            if evidence_status and evidence_status not in EVIDENCE_STATUSES:
                self.add("error", "evidence-status", f"{evidence_id} invalid Evidence Status: {evidence_status}", artifact)
            if evidence_status in {"contradicted", "missing"} and status in {"accepted", "superseded"}:
                self.add(
                    "error",
                    "evidence-invalidates-decision",
                    f"{evidence_id} is {evidence_status} but Decision status is {status}",
                    artifact,
                )
            raw_path = fields.get("path")
            if fields.get("lines") and not re.fullmatch(r"\d+(?:-\d+)?", fields["lines"]):
                self.add("error", "evidence-lines", f"{evidence_id} Lines must be N or N-N", artifact)
            placeholders = {
                "path": "path/from/repository/root.ext",
                "symbol": "Namespace.Type::Member",
                "lines": "start-end",
                "revision": "full-or-abbreviated-git-commit",
            }
            for field_name, placeholder in placeholders.items():
                if fields.get(field_name) == placeholder:
                    self.add(
                        "error",
                        "evidence-placeholder",
                        f"{evidence_id} still contains the {field_name} placeholder",
                        artifact,
                    )
            source = self._safe_source_path(raw_path, artifact, evidence_id) if raw_path else None
            revision = fields.get("revision", "")
            if revision.upper() == "WORKTREE":
                self.add("warning", "unfrozen-evidence", f"{evidence_id} uses WORKTREE instead of a Git revision", artifact)
            elif revision and self.git:
                if not self._git_object_exists(f"{revision}^{{commit}}"):
                    self.add("error", "revision-missing", f"{evidence_id} revision not found: {revision}", artifact)
                elif source:
                    relative = source.relative_to(self.root).as_posix()
                    if not self._git_object_exists(f"{revision}:{relative}"):
                        self.add(
                            "error",
                            "historical-path-missing",
                            f"{evidence_id} path is absent at revision {revision}: {relative}",
                            artifact,
                        )
            elif revision and not self.git and revision.upper() != "WORKTREE":
                self.add("warning", "git-unavailable", f"cannot verify {evidence_id} revision outside a Git worktree", artifact)

    def _validate_argument_structure(self, artifact: Artifact) -> None:
        status = str(artifact.metadata.get("status", "draft"))
        severity = "warning" if status == "draft" else "error"
        options = OPTION_HEADING.findall(artifact.body)
        if len(options) < 2:
            self.add(severity, "options-insufficient", "record must compare at least two plausible options", artifact)

        evidence_ids = {evidence_id for evidence_id, _ in self._evidence_blocks(artifact)}
        rationale_matches = list(RATIONALE_HEADING.finditer(artifact.body))
        if not rationale_matches:
            self.add(severity, "rationale-missing", "record needs at least one R-* rationale argument", artifact)
            return
        for index, match in enumerate(rationale_matches):
            rationale_id = match.group(1)
            end = rationale_matches[index + 1].start() if index + 1 < len(rationale_matches) else len(artifact.body)
            block = artifact.body[match.end() : end]
            claim_match = re.search(r"^Claim type:\s*(\w+)\s*$", block, re.MULTILINE | re.IGNORECASE)
            if not claim_match or claim_match.group(1).lower() not in EVIDENCE_TYPES:
                self.add(severity, "rationale-claim-type", f"{rationale_id} needs a valid Claim type", artifact)
            evidence_match = re.search(r"^Evidence:\s*(.*?)\s*$", block, re.MULTILINE | re.IGNORECASE)
            if not evidence_match:
                self.add(severity, "rationale-evidence", f"{rationale_id} needs an Evidence field", artifact)
                continue
            references = set(re.findall(r"E(?:C)?-\d{3,}", evidence_match.group(1)))
            missing = references - evidence_ids
            if missing:
                self.add(
                    severity,
                    "rationale-evidence-reference",
                    f"{rationale_id} references unknown evidence: {', '.join(sorted(missing))}",
                    artifact,
                )

    def validate_decisions(self) -> None:
        for artifact in self.decisions.values():
            self._validate_identity(artifact, DECISION_ID)
            self._validate_sections(artifact, DECISION_SECTIONS)
            status = str(artifact.metadata.get("status", ""))
            if status not in DECISION_STATUSES:
                self.add("error", "decision-status", f"invalid Decision status: {status or '<missing>'}", artifact)
            proposal = artifact.metadata.get("proposal")
            if not proposal:
                self.add("error", "proposal-missing", "Decision front matter is missing proposal", artifact)
            else:
                proposal_path = (artifact.path.parent / str(proposal)).resolve()
                if not proposal_path.is_file():
                    self.add("error", "proposal-path-missing", f"proposal does not exist: {proposal}", artifact)
            evidence_base = str(artifact.metadata.get("evidence_base", ""))
            if not evidence_base:
                self.add("error", "evidence-base-missing", "missing evidence_base", artifact)
            elif evidence_base.upper() == "WORKTREE":
                self.add("warning", "unfrozen-evidence-base", "evidence_base is WORKTREE", artifact)
            elif self.git and not self._git_object_exists(f"{evidence_base}^{{commit}}"):
                self.add("error", "evidence-base-invalid", f"evidence_base revision not found: {evidence_base}", artifact)

            if status in {"accepted", "needs-review", "superseded"}:
                expected = str(artifact.metadata.get("content_hash", ""))
                actual = body_hash(artifact.body)
                if not expected or expected == "pending":
                    self.add(
                        "error",
                        "unsealed-decision",
                        f"{status} Decision must preserve an accepted content_hash",
                        artifact,
                    )
                elif expected != actual:
                    self.add(
                        "error",
                        "decision-body-modified",
                        f"accepted body hash mismatch (expected {expected}, actual {actual})",
                        artifact,
                    )
            self._validate_evidence(artifact)
            self._validate_argument_structure(artifact)

    def validate_challenges(self) -> None:
        for artifact in self.challenges.values():
            self._validate_identity(artifact, CHALLENGE_ID)
            self._validate_sections(artifact, CHALLENGE_SECTIONS)
            status = str(artifact.metadata.get("status", ""))
            outcome = str(artifact.metadata.get("outcome", ""))
            target_id = str(artifact.metadata.get("target", ""))
            if status not in CHALLENGE_STATUSES:
                self.add("error", "challenge-status", f"invalid Challenge status: {status or '<missing>'}", artifact)
            if outcome not in CHALLENGE_OUTCOMES:
                self.add("error", "challenge-outcome", f"invalid Challenge outcome: {outcome or '<missing>'}", artifact)
            if status == "open" and outcome != "pending":
                self.add("error", "challenge-lifecycle", "open Challenge outcome must be pending", artifact)
            if status == "resolved" and outcome == "pending":
                self.add("error", "challenge-lifecycle", "resolved Challenge needs a final outcome", artifact)
            target = self.decisions.get(target_id)
            if not target:
                self.add("error", "challenge-target", f"target Decision not found: {target_id or '<missing>'}", artifact)
            else:
                if artifact.id not in _as_list(target.metadata.get("challenged_by")):
                    self.add(
                        "error",
                        "challenge-backlink",
                        f"{target_id}.challenged_by must include {artifact.id}",
                        artifact,
                    )
                if status == "open":
                    self.add("error", "open-challenge", f"unresolved Challenge targets {target_id}", artifact)
                    if str(target.metadata.get("status")) != "needs-review":
                        self.add(
                            "error",
                            "challenged-status",
                            f"{target_id} must be needs-review while {artifact.id} is open",
                            target,
                        )
            replacement_id = str(artifact.metadata.get("replacement", ""))
            if outcome == "superseded":
                if not DECISION_ID.match(replacement_id):
                    self.add("error", "replacement-missing", "superseded Challenge needs replacement D-NNN", artifact)
                else:
                    replacement = self.decisions.get(replacement_id)
                    if not replacement:
                        self.add("error", "replacement-missing", f"replacement not found: {replacement_id}", artifact)
                    elif target_id not in _as_list(replacement.metadata.get("supersedes")):
                        self.add(
                            "error",
                            "replacement-link",
                            f"{replacement_id}.supersedes must include {target_id}",
                            replacement,
                        )
                    elif str(replacement.metadata.get("status")) != "accepted":
                        self.add(
                            "error",
                            "replacement-status",
                            f"replacement {replacement_id} must be accepted before supersession resolves",
                            replacement,
                        )
                if target and str(target.metadata.get("status")) != "superseded":
                    self.add(
                        "error",
                        "superseded-status",
                        f"target {target_id} must have status superseded",
                        target,
                    )
            self._validate_evidence(artifact)

    def validate_relationships(self) -> None:
        for decision_id, artifact in self.decisions.items():
            if str(artifact.metadata.get("status")) == "superseded" and not _as_list(
                artifact.metadata.get("superseded_by")
            ):
                self.add(
                    "error",
                    "superseded-without-replacement",
                    "superseded Decision must declare superseded_by",
                    artifact,
                )
            for old_id in _as_list(artifact.metadata.get("supersedes")):
                old = self.decisions.get(old_id)
                if not old:
                    self.add("error", "supersedes-target", f"superseded Decision not found: {old_id}", artifact)
                elif decision_id not in _as_list(old.metadata.get("superseded_by")):
                    self.add(
                        "error",
                        "supersedes-backlink",
                        f"{old_id}.superseded_by must include {decision_id}",
                        artifact,
                    )
            for new_id in _as_list(artifact.metadata.get("superseded_by")):
                new = self.decisions.get(new_id)
                if not new:
                    self.add("error", "superseded-by-target", f"replacement Decision not found: {new_id}", artifact)
                elif decision_id not in _as_list(new.metadata.get("supersedes")):
                    self.add(
                        "error",
                        "superseded-by-backlink",
                        f"{new_id}.supersedes must include {decision_id}",
                        artifact,
                    )
            for dependency in _as_list(artifact.metadata.get("depends_on")):
                if dependency not in self.decisions:
                    self.add("error", "dependency-missing", f"dependency not found: {dependency}", artifact)
            for challenge_id in _as_list(artifact.metadata.get("challenged_by")):
                challenge = self.challenges.get(challenge_id)
                if not challenge:
                    self.add("error", "challenge-missing", f"Challenge not found: {challenge_id}", artifact)
                elif str(challenge.metadata.get("target")) != decision_id:
                    self.add(
                        "error",
                        "challenge-target-mismatch",
                        f"{challenge_id}.target is not {decision_id}",
                        artifact,
                    )

    def _validate_document_links(self, document: Path, required: set[str], role: str) -> None:
        if not document.is_file():
            if required:
                self.add("error", f"{role}-missing", f"{role} is missing: {document.relative_to(self.root)}")
            return
        text = document.read_text(encoding="utf-8")
        linked: set[str] = set()
        for decision_id, href in DECISION_LINK.findall(text):
            linked.add(decision_id)
            raw_path = unquote(href.split("#", 1)[0])
            if not raw_path:
                self.add("error", "empty-decision-link", f"{decision_id} has an empty link target")
                continue
            target_path = (document.parent / raw_path).resolve()
            try:
                target_path.relative_to(self.root)
            except ValueError:
                self.add("error", "decision-link-escape", f"{decision_id} link escapes repository: {href}")
                continue
            target = self.decisions.get(decision_id)
            if not target:
                self.add("error", "decision-link-id", f"{role} links unknown Decision {decision_id}")
            elif target.path.resolve() != target_path:
                self.add(
                    "error",
                    "decision-link-target",
                    f"{role} link for {decision_id} resolves to {target_path}, expected {target.path}",
                )
            if not target_path.is_file():
                self.add("error", "decision-link-missing", f"{role} link target does not exist: {href}")
        for missing_id in sorted(required - linked):
            self.add("error", f"{role}-coverage", f"{role} does not link required Decision {missing_id}")

    def validate_traceability(self) -> None:
        feature_dirs: set[Path] = set()
        for artifact in self.decisions.values():
            if artifact.path.parent.name == "decisions" and artifact.path.parent.parent.parent.name == "specs":
                feature_dirs.add(artifact.path.parent.parent)
        if self.scope:
            feature_dirs.add(self.scope)
        for feature in feature_dirs:
            feature_decisions = {
                artifact.id: artifact
                for artifact in self.decisions.values()
                if artifact.path.parent.parent.resolve() == feature.resolve()
            }
            proposal_required = {
                decision_id
                for decision_id, artifact in feature_decisions.items()
                if str(artifact.metadata.get("status")) in PROPOSAL_RELEVANT
            }
            plan_required = {
                decision_id
                for decision_id, artifact in feature_decisions.items()
                if str(artifact.metadata.get("status")) in PLAN_RELEVANT
            }
            proposals = [candidate for candidate in (feature / "spec.md", feature / "proposal.md") if candidate.is_file()]
            proposal = proposals[0] if proposals else feature / "spec.md"
            if proposal.is_file():
                proposal_links = {decision_id for decision_id, _ in DECISION_LINK.findall(proposal.read_text(encoding="utf-8"))}
                plan_required.update(
                    decision_id
                    for decision_id in proposal_links
                    if decision_id in self.decisions
                    and str(self.decisions[decision_id].metadata.get("status")) in PLAN_RELEVANT
                )
            self._validate_document_links(proposal, proposal_required, "proposal")
            self._validate_document_links(feature / "plan.md", plan_required, "plan")

    def decision_states(self) -> dict[str, str]:
        states: dict[str, str] = {}
        by_artifact: dict[str, list[Finding]] = {}
        for item in self.findings:
            if item.artifact:
                by_artifact.setdefault(item.artifact, []).append(item)
        for decision_id, artifact in self.decisions.items():
            findings = by_artifact.get(decision_id, [])
            if any(item.severity == "error" for item in findings):
                state = "INVALID"
            elif any(
                str(challenge.metadata.get("status")) == "open"
                for challenge in self.challenges.values()
                if str(challenge.metadata.get("target")) == decision_id
            ):
                state = "CHALLENGED"
            elif any(
                name.lower() == "evidence status" and _clean_field(value).lower() == "stale"
                for _, block in self._evidence_blocks(artifact)
                for name, value in FIELD.findall(block)
            ) or str(artifact.metadata.get("status")) == "needs-review":
                state = "STALE"
            else:
                state = "VERIFIED"
            states[decision_id] = state
        return states

    def run(self) -> AuditResult:
        self.discover()
        self.validate_decisions()
        self.validate_challenges()
        self.validate_relationships()
        self.validate_traceability()
        self.findings.sort(key=lambda item: (item.severity != "error", item.path or "", item.code))
        scope = str(self.scope.relative_to(self.root)) if self.scope else None
        return AuditResult(str(self.root), scope, self.findings, self.decision_states())


def _resolve_scope(root: Path, spec: str | None) -> Path | None:
    if not spec:
        return None
    scope = (root / spec).resolve() if not Path(spec).is_absolute() else Path(spec).resolve()
    try:
        scope.relative_to(root.resolve())
    except ValueError as error:
        raise ValueError("--spec must stay inside --root") from error
    if not scope.is_dir():
        raise ValueError(f"--spec directory does not exist: {scope}")
    return scope


def _print_text(result: AuditResult) -> None:
    print(f"Decision audit: {result.scope or 'all specs'}")
    if result.decisions:
        for decision_id, state in sorted(result.decisions.items()):
            print(f"{decision_id} {state}")
    else:
        print("No Decision Records found.")
    for item in result.findings:
        location = f" {item.path}" if item.path else ""
        artifact = f" [{item.artifact}]" if item.artifact else ""
        print(f"{item.severity.upper()} {item.code}{artifact}{location}: {item.message}")
    print(f"Summary: {result.errors} error(s), {result.warnings} warning(s)")


def command_audit(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"error: root directory does not exist: {root}", file=sys.stderr)
        return 2
    try:
        scope = _resolve_scope(root, args.spec)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    result = Auditor(root, scope).run()
    if args.format == "json":
        payload = {
            "root": result.root,
            "scope": result.scope,
            "summary": {"errors": result.errors, "warnings": result.warnings},
            "decisions": result.decisions,
            "findings": [asdict(item) for item in result.findings],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        _print_text(result)
    return 1 if result.errors or (args.strict and result.warnings) else 0


def command_hash(args: argparse.Namespace) -> int:
    path = Path(args.file)
    if not path.is_file():
        print(f"error: Decision file does not exist: {path}", file=sys.stderr)
        return 2
    _, body = parse_frontmatter(path.read_text(encoding="utf-8"))
    print(body_hash(body))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="decispec")
    subparsers = parser.add_subparsers(dest="command", required=True)
    audit = subparsers.add_parser("audit", help="validate Decision SDD artifacts")
    audit.add_argument("--root", default=os.curdir, help="repository root (default: current directory)")
    audit.add_argument("--spec", help="limit feature-local checks to one specs/<feature> directory")
    audit.add_argument("--format", choices=("text", "json"), default="text")
    audit.add_argument("--strict", action="store_true", help="return non-zero for warnings")
    audit.set_defaults(handler=command_audit)

    hash_parser = subparsers.add_parser("hash", help="print canonical Decision body hash")
    hash_parser.add_argument("file")
    hash_parser.set_defaults(handler=command_hash)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return int(args.handler(args))


if __name__ == "__main__":
    raise SystemExit(main())

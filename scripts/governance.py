#!/usr/bin/env python3
"""Deterministic structural validation for Human Directives and Objections."""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

DIRECTIVE_ID = re.compile(r"^U-\d{3,}$")
OBJECTION_ID = re.compile(r"^O-\d{3,}$")
DIRECTIVE_STATUSES = {"draft", "active", "amended", "superseded", "retired"}
OBJECTION_STATUSES = {"draft", "open", "investigating", "ready-for-ruling", "resolved", "withdrawn"}
DISPOSITIONS = {"pending", "upheld", "amended", "exception-granted", "superseded", "remanded", "withdrawn"}
OPEN_STATUSES = {"open", "investigating", "ready-for-ruling"}

@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    message: str
    path: str | None = None
    artifact: str | None = None


def scalar(value: str):
    value = value.strip()
    if value == "[]": return []
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        return [] if not inner else [scalar(x) for x in inner.split(",")]
    if value.lower() in {"null", "none", "~"}: return None
    if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
        return value[1:-1]
    return value


def parse_frontmatter(text: str):
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if not text.startswith("---\n"): return {}, text
    end = text.find("\n---\n", 4)
    if end < 0: return {}, text
    meta, active = {}, None
    for raw in text[4:end].splitlines():
        m = re.match(r"^\s+-\s+(.+?)\s*$", raw)
        if m and active:
            meta.setdefault(active, []).append(scalar(m.group(1))); continue
        m = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$", raw)
        if not m: active = None; continue
        key, value = m.groups()
        if value: meta[key], active = scalar(value), None
        else: meta[key], active = [], key
    return meta, text[end+5:]


def as_list(value):
    if value in (None, ""): return []
    return [str(x) for x in value] if isinstance(value, list) else [str(value)]


class Auditor:
    def __init__(self, root: Path, scope: Path | None = None):
        self.root, self.scope = root.resolve(), scope.resolve() if scope else None
        self.findings, self.directives, self.objections = [], {}, {}

    def add(self, severity, code, message, path=None, artifact=None):
        rel = None
        if path:
            try: rel = str(path.resolve().relative_to(self.root))
            except ValueError: rel = str(path)
        self.findings.append(Finding(severity, code, message, rel, artifact))

    def discover(self):
        dpaths = set(self.root.glob("docs/directives/*.md"))
        opaths = set(self.root.glob("docs/objections/*.md"))
        if self.scope:
            dpaths.update(self.scope.glob("directives/*.md")); opaths.update(self.scope.glob("objections/*.md"))
        else:
            dpaths.update(self.root.glob("specs/*/directives/*.md")); opaths.update(self.root.glob("specs/*/objections/*.md"))
        for path in sorted(dpaths):
            meta, _ = parse_frontmatter(path.read_text(encoding="utf-8")); aid = str(meta.get("id", ""))
            if aid in self.directives: self.add("error", "duplicate-id", f"duplicate Directive ID {aid}", path, aid)
            else: self.directives[aid] = (path, meta)
        for path in sorted(opaths):
            meta, _ = parse_frontmatter(path.read_text(encoding="utf-8")); aid = str(meta.get("id", ""))
            if aid in self.objections: self.add("error", "duplicate-id", f"duplicate Objection ID {aid}", path, aid)
            else: self.objections[aid] = (path, meta)

    def validate(self):
        for aid, (path, meta) in self.directives.items():
            if not DIRECTIVE_ID.fullmatch(aid): self.add("error", "directive-id", f"invalid Directive ID {aid!r}", path, aid)
            if str(meta.get("authority", "")) != "human": self.add("error", "directive-authority", "Directive authority must be human", path, aid)
            if str(meta.get("status", "")) not in DIRECTIVE_STATUSES: self.add("error", "directive-status", "invalid Directive status", path, aid)
            if not re.match(rf"^{re.escape(aid)}(?:-|\.)", path.name): self.add("error", "filename-id-mismatch", f"filename must start with {aid}-", path, aid)
        for aid, (path, meta) in self.objections.items():
            if not OBJECTION_ID.fullmatch(aid): self.add("error", "objection-id", f"invalid Objection ID {aid!r}", path, aid)
            status, disposition = str(meta.get("status", "")), str(meta.get("disposition", ""))
            if status not in OBJECTION_STATUSES: self.add("error", "objection-status", "invalid Objection status", path, aid)
            if disposition not in DISPOSITIONS: self.add("error", "objection-disposition", "invalid Objection disposition", path, aid)
            target_id = str(meta.get("target", "")); target = self.directives.get(target_id)
            if not target: self.add("error", "objection-target", f"target Human Directive not found: {target_id or '<missing>'}", path, aid)
            else:
                _, tmeta = target
                if aid not in as_list(tmeta.get("objected_by")): self.add("error", "objection-backlink", f"{target_id}.objected_by must include {aid}", path, aid)
            if status in OPEN_STATUSES:
                if disposition != "pending": self.add("error", "objection-lifecycle", "unresolved Objection disposition must be pending", path, aid)
                severity = "error" if str(meta.get("risk_tier", "")) == "sovereign" else "warning"
                self.add(severity, "open-sovereign-objection" if severity == "error" else "open-objection", f"unresolved Objection targets {target_id}", path, aid)
            if status == "resolved":
                if disposition in {"", "pending"}: self.add("error", "objection-lifecycle", "resolved Objection needs a final disposition", path, aid)
                ruling = str(meta.get("ruling_ref", ""))
                if ruling in {"", "pending", "none"}: self.add("error", "human-ruling-missing", "resolved Objection needs an explicit human ruling reference", path, aid)
            if status == "withdrawn" and disposition != "withdrawn": self.add("error", "objection-lifecycle", "withdrawn Objection must use withdrawn disposition", path, aid)
            if not re.match(rf"^{re.escape(aid)}(?:-|\.)", path.name): self.add("error", "filename-id-mismatch", f"filename must start with {aid}-", path, aid)
        for did, (path, meta) in self.directives.items():
            for oid in as_list(meta.get("objected_by")):
                objection = self.objections.get(oid)
                if not objection: self.add("error", "objection-missing", f"Objection not found: {oid}", path, did)
                elif str(objection[1].get("target", "")) != did: self.add("error", "objection-target-mismatch", f"{oid}.target is not {did}", path, did)

    def run(self):
        self.discover(); self.validate(); self.findings.sort(key=lambda x: (x.severity != "error", x.path or "", x.code)); return self.findings


def resolve_scope(root: Path, spec: str | None):
    if not spec: return None
    scope = (root / spec).resolve()
    scope.relative_to(root.resolve())
    if not scope.is_dir(): raise ValueError(f"--spec directory does not exist: {scope}")
    return scope


def main(argv=None):
    p = argparse.ArgumentParser(prog="decispec-governance")
    p.add_argument("--root", default="."); p.add_argument("--spec"); p.add_argument("--format", choices=("text", "json"), default="text"); p.add_argument("--strict", action="store_true")
    args = p.parse_args(argv); root = Path(args.root).resolve()
    try: scope = resolve_scope(root, args.spec)
    except (ValueError, OSError) as e: print(f"error: {e}", file=sys.stderr); return 2
    findings = Auditor(root, scope).run(); errors = sum(x.severity == "error" for x in findings); warnings = sum(x.severity == "warning" for x in findings)
    if args.format == "json": print(json.dumps({"summary":{"errors":errors,"warnings":warnings},"findings":[asdict(x) for x in findings]}, indent=2))
    else:
        for x in findings: print(f"{x.severity.upper()} {x.code}{' ['+x.artifact+']' if x.artifact else ''}{' '+x.path if x.path else ''}: {x.message}")
        print(f"Governance summary: {errors} error(s), {warnings} warning(s)")
    return 1 if errors or (args.strict and warnings) else 0

if __name__ == "__main__": raise SystemExit(main())

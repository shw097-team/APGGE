#!/usr/bin/env python3
"""Scan repository text artifacts without ever echoing a matched secret."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

EXCLUDE_DIRS = {".git", "__pycache__", ".pytest_cache", "node_modules", ".vite"}
MAX_BYTES = 5 * 1024 * 1024
TOKEN_PATTERNS = {
    "github_fine_grained_pat": re.compile(r"github_pat_[A-Za-z0-9_]{30,}"),
    "github_classic_pat": re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
    "aws_access_key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "private_key_block": re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----"),
    "slack_token_like": re.compile(r"xox[baprs]-[A-Za-z0-9-]{20,}"),
}
TEXT_SUFFIXES = {
    ".md", ".txt", ".json", ".tsv", ".py", ".yml", ".yaml", ".ps1",
    ".js", ".mjs", ".cjs", ".ts", ".tsx", ".html", ".css", ".toml",
    ".cfg", ".gitignore", ".gitattributes",
}


def is_text_candidate(path: Path) -> bool:
    return path.suffix.lower() in TEXT_SUFFIXES or path.name in {"README", "AGENTS.md", "Dockerfile"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--deny-file", type=Path, default=None, help="optional credential file; its content is never printed")
    args = ap.parse_args()
    root = args.root.resolve()
    deny = ""
    if args.deny_file and args.deny_file.is_file():
        deny = args.deny_file.read_text(encoding="utf-8", errors="ignore").strip()
    findings = []
    scanned = 0
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.is_symlink():
            continue
        rel = p.relative_to(root)
        if any(part in EXCLUDE_DIRS for part in rel.parts) or not is_text_candidate(p):
            continue
        if p.stat().st_size > MAX_BYTES:
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        scanned += 1
        for rule, pattern in TOKEN_PATTERNS.items():
            if pattern.search(text):
                findings.append({"path": rel.as_posix(), "rule": rule})
        if deny and len(deny) >= 20 and deny in text:
            findings.append({"path": rel.as_posix(), "rule": "exact_local_credential_match"})
    report = {
        "schema_version": 1,
        "verdict": "CLEAN" if not findings else "HOLD_SECRET_FINDING",
        "scanned_text_files": scanned,
        "findings": findings,
    }
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        out = args.out if args.out.is_absolute() else root / args.out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0 if not findings else 1


if __name__ == "__main__":
    raise SystemExit(main())

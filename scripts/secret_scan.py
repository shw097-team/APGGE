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
    "openai_key_like": re.compile(r"sk-[A-Za-z0-9_-]{32,}"),
    "google_api_key_like": re.compile(r"AIza[0-9A-Za-z_-]{35}"),
    "jwt_like": re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
}
TEXT_SUFFIXES = {
    ".md", ".txt", ".json", ".tsv", ".py", ".yml", ".yaml", ".ps1",
    ".js", ".mjs", ".cjs", ".ts", ".tsx", ".html", ".css", ".toml",
    ".cfg", ".gitignore", ".gitattributes",
}


def is_text_candidate(path: Path) -> bool:
    if path.suffix.lower() in TEXT_SUFFIXES or path.name.startswith(".env"):
        return True
    if path.name in {"README", "AGENTS.md", "Dockerfile", "Makefile"}:
        return True
    if any(tok in path.name.lower() for tok in ("token", "secret", "credential", "password")):
        return True
    if path.suffix == "":
        try:
            sample = path.read_bytes()[:4096]
            if b"\x00" not in sample:
                sample.decode("utf-8")
                return True
        except Exception:
            return False
    return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--deny-file", type=Path, default=None, help="optional credential file; its content is never printed")
    args = ap.parse_args()
    root = args.root.resolve()
    deny = ""
    if args.deny_file:
        if not args.deny_file.is_file():
            report = {
                "schema_version": 1,
                "verdict": "DENY_FILE_UNAVAILABLE",
                "scanned_text_files": 0,
                "findings": [],
                "coverage": {"deny_file_requested": True, "deny_file_used": False},
            }
            text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
            if args.out:
                out = args.out if args.out.is_absolute() else root / args.out
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(text, encoding="utf-8")
            print(json.dumps(report, ensure_ascii=False))
            return 2
        try:
            deny = args.deny_file.read_text(encoding="utf-8", errors="ignore").strip()
        except OSError:
            deny = ""
        if len(deny) < 20:
            report = {
                "schema_version": 1,
                "verdict": "DENY_FILE_UNAVAILABLE",
                "scanned_text_files": 0,
                "findings": [],
                "coverage": {"deny_file_requested": True, "deny_file_used": False},
            }
            text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
            if args.out:
                out = args.out if args.out.is_absolute() else root / args.out
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(text, encoding="utf-8")
            print(json.dumps(report, ensure_ascii=False))
            return 2
    findings = []
    scanned = 0
    skipped_too_large = 0
    skipped_unreadable = 0
    candidate_dirs = EXCLUDE_DIRS | {".git"}
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.is_symlink():
            continue
        rel = p.relative_to(root)
        if any(part in candidate_dirs for part in rel.parts) or not is_text_candidate(p):
            continue
        if p.stat().st_size > MAX_BYTES:
            skipped_too_large += 1
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            skipped_unreadable += 1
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
        "coverage": {
            "deny_file_requested": bool(args.deny_file),
            "deny_file_used": bool(deny),
            "scanned": scanned,
            "skipped_too_large": skipped_too_large,
            "skipped_unreadable": skipped_unreadable,
            "token_rules": sorted(TOKEN_PATTERNS),
            "suffixes": sorted(TEXT_SUFFIXES),
            "history_scan_performed": False,
        },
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

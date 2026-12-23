#!/usr/bin/env python3
"""Verify canonical AMBP R4 tables are reproducible from the source generator."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence" / "loop" / "r5" / "generator-parity.json"
GENERATED_DIRS = ["AMBP/acceptance"]
GENERATED_FILES = [
    "AMBP/sources.json",
    "AMBP/openspec/changes/build-apgge/specs/apgge/spec.md",
    "evidence/source/source-inventory.json",
]


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_bytes(data: bytes) -> bytes:
    """Normalize UTF-8 text line endings so Windows/Linux parity digests agree."""
    if b"\x00" in data[:4096]:
        return data
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return data
    return data.replace(b"\r\n", b"\n")


def generated_paths(root: Path) -> list[str]:
    paths: set[str] = set(GENERATED_FILES)
    for rel_dir in GENERATED_DIRS:
        base = root / rel_dir
        if base.is_dir():
            for p in base.rglob("*"):
                if p.is_file() and "__pycache__" not in p.parts:
                    paths.add(p.relative_to(root).as_posix())
    return sorted(paths)


def digest_set(root: Path) -> tuple[list[dict], str]:
    rows = []
    for rel in generated_paths(root):
        p = root / rel
        if not p.is_file():
            rows.append({"path": rel, "exists": False})
            continue
        data = canonical_bytes(p.read_bytes())
        rows.append({"path": rel, "exists": True, "bytes": len(data), "sha256": sha_bytes(data)})
    canonical = json.dumps(rows, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return rows, sha_bytes(canonical)


def main() -> int:
    ignore = shutil.ignore_patterns(
        ".git", "node_modules", "dist", "deliverables", "evidence",
        "workstreams", "screenshots", "__pycache__", ".pytest_cache", ".vite",
    )
    with tempfile.TemporaryDirectory(prefix="apgge-r5-parity-") as td:
        temp = Path(td) / "repo"
        shutil.copytree(ROOT, temp, ignore=ignore)
        # evidence/source exists in canonical but was ignored for the copy; the
        # generator recreates it.
        commands = [
            [sys.executable, "-B", "scripts/extract_source_tables.py"],
            [sys.executable, "-B", "scripts/build_source_inventory.py"],
            [sys.executable, "-B", "scripts/build_ambp_artifacts.py"],
            [sys.executable, "-B", "scripts/build_openspec_spec.py"],
        ]
        logs = []
        exit_code = 0
        for cmd in commands:
            proc = subprocess.run(cmd, cwd=temp, text=True, capture_output=True, timeout=120)
            out = (proc.stdout or "")[-2000:].replace(str(temp), "<TEMP>").replace(str(ROOT), "<ROOT>")
            err = (proc.stderr or "")[-2000:].replace(str(temp), "<TEMP>").replace(str(ROOT), "<ROOT>")
            # Normalize the interpreter path so parity evidence is identical on
            # Windows and Linux (the CI drift gate compares this tracked file).
            normalized_cmd = ["python"] + [str(part) for part in cmd[1:]]
            logs.append({"command": " ".join(normalized_cmd), "exit": proc.returncode, "stdout": out, "stderr": err})
            if proc.returncode != 0:
                exit_code = proc.returncode
                break
        canonical_rows, canonical_digest = digest_set(ROOT)
        rebuilt_rows, rebuilt_digest = digest_set(temp)
        canon_by = {r["path"]: r for r in canonical_rows}
        rebuilt_by = {r["path"]: r for r in rebuilt_rows}
        changed = []
        for rel in sorted(set(canon_by) | set(rebuilt_by)):
            if canon_by.get(rel) != rebuilt_by.get(rel):
                changed.append(rel)
        ok = exit_code == 0 and not changed and canonical_digest == rebuilt_digest
        report = {
            "schema_version": 1,
            "evidence_environment": "TEST_ENV_ONLY",
            "verdict": "GENERATOR_PARITY_PASS" if ok else "GENERATOR_PARITY_FAIL",
            "canonical_files": len(canonical_rows),
            "rebuilt_files": len(rebuilt_rows),
            "changed_files": changed,
            "canonical_manifest_digest": canonical_digest,
            "rebuilt_manifest_digest": rebuilt_digest,
            "commands": logs,
            "claim_boundary": "Local deterministic rebuild parity only; not product or Mission acceptance.",
        }
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: report[k] for k in ("verdict", "canonical_files", "rebuilt_files", "changed_files", "canonical_manifest_digest", "rebuilt_manifest_digest")}, ensure_ascii=False))
        return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

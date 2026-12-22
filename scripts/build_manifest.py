#!/usr/bin/env python3
"""Build or verify a SHA-256 delivery manifest with safe relative paths."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

EXCLUDE_DIRS = {".git", "__pycache__", ".pytest_cache", ".deps", "node_modules", ".vite"}
EXCLUDE_FILES = {"DELIVERY-MANIFEST.json"}


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inventory(root: Path) -> list[dict]:
    files = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.is_symlink():
            continue
        rel = p.relative_to(root)
        if any(part in EXCLUDE_DIRS for part in rel.parts) or rel.as_posix() in EXCLUDE_FILES:
            continue
        files.append({"path": rel.as_posix(), "bytes": p.stat().st_size, "sha256": sha_file(p)})
    return files


def canonical_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def build(root: Path) -> dict:
    files = inventory(root)
    body = {"schema_version": 1, "root_label": "APGGE", "file_count": len(files), "total_bytes": sum(f["bytes"] for f in files), "files": files}
    body["manifest_digest"] = hashlib.sha256(canonical_json(body).encode("utf-8")).hexdigest()
    return body


def verify(root: Path, manifest: dict) -> list[str]:
    errors: list[str] = []
    expected = {f["path"]: f for f in manifest.get("files", [])}
    actual = {f["path"]: f for f in inventory(root)}
    for path in sorted(set(expected) - set(actual)):
        errors.append(f"MISSING:{path}")
    for path in sorted(set(actual) - set(expected)):
        errors.append(f"UNLISTED:{path}")
    for path in sorted(set(expected) & set(actual)):
        if expected[path].get("sha256") != actual[path]["sha256"] or expected[path].get("bytes") != actual[path]["bytes"]:
            errors.append(f"DRIFT:{path}")
    body = {k: v for k, v in manifest.items() if k != "manifest_digest"}
    if manifest.get("manifest_digest") != hashlib.sha256(canonical_json(body).encode("utf-8")).hexdigest():
        errors.append("MANIFEST_DIGEST_MISMATCH")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--out", type=Path, default=Path("DELIVERY-MANIFEST.json"))
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    root = args.root.resolve()
    out = args.out if args.out.is_absolute() else root / args.out
    if args.verify:
        manifest = json.loads(out.read_text(encoding="utf-8"))
        errors = verify(root, manifest)
        print(json.dumps({"ok": not errors, "errors": errors[:20], "file_count": manifest.get("file_count")}, ensure_ascii=False))
        return 0 if not errors else 1
    manifest = build(root)
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, "file_count": manifest["file_count"], "manifest_digest": manifest["manifest_digest"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Package the built APGGE web deliverable and reproducible source archive."""

from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "deliverables"
EVIDENCE = ROOT / "evidence" / "implementation"


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def add_tree(zf: zipfile.ZipFile, base: Path, include: set[str] | None = None) -> int:
    count = 0
    for p in sorted(base.rglob("*")):
        if not p.is_file() or p.is_symlink():
            continue
        rel = p.relative_to(base).as_posix()
        if include is not None and rel not in include:
            continue
        zf.write(p, rel)
        count += 1
    return count


def main() -> int:
    dist = ROOT / "dist"
    if not dist.is_dir() or not (dist / "index.html").is_file():
        raise SystemExit("dist is missing; run npm run build first")
    version = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
    OUT.mkdir(parents=True, exist_ok=True)
    EVIDENCE.mkdir(parents=True, exist_ok=True)

    web_zip = OUT / f"apgge-{version}-web.zip"
    with zipfile.ZipFile(web_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        web_files = add_tree(zf, dist)

    source_zip = OUT / f"apgge-{version}-source.zip"
    source_items: list[Path] = []
    for name in (
        "package.json", "package-lock.json", "tsconfig.json", "vite.config.ts",
        "vitest.config.ts", "index.html", "breakwater.html", "windforge.html",
        "holdout.html", "README.md", "AGENTS.md", "IMPLEMENTATION-GOAL.md",
        "IMPLEMENTATION-PLAN.md", "IMPLEMENTATION-TASKS.tsv", "IMPLEMENTATION-DAG.tsv",
        f"RELEASE-v{version}.md", "RELEASE-v0.1.0.md", "CLOSEOUT.md", "HANDOFF.md", "LICENSE-PENDING.md",
        "THIRD_PARTY_NOTICES.md", "sbom.json", "ASSET-MANIFEST.json",
    ):
        p = ROOT / name
        if p.is_file():
            source_items.append(p)
    for folder, patterns in (
        ("src", ("*",)),
        ("public", ("*",)),
        ("tests", ("*",)),
        ("scripts", ("*.py",)),
        ("docs", ("*.md",)),
        ("AMBP/r2", ("*",)),
        ("orchestration/loop-r2", ("*",)),
    ):
        base = ROOT / folder
        if base.is_dir():
            for p in sorted(base.rglob("*")):
                if p.is_file() and not p.is_symlink() and "/__pycache__/" not in p.as_posix():
                    source_items.append(p)
    with zipfile.ZipFile(source_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in source_items:
            zf.write(p, p.relative_to(ROOT).as_posix())

    evidence_zip = OUT / f"apgge-{version}-evidence.zip"
    evidence_items: list[Path] = []
    for name in (f"RELEASE-v{version}.md", "RELEASE-v0.1.0.md", "CLOSEOUT.md", "HANDOFF.md"):
        p = ROOT / name
        if p.is_file():
            evidence_items.append(p)
    for folder in ("evidence/implementation", "AMBP/r1", "AMBP/r2", "evidence/loop/r2", "orchestration/loop-r2", "workstreams/loop-r2", f"evidence/release/v{version}"):
        base = ROOT / folder
        if base.is_dir():
            for p in sorted(base.rglob("*")):
                if not p.is_file() or p.is_symlink():
                    continue
                if p.name == "package-receipt.json":
                    continue
                evidence_items.append(p)
    for name in ("evidence/loop/verify-raw.json", "evidence/loop/bundle-info.txt",
                 "evidence/secret-scan.json", "docs/IMPLEMENTATION-REPORT.md",
                 "docs/GDD.md", "docs/ART-DIRECTION.md", "docs/releases/v0.1.0.md",
                 f"docs/releases/v{version}.md",
                 "evidence/oracle-freeze.json"):
        p = ROOT / name
        if p.is_file():
            evidence_items.append(p)
    with zipfile.ZipFile(evidence_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in evidence_items:
            zf.write(p, p.relative_to(ROOT).as_posix())

    packages = []
    for p, kind, count in (
        (web_zip, "playable-web-build", web_files),
        (source_zip, "reproducible-source", len(source_items)),
        (evidence_zip, "test-evidence-bundle", len(evidence_items)),
    ):
        packages.append({
            "kind": kind,
            "path": p.relative_to(ROOT).as_posix(),
            "bytes": p.stat().st_size,
            "sha256": sha(p),
            "files": count,
        })
    sums_path = OUT / "SHA256SUMS.txt"
    sums_path.write_text(
        "".join(f"{item['sha256']}  {Path(item['path']).name}\n" for item in packages),
        encoding="utf-8",
    )
    packages.append({
        "kind": "sha256-checksums",
        "path": sums_path.relative_to(ROOT).as_posix(),
        "bytes": sums_path.stat().st_size,
        "sha256": sha(sums_path),
        "files": 1,
    })
    report = {
        "schema_version": 1,
        "version": version,
        "packages": packages,
        "notes": "Web package is directly servable; source package rebuilds with npm ci && npm run qa; evidence package carries QA, screenshots, receipts and closeout.",
    }
    (EVIDENCE / "package-receipt.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

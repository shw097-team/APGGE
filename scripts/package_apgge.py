#!/usr/bin/env python3
"""Package the APGGE 0.2.0 built web deliverable, source and R5 evidence archives."""

from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "deliverables"
RELEASE_EVIDENCE = ROOT / "evidence" / "release" / "v0.2.0"


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def add_file(zf: zipfile.ZipFile, path: Path, arc: str, seen: set[str]) -> int:
    if not path.is_file() or path.is_symlink() or "__pycache__" in path.parts:
        return 0
    if arc in seen:
        return 0
    zf.write(path, arc)
    seen.add(arc)
    return 1


def add_tree(zf: zipfile.ZipFile, base: Path, seen: set[str], *, include: set[str] | None = None) -> int:
    count = 0
    if not base.is_dir():
        return 0
    for p in sorted(base.rglob("*")):
        if not p.is_file() or p.is_symlink() or "__pycache__" in p.parts or p.name.endswith((".pyc", ".pyo")):
            continue
        rel = p.relative_to(base).as_posix()
        if include is not None and rel not in include:
            continue
        count += add_file(zf, p, p.relative_to(ROOT).as_posix(), seen)
    return count


def main() -> int:
    dist = ROOT / "dist"
    if not dist.is_dir() or not (dist / "index.html").is_file():
        raise SystemExit("dist is missing; run npm run build first")
    version = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
    if version != "0.2.0":
        raise SystemExit(f"expected release version 0.2.0, got {version}")
    OUT.mkdir(parents=True, exist_ok=True)
    RELEASE_EVIDENCE.mkdir(parents=True, exist_ok=True)

    web_zip = OUT / f"apgge-{version}-web.zip"
    with zipfile.ZipFile(web_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        seen: set[str] = set()
        web_files = add_tree(zf, dist, seen)

    source_zip = OUT / f"apgge-{version}-source.zip"
    with zipfile.ZipFile(source_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        seen = set()
        source_files = 0
        for name in (
            "package.json", "package-lock.json", "tsconfig.json", "vite.config.ts",
            "vitest.config.ts", "index.html", "breakwater.html", "windforge.html",
            "holdout.html", "sealed-holdout.html", "README.md", "AGENTS.md",
            "GOAL.md", "PLAN.md", "task-list.tsv", "DAG.tsv", "LICENSE",
            "THIRD_PARTY_NOTICES.md", "sbom.json", "ASSET-MANIFEST.json",
            "DELIVERY-MANIFEST.json", "CLOSEOUT.md", "HANDOFF.md",
            "RELEASE-v0.1.0.md", "RELEASE-v0.1.1.md", "RELEASE-v0.2.0.md",
        ):
            p = ROOT / name
            if p.is_file():
                source_files += add_file(zf, p, name, seen)
        for folder in (
            "src", "public", "tests", "scripts", "docs", "assets", "benches",
            "benchmarks", "AMBP", "orchestration/loop-r5", "workstreams/loop-r5",
        ):
            source_files += add_tree(zf, ROOT / folder, seen)

    evidence_zip = OUT / f"apgge-{version}-evidence.zip"
    with zipfile.ZipFile(evidence_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        seen = set()
        evidence_files = 0
        for name in (
            "README.md", "AGENTS.md", "CLOSEOUT.md", "HANDOFF.md",
            "RELEASE-v0.1.0.md", "RELEASE-v0.1.1.md", "RELEASE-v0.2.0.md",
            "DELIVERY-MANIFEST.json", "LICENSE", "docs/RIGHTS.md",
        ):
            p = ROOT / name
            if p.is_file():
                evidence_files += add_file(zf, p, name, seen)
        for folder in (
            "evidence/loop/r5", "evidence/loop/legacy", "evidence/implementation",
            "evidence/release/v0.2.0", "orchestration/loop-r5", "docs", "AMBP/r5",
            "AMBP/r4",
        ):
            evidence_files += add_tree(zf, ROOT / folder, seen)
        for name in ("evidence/oracle-freeze.json",):
            p = ROOT / name
            if p.is_file():
                evidence_files += add_file(zf, p, name, seen)

    packages = []
    for p, kind, count in (
        (web_zip, "playable-web-build", web_files),
        (source_zip, "reproducible-source", source_files),
        (evidence_zip, "test-evidence-bundle", evidence_files),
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
        "kind": "APGGE_RELEASE_PACKAGE_RECEIPT",
        "version": version,
        "release_tag": f"v{version}",
        "ambp_revision": "2026.12.23-r5-apgge-ambp",
        "packages": packages,
        "notes": "Web package serves directly; source package includes R5 AMBP, tests, scripts, assets and benchmarks; evidence package includes R5 raw/generated evidence and closeout. Previous v0.1.0/v0.1.1 deliverables are preserved unchanged.",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
    }
    (RELEASE_EVIDENCE / "package-receipt.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

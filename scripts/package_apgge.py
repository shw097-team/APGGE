#!/usr/bin/env python3
"""Package the APGGE v0.3.0 R6-hardened web, source and evidence archives."""

from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "deliverables"
FIXED_ZIP_TIME = (2026, 12, 23, 0, 0, 0)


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
    info = zipfile.ZipInfo(arc, date_time=FIXED_ZIP_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.create_system = 3  # fixed Unix creator tag so Windows/Linux headers agree
    info.external_attr = 0o644 << 16
    data = path.read_bytes()
    # Archive text as canonical LF so Windows/local and Linux/CI checkouts
    # produce byte-identical deterministic ZIPs for the CI drift gate.
    if b"\x00" not in data[:4096]:
        try:
            data.decode("utf-8")
            data = data.replace(b"\r\n", b"\n")
        except UnicodeDecodeError:
            pass
    zf.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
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
    release_evidence = ROOT / "evidence" / "release" / f"v{version}"
    OUT.mkdir(parents=True, exist_ok=True)
    release_evidence.mkdir(parents=True, exist_ok=True)

    web_zip = OUT / f"apgge-{version}-web.zip"
    with zipfile.ZipFile(web_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        seen: set[str] = set()
        web_files = add_tree(zf, dist, seen)

    source_zip = OUT / f"apgge-{version}-source.zip"
    with zipfile.ZipFile(source_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        seen = set()
        source_files = 0
        source_names = [
            "package.json", "package-lock.json", "tsconfig.json", "vite.config.ts",
            "vitest.config.ts", "index.html", "breakwater.html", "windforge.html",
            "holdout.html", "sealed-holdout.html", "README.md", "AGENTS.md",
            "GOAL.md", "PLAN.md", "task-list.tsv", "DAG.tsv", "LICENSE",
            "THIRD_PARTY_NOTICES.md", "sbom.json", "ASSET-MANIFEST.json",
            "REUSE.toml", "LICENSES/MIT.txt", "LICENSES/LicenseRef-Owner-Controlled-Input.txt",
            "DELIVERY-MANIFEST.json", "CLOSEOUT.md", "HANDOFF.md",
            "RELEASE-v0.1.0.md", "RELEASE-v0.1.1.md", "RELEASE-v0.2.0.md", "RELEASE-v0.2.1.md", "RELEASE-v0.2.2.md", "RELEASE-v0.2.3.md", "RELEASE-v0.2.4.md", "RELEASE-v0.2.5.md", "RELEASE-v0.2.6.md", "RELEASE-v0.2.7.md", "RELEASE-v0.2.8.md", "RELEASE-v0.2.9.md", "RELEASE-v0.3.0.md",
        ]
        for name in source_names:
            p = ROOT / name
            if p.is_file():
                source_files += add_file(zf, p, name, seen)
        for folder in (
            "src", "public", "tests", "scripts", "docs", "assets", "benches",
            "benchmarks", "AMBP", "orchestration/loop-r5", "orchestration/loop-r6",
            "workstreams/loop-r5", "workstreams/loop-r6",
        ):
            source_files += add_tree(zf, ROOT / folder, seen)

    evidence_zip = OUT / f"apgge-{version}-evidence.zip"
    with zipfile.ZipFile(evidence_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        seen = set()
        evidence_files = 0
        evidence_names = [
            "README.md", "AGENTS.md", "CLOSEOUT.md", "HANDOFF.md",
            "RELEASE-v0.1.0.md", "RELEASE-v0.1.1.md", "RELEASE-v0.2.0.md", "RELEASE-v0.2.1.md", "RELEASE-v0.2.2.md", "RELEASE-v0.2.3.md", "RELEASE-v0.2.4.md", "RELEASE-v0.2.5.md", "RELEASE-v0.2.6.md", "RELEASE-v0.2.7.md", "RELEASE-v0.2.8.md", "RELEASE-v0.2.9.md", "RELEASE-v0.3.0.md",
            "DELIVERY-MANIFEST.json", "LICENSE", "docs/RIGHTS.md",
            "REUSE.toml", "LICENSES/MIT.txt", "LICENSES/LicenseRef-Owner-Controlled-Input.txt",
        ]
        for name in evidence_names:
            p = ROOT / name
            if p.is_file():
                evidence_files += add_file(zf, p, name, seen)
        for folder in (
            "evidence/loop/r5", "evidence/loop/r6", "evidence/loop/legacy", "evidence/implementation",
            "evidence/release/v0.2.0", "evidence/release",
            "orchestration/loop-r5", "orchestration/loop-r6", "workstreams/loop-r6",
            "docs", "AMBP/r5", "AMBP/r6", "AMBP/r4",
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
        "notes": "Web package serves directly; source package includes R5 AMBP plus R6 audit/remediation code, tests, scripts, assets and benchmarks; evidence package includes R5/R6 local evidence and closeout. Previous v0.1.0/v0.1.1/v0.2.0 deliverables are preserved unchanged. Local structural claims only.",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
    }
    (release_evidence / "package-receipt.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

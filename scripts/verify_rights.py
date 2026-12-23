#!/usr/bin/env python3
"""Fail-closed local rights/SBOM consistency check (not a legal certification)."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    errors: list[str] = []
    sbom_path = ROOT / "sbom.json"
    asset_path = ROOT / "ASSET-MANIFEST.json"
    notices_path = ROOT / "THIRD_PARTY_NOTICES.md"
    for p in (sbom_path, asset_path, notices_path):
        if not p.is_file() or p.stat().st_size < 50:
            errors.append(f"MISSING:{p.name}")
    if sbom_path.is_file():
        sbom = json.loads(sbom_path.read_text(encoding="utf-8"))
        names = {p["name"] for p in sbom.get("packages", [])}
        pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        for dep in list(pkg.get("dependencies", {})) + list(pkg.get("devDependencies", {})):
            if dep not in names:
                errors.append(f"DEP_NOT_IN_SBOM:{dep}")
    if asset_path.is_file():
        assets = json.loads(asset_path.read_text(encoding="utf-8"))
        if assets.get("imported_third_party_assets") != []:
            errors.append("UNEXPECTED_IMPORTED_ASSET_CLAIM")
        if assets.get("license_status") != "OWNER_LICENSE_PENDING":
            errors.append("LICENSE_STATUS_MUST_REMAIN_PENDING")
    if (ROOT / "LICENSE-PENDING.md").is_file():
        # A pending Owner license is allowed, but no doc may claim HG07 PASS.
        for rel in ("README.md", "RELEASE-v0.1.0.md", "RELEASE-v0.1.1.md", "CLOSEOUT.md", "HANDOFF.md"):
            p = ROOT / rel
            if p.is_file():
                text = p.read_text(encoding="utf-8", errors="ignore")
                if "HG07 PASS" in text or "HG07: PASS" in text:
                    errors.append(f"FALSE_RIGHTS_PASS:{rel}")
    report = {
        "schema_version": 1,
        "verdict": "LOCAL_STRUCTURAL_PASS_WITH_LICENSE_HOLD" if not errors else "HOLD",
        "errors": errors,
        "claim_boundary": "Not a legal opinion, OSV scan, REUSE audit, or HG07 formal pass.",
    }
    print(json.dumps(report, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())

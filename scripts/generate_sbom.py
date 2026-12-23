#!/usr/bin/env python3
"""Generate a local SBOM and third-party notices from package-lock.json."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    version = pkg.get("version", "0.0.0")
    lock = json.loads((ROOT / "package-lock.json").read_text(encoding="utf-8"))
    packages = []
    for key, meta in sorted(lock.get("packages", {}).items()):
        if not key:
            continue
        name = key.removeprefix("node_modules/")
        packages.append({
            "name": name,
            "version": meta.get("version", "UNKNOWN"),
            "license": meta.get("license", "UNKNOWN"),
            "dev": bool(meta.get("dev", False)),
            "resolved": meta.get("resolved", ""),
            "integrity": meta.get("integrity", ""),
        })
    sbom = {
        "schema_version": 1,
        "format": "APGGE-LOCAL-SBOM-NOT-CERTIFIED",
        "project": {"name": "apgge", "version": version, "license": "OWNER_LICENSE_PENDING"},
        "generated_from": "package-lock.json",
        "tool": "scripts/generate_sbom.py (local deterministic generator; not Syft/CycloneDX certified)",
        "packages": packages,
        "limitations": [
            "No OSV vulnerability scan or REUSE compliance run",
            "No external legal review; Owner license remains pending",
        ],
    }
    (ROOT / "sbom.json").write_text(json.dumps(sbom, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Third-Party Notices (Local SBOM Projection)",
        "",
        "This file is generated from `package-lock.json` by `scripts/generate_sbom.py`.",
        "It records license metadata only; it is not a legal opinion, OSV scan, or formal rights qualification.",
        "The APGGE repository license remains pending Owner selection (`LICENSE-PENDING.md`).",
        "",
        "| Package | Version | License | Dev |",
        "|---|---:|---|---|",
    ]
    for p in packages:
        lines.append(f"| `{p['name']}` | {p['version']} | {p['license']} | {'yes' if p['dev'] else 'no'} |")
    lines += [
        "",
        "Direct runtime dependency: `three@0.188.0` (MIT).",
        "Direct build/test dependencies are listed in `package.json` and pinned in `package-lock.json`.",
        f"No third-party art, model, texture, audio or asset pack is imported by the APGGE {version} product.",
    ]
    (ROOT / "THIRD_PARTY_NOTICES.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, "packages": len(packages), "sbom": "sbom.json", "notices": "THIRD_PARTY_NOTICES.md"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

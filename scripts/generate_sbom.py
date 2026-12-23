#!/usr/bin/env python3
"""Generate APGGE R6 local SBOM and third-party notices from package-lock.json."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def main() -> int:
    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    version = pkg.get("version", "0.0.0")
    lock = json.loads((ROOT / "package-lock.json").read_text(encoding="utf-8"))
    packages = []; unknown = []
    for key, meta in sorted(lock.get("packages", {}).items()):
        if not key: continue
        name = key.removeprefix("node_modules/")
        lic = meta.get("license", "UNKNOWN")
        if not lic or lic == "UNKNOWN": unknown.append(name); lic = "UNKNOWN"
        packages.append({"name": name, "version": meta.get("version", "UNKNOWN"), "license": lic,
                         "dev": bool(meta.get("dev", False)), "resolved": meta.get("resolved", ""), "integrity": meta.get("integrity", "")})
    sbom = {"schema_version": 1, "format": "APGGE-LOCAL-SBOM-R6", "revision": "2026.12.23-r5-apgge-ambp/r6-hardening",
            "project": {"name": "APGGE", "package": "apgge", "version": version, "license": "MIT", "license_basis": "Owner-authorized local implementation hardening; source/ referenced documents excluded from relicensing; local engineering record not legal certification"},
            "generated_from": "package-lock.json", "tool": "scripts/generate_sbom.py (local deterministic generator; CycloneDX/SPDX-compatible fields; not external legal certification)",
            "packages": packages, "package_count": len(packages), "unknown_license_packages": unknown,
            "asset_provenance": "ASSET-MANIFEST.json; assets/generated/*.glb via scripts/build_procedural_assets.py + scripts/blender_generate_r5.py",
            "limitations": ["Local deterministic SBOM/rights register only; R6 records online OSV/REUSE and external legal review as open gates, not claimed", "No third-party art/model/texture/audio pack is imported"]}
    (ROOT / "sbom.json").write_text(json.dumps(sbom, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Third-Party Notices (APGGE R6 Local SBOM Projection)", "",
             "Generated from `package-lock.json` by `scripts/generate_sbom.py`; records license metadata only, not a legal opinion.",
             "APGGE repository-authored code and generated assets are MIT licensed (`LICENSE`); source reference documents remain Owner-controlled inputs.", "",
             "| Package | Version | License | Dev |", "|---|---:|---|---|"]
    for p in packages: lines.append(f"| `{p['name']}` | {p['version']} | {p['license']} | {'yes' if p['dev'] else 'no'} |")
    lines += ["", "Direct runtime dependency: `three@0.188.0` (MIT).", "No third-party art, model, texture or audio asset pack is imported by APGGE R5."]
    (ROOT / "THIRD_PARTY_NOTICES.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"ok": not unknown, "packages": len(packages), "unknown": unknown}, ensure_ascii=False))
    return 0 if not unknown else 1
if __name__ == "__main__": raise SystemExit(main())

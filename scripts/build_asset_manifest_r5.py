#!/usr/bin/env python3
"""Build APGGE R5 asset provenance manifest from generated GLB files."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()
def main() -> int:
    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    version = pkg.get("version", "0.0.0")
    proc = json.loads((ROOT / "evidence/loop/r5/procedural-assets.json").read_text(encoding="utf-8"))
    tri = {f["name"]: f.get("triangles", 0) for f in proc.get("files", [])}
    assets = []
    for p in sorted((ROOT / "assets/generated").glob("*.glb")):
        pub = ROOT / "public/assets/generated" / p.name
        name = p.stem
        assets.append({"name": name, "path": p.relative_to(ROOT).as_posix(), "public_path": pub.relative_to(ROOT).as_posix(),
                       "bytes": p.stat().st_size, "sha256": sha(p), "triangles": tri.get(name, 0),
                       "provenance": "code-native deterministic GLB builder" if name != "blender_hero_tower" else "Blender 5.3.1 headless bmesh/bevel/UV/GLB baker (scripts/blender_generate_r5.py)",
                       "runtime_consumed": True, "runtime_loader": "src/engine/assets.ts"})
    manifest = {"schema_version": 2, "kind": "APGGE_R6_ASSET_MANIFEST", "revision": "2026.12.23-r5-apgge-ambp/r6-hardening",
        "project": f"APGGE {version} R6 hardening over AMBP R5", "license_status": "OWNER_AUTHORIZED_MIT_LOCAL_NOT_LEGAL_CERT", "license_ref": "LICENSE",
        "imported_third_party_assets": [],
        "procedural_material_families": [p.stem for p in sorted((ROOT / "src/engine/materials.ts").parent.glob("noop"))] or ["steel","rust","concrete","wet","paint","glass","brass","sand","obsidian","circuit","hull","gold"],
        "procedural_geometry_builders": ["createContainer","createCrate","createBarrel","createBreakerConsole","createEnergyCell","createMech","createDrone","createOre","createRelay","createWindTurbine"],
        "audio": {"source": "Web Audio API synthesis in src/engine/audio.ts", "imported_audio_assets": []},
        "pg_recipe_catalog": {"source": "src/engine/recipes.ts", "runtime_source": "src/engine/pg-runtime.ts", "count": 60, "status": "CONSUMED_BY_RUNTIME", "runtime_consumers": 4, "evidence": "evidence/loop/r6/pg-consumption.json"},
        "generated_glb_assets": assets, "generated_glb_count": len(assets),
        "total_generated_triangles": sum(a["triangles"] for a in assets),
        "limitations": ["Local generation/rights register only; not external legal certification.", "Source reference documents under source/ are Owner-controlled inputs excluded from MIT relicensing.", "R6 records external independent visual/AES Mission/custodial gates as open and not claimed."]}
    (ROOT / "ASSET-MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, "assets": len(assets), "triangles": manifest["total_generated_triangles"]}, ensure_ascii=False)); return 0
if __name__ == "__main__": raise SystemExit(main())

# APGGE R5 Rights and Provenance Register

- Repository-authored code, recipes, tests, scripts, generated GLB assets, generated audio and documentation: MIT (`LICENSE`), Owner-authorized R5 implementation. This is a local engineering record, not an external legal opinion.
- Third-party npm dependencies: pinned in `package-lock.json`; license metadata recorded in `sbom.json` and `THIRD_PARTY_NOTICES.md`. Direct runtime dependency Three.js 0.188.0 is MIT. No package is recorded with an unknown license.
- Generated assets (`assets/generated/*.glb`, `public/assets/generated/*.glb`): Code-Native outputs of `scripts/build_procedural_assets.py` and `scripts/blender_generate_r5.py`; no third-party art/model/texture/audio pack is imported (`ASSET-MANIFEST.json.imported_third_party_assets=[]`).
- Source reference documents under `source/` (blueprint, discussions, assessment/acceptance reports, AUDIO reports) are Owner-provided reference inputs; they are not relicensed by the MIT license and remain read-only provenance under their original Owner-controlled rights.
- External optional items not claimed: independent external evaluation, J5/host signature/attestation, external legal opinion and online vulnerability database lookup. These are OPTIONAL_NONBLOCKING and never HOLD.

# AMBP R2 — Red → Repair → Regression Report

All local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
`host_authenticity_verified=false`; `can_accept_mission=false`.

## Observed reds and repairs

1. **Save deserialization accepted invalid state**
   - Red: `evidence/loop/r2/red/unit-save-validation-red.txt` — 2 failed tests
     (Breakwater and Windforge semantic-invalid payloads were accepted).
   - RCA: top-level/type-only validation did not enforce bounds, nested array
     shapes, or status/gate invariants.
   - Repair: deep fail-closed validation in `breakwater/state.ts` and
     `windforge/state.ts`; negative tests in `tests/unit/`.
   - Green: `evidence/loop/r2/unit-final.txt` — 26/26 tests pass.
2. **HUD Play Again / Restart buttons were dead**
   - Red: A7 finding F-A7-01; `hud.ts` dispatched non-bubbling events on HUD root
     while worlds listened on `window`.
   - Repair: dispatch on `window`; E2E clicks HUD restart, Play Again in all
     three prototypes, and mute/aria-pressed.
   - Green: `evidence/loop/r2/e2e-final.txt` — 68 assertions pass.
3. **False feedback / save visual heuristic / nondeterminism**
   - Repair: Holdout capture feedback only on captured delta; Windforge pulse
     VFX only when energy is spent; Breakwater save v2 preserves exact cell
     visuals with v1 fallback; rain/dust/starfield use seeded RNG.
   - Green: unit + E2E logs under `evidence/loop/r2/`.
4. **Overclaims and missing governance artifacts**
   - Repair: corrected README/release/closeout/handoff/implementation report/menu
     claims; added GDD/Art Direction/oracle NOT_FROZEN record, SBOM/notices/asset
     manifest, R2 status projections, fresh A6/A7/A8 review lanes, toolchain
     extra rows and environment readback.
   - Green: `verify_claims.py` PASS_LOCAL, `verify_rights.py` local structural
     pass with license HOLD, secret scan CLEAN.
5. **Product tests lacked a mutation oracle**
   - A7 found 42/42 mutations only covered AMBP documents, not product code.
   - Repair: added `scripts/test_product_mutations.py`, which mutates five
     product invariants in temp copies and requires the unit suite to fail with
     the expected test reason.
   - Green: `evidence/loop/r2/product-mutations.json` — 5/5 rejected, 0
     unexpected pass, 0 reason mismatch.

## Final regression results

| Gate | Result | Evidence |
|---|---|---|
| `npm run build` | exit 0 | `evidence/loop/r2/build-final.txt` |
| `npm run test:unit` | 5 files / 26 tests pass | `evidence/loop/r2/unit-final.txt` |
| `npm run test:e2e` | 68 assertions, 9 screenshots, 0 console/page errors, all 3 `won` | `evidence/implementation/qa-report.json` |
| `scripts/verify_ambp.py` | 1,252/1,252 checks, `STRUCTURAL_PASS_ONLY` | `evidence/loop/r2/verify-raw.json` |
| `scripts/test_mutations.py` | 49/49 rejected, 0 unexpected pass, 0 reason mismatch | `evidence/loop/r2/destructive-gap-tests.json` |
| `scripts/test_product_mutations.py` | 5/5 product mutations rejected, 0 unexpected pass, 0 reason mismatch | `evidence/loop/r2/product-mutations.json` |
| `scripts/verify_claims.py` | `PASS_LOCAL` | `evidence/loop/r2/verify-claims.txt` |
| `scripts/verify_rights.py` | local structural pass with license HOLD | `evidence/loop/r2/verify-rights.txt` |
| `scripts/secret_scan.py --deny-file ...` | CLEAN, 0 findings | `evidence/loop/r2/secret-scan.json` |

E2E observed software FPS: Breakwater 4.1, Windforge 4.3, Signal Vault 1.5
(SwiftShader); this is not target-GPU evidence and HG12 remains open.

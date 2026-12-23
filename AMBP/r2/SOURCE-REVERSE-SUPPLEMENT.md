# AMBP R2 — Source Reverse Supplement

## Source lock

The three Owner source files remain read-only and match
`evidence/source/source-inventory.json`:

| Source | SHA-256 | Lines | Bytes |
|---|---|---:|---:|
| `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` | `12b36b20704e65eb7b1e1871e5c1a75c6723cd92fc8fed42c84ef85af4774e00` | 1,849 | 163,711 |
| `source/APGGE × AES_討論.md` | `ba9408359825954690cc0a637a79bce734cb09ece60138634a3b543e3299bd71` | 7,771 | 386,567 |
| `source/CNPGP_PGF & AVD_重構升級_討論-1.md` | `f726ee473565b0de230094754bf2047472dc1fb5030faf7cfe789d4e38ea802d` | 10,433 | 459,045 |

## Additional source-named tools added in R2

`Effigy`, `Spiffy Asset Studio`, `AssetFurnace`, `Dream Loop`, `Optuna`,
`pymoo`, `threejs-generator`, `Procedural Texture Lab`, `Poly Haven`, and
`Godot GUT` are now explicitly dispositioned in `toolchain-coverage.tsv`
(`EXTRA-01..10`) with source locators. None is counted as consumed.

## Known unresolved traceability gaps

- `AMBP/bundle/discovery.json` is compiler-generated and its item `refs` are
  empty; turn-level locators are not present in the frozen bundle.
- `AC-T01..T24` remain generic fail-closed templates rather than full
  source-specific adversarial fixtures.
- DeepSeek role conflict history is not fully represented in the frozen
  conflict ledger.

These gaps remain `HOLD` and require an approved recompile/source-revision
workflow; R2 does not hand-edit the bundle digest.

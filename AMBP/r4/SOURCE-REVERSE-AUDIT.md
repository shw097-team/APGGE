# AMBP R4 — Source Reverse Audit

## Locked source inputs

`source/` remains read-only and matches `evidence/source/source-inventory.json`:

- Blueprint: 163,711 bytes / 1,849 lines / SHA-256
  `12b36b20704e65eb7b1e1871e5c1a75c6723cd92fc8fed42c84ef85af4774e00`.
- APGGE × AES discussion: SHA-256
  `ba9408359825954690cc0a637a79bce734cb09ece60138634a3b543e3299bd71`.
- CNPGP PGF & AVD discussion: SHA-256
  `f726ee473565b0de230094754bf2047472dc1fb5030faf7cfe789d4e38ea802d`.
- AUDIO assessment inputs are retained as data inputs and hashed in
  `evidence/loop/r4/attachments.json` and `AMBP/sources.json`.

## Reverse closure

- 16 Owner intents remain present and mapped.
- 43 requirements each have at least one exact acceptance case.
- All 165 acceptance cases are unique, `NOT_RUN`, have valid gates/tasks and
  raw requirement paths.
- 28 R3 findings reverse-map one-to-one to `AC-R3-F01..F28` through
  `AMBP/acceptance/r4-obligations.tsv`.
- 15 gate reinforcements reference only existing exact cases and requirements.
- 7 stage rows reference existing exit cases; FINAL covers all 26 WP IDs.
- `discovery.json` compiled from R4 sources has non-empty refs for every
  source item; conflicts/rejections are preserved explicitly.

## Limit

This is a deterministic structural reverse audit. It does not claim full
semantic equivalence to every historical conversation turn beyond the mounted
blueprint, discussions, assessment reports and R3 findings recorded in the
manifest.

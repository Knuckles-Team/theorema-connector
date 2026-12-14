---
name: theorema-operations
skill_type: skill
domain: connector
description: Operate Theorema through its MCP tools. Use when reading or changing Theorema records.
---

# Theorema operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Oeis
- `oeis_sequence_search`: read. Search OEIS; pass fmt=json for machine-readable output.

## Lmfdb
- `lmfdb_ec_curvedata`: read. Elliptic curve data collection.
- `lmfdb_ec_galrep`: read. Elliptic curve Galois representations.
- `lmfdb_ec_nfcurves`: read. Elliptic curves over number fields.
- `lmfdb_ec_mwbsd`: read. Elliptic curve Mordell-Weil and BSD invariants.
- `lmfdb_nf_fields`: read. Number fields.
- `lmfdb_lf_fields`: read. L-function fields.
- `lmfdb_maass_newforms`: read. Maass newforms.
- `lmfdb_char_dirichlet`: read. Dirichlet characters.
- `lmfdb_belyi_galmaps`: read. Belyi maps.
- `lmfdb_artin_reps`: read. Artin representations.

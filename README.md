# theorema-connector

![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/theorema-connector)

> MCP connector for Theorema.

## Overview

The connector serves the Theorema API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `oeis_sequence_search` | Search OEIS; pass fmt=json for machine-readable output |
| `lmfdb_ec_curvedata` | Elliptic curve data collection |
| `lmfdb_ec_galrep` | Elliptic curve Galois representations |
| `lmfdb_ec_nfcurves` | Elliptic curves over number fields |
| `lmfdb_ec_mwbsd` | Elliptic curve Mordell-Weil and BSD invariants |
| `lmfdb_nf_fields` | Number fields |
| `lmfdb_lf_fields` | L-function fields |
| `lmfdb_maass_newforms` | Maass newforms |
| `lmfdb_char_dirichlet` | Dirichlet characters |
| `lmfdb_belyi_galmaps` | Belyi maps |
| `lmfdb_artin_reps` | Artin representations |

## Data sources

Declared in `theorema_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `oeis_oeis_sequence` | `oeis_sequence_search` | `OeisSequence` |
| `lmfdb_lmfdb_object` | `lmfdb_ec_curvedata` | `LmfdbObject` |

## Installation

The connector is not on a package index yet, so install it from the repository.

```bash
pip install "theorema-connector @ git+https://github.com/Knuckles-Team/theorema-connector"
theorema-connector --transport stdio
```

For HTTP, `theorema-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `THEOREMA_OEIS_BASE_URL` | Endpoint | The oeis API base URL. |
| `THEOREMA_LMFDB_BASE_URL` | Endpoint | The lmfdb API base URL. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/theorema-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/theorema-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.

# CONN-THEOREMA-CONNECTOR — Theorema connector

Owner: theorema-connector.

## Outcome

The Theorema connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Theorema.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Theorema operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Theorema tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Theorema upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Theorema record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which theorema sequences and LMFDB objects underpin the identity and taxon facts that concordance and fieldguide resolve?

- Join keys: OEIS sequence ids and LMFDB labels to QIDs and taxon names
- OWL: OeisSequence identitySequence core:Series; LmfdbObject objectIdentity core:Entity
- SHACL: every sequence names its series role; every LMFDB object is an entity
- UQL: SELECT ?s WHERE { ?s a th:OeisSequence ; th:identitySequence ?x }

The join properties the ontology declares for this question:

- `:identitySequence` joins `:OeisSequence` onto the declared core class `core:Series`.
- `:objectIdentity` joins `:LmfdbObject` onto the declared core class `core:ScientificEntity`.

### CQ-2 Which theorema sequences enumerate the mineral, compound and occurrence counts that periodica and stratigraph report?

- Join keys: count sequences to compound and deposit counts
- OWL: OeisSequence countSequence core:Metric
- SHACL: every count sequence is tied to the metric it enumerates
- UQL: SELECT ?s ?m WHERE { ?s a th:OeisSequence ; th:countSequence ?m }

The join properties the ontology declares for this question:

- `:countSequence` joins `:OeisSequence` onto the declared core class `core:Metric`.

### CQ-3 Which LMFDB objects carry the Galois and field structure that astrolabe orbits and concordance identities reference?

- Join keys: LMFDB curve and field labels to orbital and identity facts
- OWL: LmfdbObject galoisStructure core:Model
- SHACL: every Galois representation names its model
- UQL: SELECT ?o ?m WHERE { ?o a th:LmfdbObject ; th:galoisStructure ?m }

The join properties the ontology declares for this question:

- `:galoisStructure` joins `:LmfdbObject` onto the declared core class `core:Model`.

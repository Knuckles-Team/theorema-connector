# CONN-THEOREMA-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-THEOREMA-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `theorema_connector/ontology/theorema.ttl`.

## Record classes

- `OeisSequence` (Oeis Sequence) rolls up onto `core:Series`, `core:Concept`.
  - Source `oeis_oeis_sequence` read by `oeis_sequence_search`; the id is `id`; fields: `id` from `id`.
- `LmfdbObject` (Lmfdb Object) rolls up onto `core:ScientificEntity`, `core:Concept`.
  - Source `lmfdb_lmfdb_object` read by `lmfdb_ec_curvedata`; the id is `id`; fields: `id` from `id`.

## Ontology

Join properties the ontology declares:

- `identitySequence` joins `OeisSequence` onto the core class `Series`.
- `objectIdentity` joins `LmfdbObject` onto the core class `ScientificEntity`.
- `countSequence` joins `OeisSequence` onto the core class `Metric`.
- `galoisStructure` joins `LmfdbObject` onto the core class `Model`.

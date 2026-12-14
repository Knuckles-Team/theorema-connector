"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="oeis_sequence_search",
        source_id="oeis_oeis_sequence",
        record_type="OeisSequence",
        id_field="id",
        ontology_class="OeisSequence",
        fields={"id": "id"},
    ),
    source_meta(
        tool="lmfdb_ec_curvedata",
        source_id="lmfdb_lmfdb_object",
        record_type="LmfdbObject",
        id_field="id",
        ontology_class="LmfdbObject",
        fields={"id": "id"},
    ),
)

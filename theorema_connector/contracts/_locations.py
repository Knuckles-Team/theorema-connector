"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "oeis_oeis_sequence",
        ("OeisSequence",),
        "THEOREMA_OEIS_BASE_URL",
        "oeis_sequence_search",
        federation_key="id",
    ),
    DataLocation(
        "lmfdb_lmfdb_object",
        ("LmfdbObject",),
        "THEOREMA_LMFDB_BASE_URL",
        "lmfdb_ec_curvedata",
        federation_key="id",
    ),
)

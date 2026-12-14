"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .lmfdb_api import LMFDB_API_CONTRACTS, LMFDB_API_LINKS
from .oeis_search import OEIS_SEARCH_CONTRACTS, OEIS_SEARCH_LINKS

CONTRACTS = (*OEIS_SEARCH_CONTRACTS, *LMFDB_API_CONTRACTS)
LINKS = (*OEIS_SEARCH_LINKS, *LMFDB_API_LINKS)
ROLES = (
    BusinessRole(
        "steward",
        tasks=("oeis-search", "lmfdb-api"),
    ),
)

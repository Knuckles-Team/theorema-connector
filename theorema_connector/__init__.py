"""MCP connector for Theorema."""

from scion_sdk.connector import Connector

from .api_client import LmfdbApi, OeisApi
from .auth import get_lmfdb_client, get_oeis_client

connector = Connector(
    api=OeisApi,
    get_client=get_oeis_client,
    tool_prefix="oeis",
    verbose_targets=(
        {"client_cls": LmfdbApi, "get_client": get_lmfdb_client, "prefix": "lmfdb"},
    ),
    instructions="Operate Theorema. Read before you change; confirm before you delete.",
)

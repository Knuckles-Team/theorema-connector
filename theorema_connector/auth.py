"""The place each Theorema upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import LmfdbApi, OeisApi

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_oeis_http = client_factory(
    url_env="THEOREMA_OEIS_BASE_URL",
    auth=NoAuth(),
    tls="oeis",
    delegation=True,
)

_lmfdb_http = client_factory(
    url_env="THEOREMA_LMFDB_BASE_URL",
    auth=NoAuth(),
    tls="lmfdb",
    delegation=True,
)


def get_oeis_client() -> OeisApi:
    """Return the oeis client over the SDK-governed HTTP client."""
    return OeisApi(_oeis_http())


def get_lmfdb_client() -> LmfdbApi:
    """Return the lmfdb client over the SDK-governed HTTP client."""
    return LmfdbApi(_lmfdb_http())

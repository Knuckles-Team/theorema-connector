"""The Theorema API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _send(call: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return _result(response)


class OeisApi:
    """One method per Theorema Oeis API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def sequence_search(
        self, q: str | None = None, fmt: str | None = None
    ) -> dict[str, Any]:
        """GET /search: Search OEIS; pass fmt=json for machine-readable output."""
        return _send(
            self._http.get,
            "/search",
            params=_compact({"q": q, "fmt": fmt}),
        )


class LmfdbApi:
    """One method per Theorema Lmfdb API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def ec_curvedata(self) -> dict[str, Any]:
        """GET /api/ec_curvedata/: Elliptic curve data collection."""
        return _send(
            self._http.get,
            "/api/ec_curvedata/",
        )

    def ec_galrep(self) -> dict[str, Any]:
        """GET /api/ec_galrep/: Elliptic curve Galois representations."""
        return _send(
            self._http.get,
            "/api/ec_galrep/",
        )

    def ec_nfcurves(self) -> dict[str, Any]:
        """GET /api/ec_nfcurves/: Elliptic curves over number fields."""
        return _send(
            self._http.get,
            "/api/ec_nfcurves/",
        )

    def ec_mwbsd(self) -> dict[str, Any]:
        """GET /api/ec_mwbsd/: Elliptic curve Mordell-Weil and BSD invariants."""
        return _send(
            self._http.get,
            "/api/ec_mwbsd/",
        )

    def nf_fields(self) -> dict[str, Any]:
        """GET /api/nf_fields/: Number fields."""
        return _send(
            self._http.get,
            "/api/nf_fields/",
        )

    def lf_fields(self) -> dict[str, Any]:
        """GET /api/lf_fields/: L-function fields."""
        return _send(
            self._http.get,
            "/api/lf_fields/",
        )

    def maass_newforms(self) -> dict[str, Any]:
        """GET /api/maass_newforms/: Maass newforms."""
        return _send(
            self._http.get,
            "/api/maass_newforms/",
        )

    def char_dirichlet(self) -> dict[str, Any]:
        """GET /api/char_dirichlet/: Dirichlet characters."""
        return _send(
            self._http.get,
            "/api/char_dirichlet/",
        )

    def belyi_galmaps(self) -> dict[str, Any]:
        """GET /api/belyi_galmaps/: Belyi maps."""
        return _send(
            self._http.get,
            "/api/belyi_galmaps/",
        )

    def artin_reps(self) -> dict[str, Any]:
        """GET /api/artin_reps/: Artin representations."""
        return _send(
            self._http.get,
            "/api/artin_reps/",
        )

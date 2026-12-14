"""Tests of the Theorema client logic. SDK behavior is tested by the SDK plugin."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from theorema_connector.api_client import LmfdbApi, OeisApi
from theorema_connector.connector_contracts import CONTRACTS

BASE = "https://provider.invalid"


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


# (client class, method, HTTP verb, path as sent, arguments, query, body)
OPERATIONS = (
    (
        OeisApi,
        "sequence_search",
        "get",
        "/search",
        {"q": "x", "fmt": "x"},
        {"q": "x", "fmt": "x"},
        None,
    ),
    (LmfdbApi, "ec_curvedata", "get", "/api/ec_curvedata/", {}, {}, None),
    (LmfdbApi, "ec_galrep", "get", "/api/ec_galrep/", {}, {}, None),
    (LmfdbApi, "ec_nfcurves", "get", "/api/ec_nfcurves/", {}, {}, None),
    (LmfdbApi, "ec_mwbsd", "get", "/api/ec_mwbsd/", {}, {}, None),
    (LmfdbApi, "nf_fields", "get", "/api/nf_fields/", {}, {}, None),
    (LmfdbApi, "lf_fields", "get", "/api/lf_fields/", {}, {}, None),
    (LmfdbApi, "maass_newforms", "get", "/api/maass_newforms/", {}, {}, None),
    (LmfdbApi, "char_dirichlet", "get", "/api/char_dirichlet/", {}, {}, None),
    (LmfdbApi, "belyi_galmaps", "get", "/api/belyi_galmaps/", {}, {}, None),
    (LmfdbApi, "artin_reps", "get", "/api/artin_reps/", {}, {}, None),
)

# (status, refusal code) an error reply maps to
MAPPED = (
    (429, "RATE_LIMITED"),
    (401, "AUTH_FAILED"),
    (403, "AUTH_FAILED"),
    (404, "NOT_FOUND"),
    (400, "INVALID_ARGUMENT"),
    (422, "INVALID_ARGUMENT"),
)

# (failure, refusal code) a transport failure maps to
TRANSPORT = (
    (httpx.TimeoutException, "TIMEOUT"),
    (httpx.ConnectError, "UPSTREAM_UNAVAILABLE"),
)


# spec: CONN-THEOREMA-CONNECTOR-R001
@pytest.mark.spec("CONN-THEOREMA-CONNECTOR-R001")
@pytest.mark.parametrize("case", OPERATIONS)
def test_each_operation_calls_its_endpoint(case):
    client, name, verb, path, args, query, body = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    getattr(client(_client(handler)), name)(**args)
    (request,) = calls
    assert request.method == verb.upper()
    assert request.url.path == path
    assert dict(request.url.params) == query
    if body is None:
        assert request.content == b""
    else:
        assert json.loads(request.content) == body


# spec: CONN-THEOREMA-CONNECTOR-R002
@pytest.mark.spec("CONN-THEOREMA-CONNECTOR-R002")
@pytest.mark.parametrize("status,code", MAPPED)
def test_an_error_reply_refuses_with_its_typed_code(status, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        return httpx.Response(status, json={"error": "the provider refused the call"})

    client = OeisApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-THEOREMA-CONNECTOR-R002
@pytest.mark.spec("CONN-THEOREMA-CONNECTOR-R002")
@pytest.mark.parametrize("failure,code", TRANSPORT)
def test_a_transport_failure_refuses_with_its_typed_code(failure, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        raise failure("the provider never answered")

    client = OeisApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-THEOREMA-CONNECTOR-R002
@pytest.mark.spec("CONN-THEOREMA-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"

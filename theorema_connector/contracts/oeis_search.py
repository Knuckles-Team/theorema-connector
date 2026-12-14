"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

OEIS_SEARCH_CONTRACTS = (
    ToolUseContract(
        "oeis-search",
        (
            ToolStep(
                "oeis_sequence_search",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
OEIS_SEARCH_LINKS = (
    SurfaceLink(
        "oeis-search",
        tools=("oeis_sequence_search",),
        prompts=("theorema-operator", "theorema-steward"),
        skills=("theorema-operations",),
    ),
)

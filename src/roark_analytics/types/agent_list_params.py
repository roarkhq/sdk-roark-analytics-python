# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AgentListParams"]


class AgentListParams(TypedDict, total=False):
    after: str

    limit: int

    provider: Literal[
        "roark",
        "custom",
        "vapi",
        "retell",
        "elevenlabs",
        "livekit",
        "livekit-self-hosted",
        "bland",
        "kore",
        "google-ces",
        "pipecat-cloud",
        "pipecat-self-hosted",
    ]

    search_text: Annotated[str, PropertyInfo(alias="searchText")]

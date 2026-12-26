# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["AgentConversationCreateParams", "CreateAgentDeviceConversationInput", "CreateAgentWebConversationInput"]


class CreateAgentWebConversationInput(TypedDict, total=False):
    allowed_origins: Required[Annotated[SequenceNotStr[str], PropertyInfo(alias="allowedOrigins")]]
    """
    The origins your page may join from, exactly as the browser sends them: https
    only (http on localhost for development), no paths or wildcards.
    """

    channel: Required[Literal["web"]]
    """
    How it is reached. `web`: in a browser on one of `allowedOrigins`, joined with
    the web SDK.
    """

    modality: Required[Literal["voice", "chat", "call"]]
    """`voice` or `chat`. The agent must have that modality turned on."""

    client_token_ttl_seconds: Annotated[int, PropertyInfo(alias="clientTokenTtlSeconds")]
    """How long the browser has to join, in seconds. Default 120."""


class CreateAgentDeviceConversationInput(TypedDict, total=False):
    channel: Required[Literal["device"]]
    """
    How it is reached. `device`: from hardware or a program with no browser, such as
    a Raspberry Pi, joined with the device SDK. The client token is bound to no
    origin.
    """

    modality: Required[Literal["voice", "call"]]
    """`voice`. A device conversation is always a voice conversation."""

    client_token_ttl_seconds: Annotated[int, PropertyInfo(alias="clientTokenTtlSeconds")]
    """How long the device has to join, in seconds. Default 120."""

    timezone: str
    """
    The device's IANA timezone. The agent is told the current time there when the
    conversation starts, so it can answer what time it is. Without it or
    `utcOffsetMinutes`, the agent is told no time.
    """

    utc_offset_minutes: Annotated[int, PropertyInfo(alias="utcOffsetMinutes")]
    """
    The device's offset from UTC in minutes, from -840 to 840 (60 for UTC+01:00),
    for a device that cannot name its timezone. `timezone` is used when both are
    sent.
    """


AgentConversationCreateParams: TypeAlias = Union[CreateAgentWebConversationInput, CreateAgentDeviceConversationInput]

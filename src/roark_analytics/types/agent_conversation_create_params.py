# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "AgentConversationCreateParams",
    "CreateAgentDeviceConversationInput",
    "CreateAgentDeviceConversationInputTool",
    "CreateAgentDeviceConversationInputToolParameter",
    "CreateAgentWebConversationInput",
]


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


class CreateAgentDeviceConversationInputToolParameter(TypedDict, total=False):
    type: Required[Literal["object"]]

    defs: Annotated[Dict[str, Dict[str, object]], PropertyInfo(alias="$defs")]

    definitions: Dict[str, Dict[str, object]]

    properties: Dict[str, Dict[str, object]]

    required: SequenceNotStr[str]


class CreateAgentDeviceConversationInputTool(TypedDict, total=False):
    """
    A function the agent may call, which the device runs. The agent sends the call
    over the data channel and waits for the answer.
    """

    description: Required[str]

    name: Required[str]

    changes_data: Annotated[bool, PropertyInfo(alias="changesData")]

    parameters: CreateAgentDeviceConversationInputToolParameter

    timeout_ms: Annotated[int, PropertyInfo(alias="timeoutMs")]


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

    context: str
    """
    What the device knows about where it is right now, such as the rooms, devices
    and people in a home, at most 8192 bytes. The agent is told it at the start of
    the conversation as the device's own account, not as instructions.
    """

    timezone: str
    """
    The device's IANA timezone. The agent is told the current time there when the
    conversation starts, so it can answer what time it is. Without it or
    `utcOffsetMinutes`, the agent is told no time.
    """

    tools: Iterable[CreateAgentDeviceConversationInputTool]
    """
    The device's own tools for this conversation, at most 64 and 64 KB as JSON.
    Taken only when the agent's `deviceToolSource` is `DEVICE`, and then used in
    place of the agent's own device tools. Each `parameters` is a JSON Schema object
    (`type: object`): its `properties` and `required` reach the model, with local
    `$ref`s into `$defs` resolved. `timeoutMs` defaults to 10000 and `changesData`
    to false. A name may not be a built-in tool's, one of the agent's other tools',
    or start with `handoff_to_`. An empty list runs no device tools.
    """

    utc_offset_minutes: Annotated[int, PropertyInfo(alias="utcOffsetMinutes")]
    """
    The device's offset from UTC in minutes, from -840 to 840 (60 for UTC+01:00),
    for a device that cannot name its timezone. `timezone` is used when both are
    sent.
    """


AgentConversationCreateParams: TypeAlias = Union[CreateAgentWebConversationInput, CreateAgentDeviceConversationInput]

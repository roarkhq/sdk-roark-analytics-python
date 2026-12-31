# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["AgentDeviceToolListUpdateParams", "Tool", "ToolParameter"]


class ToolParameter(TypedDict, total=False):
    type: Required[Literal["object"]]

    defs: Annotated[Dict[str, Dict[str, object]], PropertyInfo(alias="$defs")]

    definitions: Dict[str, Dict[str, object]]

    properties: Dict[str, Dict[str, object]]

    required: SequenceNotStr[str]


class Tool(TypedDict, total=False):
    """
    A tool the device brings, as the device sends it when a call starts.
    `parameters` is a JSON Schema object (`type: object`). `timeoutMs` defaults to
    10000 and `changesData` to false.
    """

    changes_data: Required[Annotated[bool, PropertyInfo(alias="changesData")]]

    description: Required[str]

    name: Required[str]

    timeout_ms: Required[Annotated[int, PropertyInfo(alias="timeoutMs")]]

    parameters: ToolParameter


class AgentDeviceToolListUpdateParams(TypedDict, total=False):
    tools: Required[Iterable[Tool]]
    """
    The tools the device brings, at most 64, and 64 KB as JSON. A name may not be a
    built-in tool's, be used twice, or start with `handoff_to_`.
    """

    name: Optional[str]
    """A name for the device, shown where a test used it."""

    place: Optional[str]
    """
    What a device would tell the agent about where it is, such as the rooms and what
    is in them, at most 8192 bytes.
    """

    timezone: Optional[str]
    """
    The IANA timezone of the place. The agent is told the current time there when a
    test starts.
    """

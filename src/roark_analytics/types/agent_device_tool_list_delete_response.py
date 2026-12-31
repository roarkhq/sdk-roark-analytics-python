# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AgentDeviceToolListDeleteResponse", "Data", "DataTool", "DataToolParameter"]


class DataToolParameter(BaseModel):
    type: Literal["object"]

    defs: Optional[Dict[str, Dict[str, object]]] = FieldInfo(alias="$defs", default=None)

    definitions: Optional[Dict[str, Dict[str, object]]] = None

    properties: Optional[Dict[str, Dict[str, object]]] = None

    required: Optional[List[str]] = None


class DataTool(BaseModel):
    """
    A tool the device brings, as the device sends it when a call starts.
    `parameters` is a JSON Schema object (`type: object`). `timeoutMs` defaults to
    10000 and `changesData` to false.
    """

    changes_data: bool = FieldInfo(alias="changesData")

    description: str

    name: str

    timeout_ms: int = FieldInfo(alias="timeoutMs")

    parameters: Optional[DataToolParameter] = None


class Data(BaseModel):
    agent_id: str = FieldInfo(alias="agentId")

    name: Optional[str]
    """Null when not set."""

    place: Optional[str]
    """What a device would tell the agent about where it is. Null when not set."""

    timezone: Optional[str]
    """Null when not set."""

    tools: List[DataTool]

    updated_at: str = FieldInfo(alias="updatedAt")
    """When it was last changed (ISO 8601)."""


class AgentDeviceToolListDeleteResponse(BaseModel):
    data: Data

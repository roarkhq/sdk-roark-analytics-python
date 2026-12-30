# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AgentEndpointListResponse", "Data", "Pagination"]


class Data(BaseModel):
    """Detailed agent endpoint response"""

    id: str
    """Agent endpoint ID"""

    agent_id: str = FieldInfo(alias="agentId")
    """Agent ID this endpoint belongs to"""

    created_at: str = FieldInfo(alias="createdAt")
    """Creation timestamp"""

    direction: Literal["INCOMING", "OUTGOING", "INCOMING_AND_OUTGOING"]
    """Agent endpoint direction (INCOMING, OUTGOING, INCOMING_AND_OUTGOING)"""

    environment: str
    """Agent endpoint environment"""

    outbound_dial_http_request_definition_id: Optional[str] = FieldInfo(alias="outboundDialHttpRequestDefinitionId")
    """ID of the linked HTTP request definition for outbound dialing"""

    outbound_dial_type: Literal["NONE", "HTTP_REQUEST"] = FieldInfo(alias="outboundDialType")
    """Outbound dial type (NONE or HTTP_REQUEST)"""

    type: Literal[
        "PHONE",
        "WEBSOCKET",
        "LIVEKIT",
        "SMALL_WEBRTC",
        "ELEVENLABS_WS",
        "KORE",
        "GOOGLE_CES",
        "DAILY",
        "ROARK_WEBRTC",
        "ROARK_DEVICE",
    ]
    """Agent endpoint type (PHONE, WEBSOCKET, LIVEKIT, SMALL_WEBRTC, or ELEVENLABS_WS)"""

    updated_at: str = FieldInfo(alias="updatedAt")
    """Last update timestamp"""

    value: Optional[str]
    """
    Agent endpoint value (phone number, URL, etc.). Null for an outbound phone
    endpoint with no fixed calling number.
    """


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class AgentEndpointListResponse(BaseModel):
    data: List[Data]

    pagination: Pagination

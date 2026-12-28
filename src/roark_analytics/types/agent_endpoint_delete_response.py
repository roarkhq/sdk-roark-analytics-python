# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AgentEndpointDeleteResponse", "Data"]


class Data(BaseModel):
    """The deleted agent endpoint"""

    id: str
    """Unique identifier of the deleted agent endpoint"""

    deleted: Literal[True]
    """Always true when the agent endpoint was deleted"""


class AgentEndpointDeleteResponse(BaseModel):
    data: Data
    """The deleted agent endpoint"""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AgentDeleteResponse", "Data"]


class Data(BaseModel):
    id: str
    """Unique identifier of the deleted agent"""

    deleted: Literal[True]
    """Always true when the agent was successfully deleted"""


class AgentDeleteResponse(BaseModel):
    data: Data

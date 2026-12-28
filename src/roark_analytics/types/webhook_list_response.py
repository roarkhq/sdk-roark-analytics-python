# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["WebhookListResponse", "Data", "Pagination"]


class Data(BaseModel):
    """Webhook with its subscribed event types"""

    id: str
    """Webhook ID"""

    created_at: str = FieldInfo(alias="createdAt")
    """Creation timestamp"""

    description: Optional[str]
    """Webhook description"""

    events: List[
        Literal[
            "CALL_ANALYSIS_COMPLETED",
            "CALL_ANALYSIS_FAILED",
            "CALL_ANALYSIS_CANCELLED",
            "CALL_EVALUATION_COMPLETED",
            "CALL_EVALUATION_FAILED",
            "SIMULATION_RUN_PLAN_JOB_STARTED",
            "SIMULATION_RUN_PLAN_JOB_COMPLETED",
            "SIMULATION_RUN_PLAN_JOB_FAILED",
            "SIMULATION_RUN_PLAN_JOB_CANCELLED",
            "SIMULATION_JOB_STARTED",
            "SIMULATION_JOB_COMPLETED",
            "SIMULATION_JOB_FAILED",
            "SIMULATION_JOB_CANCELLED",
            "METRIC_COLLECTION_JOB_COMPLETED",
            "METRIC_COLLECTION_JOB_FAILED",
            "CHAT_ANALYSIS_COMPLETED",
            "CHAT_ANALYSIS_FAILED",
            "ISSUE_OPENED",
            "ISSUE_RESOLVED",
            "SIMULATION_RESOURCE_GENERATION_COMPLETED",
            "SIMULATION_RESOURCE_GENERATION_FAILED",
            "CALL_TRANSFER_STARTED",
            "CALL_TRANSFER_CONNECTED",
            "CALL_TRANSFER_FAILED",
        ]
    ]
    """Event types this webhook is subscribed to"""

    headers: Dict[str, str]
    """Request headers"""

    updated_at: str = FieldInfo(alias="updatedAt")
    """Last update timestamp"""

    url: str
    """Webhook URL"""


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class WebhookListResponse(BaseModel):
    data: List[Data]

    pagination: Pagination

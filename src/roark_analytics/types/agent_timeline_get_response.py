# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AgentTimelineGetResponse", "Data", "DataNowAndNext", "DataNowAndNextStartedBy", "DataRecent"]


class DataNowAndNextStartedBy(BaseModel):
    """Null when nothing on record says."""

    name: Optional[str]
    """The person's name. Null for ROARKY and API."""

    type: Literal["ROARKY", "PERSON", "API"]
    """ROARKY: Roark started it by itself, on a schedule included."""


class DataNowAndNext(BaseModel):
    id: str
    """Stays the same as the item moves from running to finished."""

    at: str
    """When it happened or last changed."""

    detail: Optional[str]
    """How far along it is, or why it ended as it did."""

    kind: Literal[
        "TEST_SETUP",
        "FIX",
        "AUTO_OPTIMIZATION",
        "REPORT",
        "SIMULATION_RUN",
        "ISSUE",
        "FIX_SKIPPED",
        "VERSION",
        "METRICS",
        "AUTOIMPROVE_SUITE",
    ]
    """What the item is about."""

    planned_for: Optional[str] = FieldInfo(alias="plannedFor")
    """When a planned item is due. Null when it waits on something other than a time."""

    scope: Literal["AGENT", "PROJECT"]
    """PROJECT: the item covers every agent in the project, this one included."""

    started_by: Optional[DataNowAndNextStartedBy] = FieldInfo(alias="startedBy")
    """Null when nothing on record says."""

    state: Literal["PLANNED", "RUNNING", "NEEDS_YOU", "SUCCEEDED", "FAILED", "SKIPPED"]
    """
    PLANNED, RUNNING and NEEDS_YOU (it waits on a person) are open. SUCCEEDED,
    FAILED and SKIPPED (it ended without doing what it set out to) are finished.
    """

    title: str


class DataRecent(BaseModel):
    items: List[DataNowAndNext]
    """What has finished, newest first."""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Pass as `after` for the next page. Null on the last one."""


class Data(BaseModel):
    now_and_next: List[DataNowAndNext] = FieldInfo(alias="nowAndNext")
    """
    Everything open: what waits on a person, then what is running, then what is
    planned.
    """

    recent: DataRecent


class AgentTimelineGetResponse(BaseModel):
    data: Data

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["SimulationRunPlanJobListResponse", "Data", "DataAgentVersion", "Pagination"]


class DataAgentVersion(BaseModel):
    """The version of a Roark-hosted agent a run tested"""

    agent_id: str = FieldInfo(alias="agentId")
    """ID of the agent the run tested"""

    source: Literal["RECORDED", "LIVE_AT_START", "DRAFT"]
    """
    Where the version comes from. `RECORDED`: the version most of the run's
    conversations ran on. `LIVE_AT_START`: the version that was live when the run
    started, used when the conversations recorded none. `DRAFT`: the run tested
    draft settings, not a published version.
    """

    agent_version_id: Optional[str] = FieldInfo(alias="agentVersionId", default=None)
    """ID of the agent version. Null when the run tested draft settings."""

    version_number: Optional[int] = FieldInfo(alias="versionNumber", default=None)
    """
    Version number, as shown in the app ("v6"). Null when the run tested draft
    settings.
    """


class Data(BaseModel):
    agent_versions: List[DataAgentVersion] = FieldInfo(alias="agentVersions")
    """
    The version of each Roark-hosted agent the run tested, one entry per agent.
    Empty for agents hosted elsewhere, which Roark does not version.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """When the job was created"""

    simulation_run_plan_id: str = FieldInfo(alias="simulationRunPlanId")
    """ID of the simulation run plan"""

    simulation_run_plan_job_id: str = FieldInfo(alias="simulationRunPlanJobId")
    """ID of the simulation run plan job"""

    status: Literal[
        "PENDING",
        "QUEUED",
        "CREATING_SNAPSHOTS",
        "CREATING_SIMULATIONS",
        "PREPARING_CAPACITY",
        "RUNNING_SIMULATIONS",
        "COMPLETED",
        "FAILED",
        "TIMED_OUT",
        "CANCELLED",
        "CANCELLING",
        "ENDING_SIMULATIONS",
    ]
    """Job status"""

    triggered_by: Literal["SCHEDULED", "USER_TRIGGERED_FROM_UI", "RE_RUN", "TRIGGERED_FROM_API", "SYSTEM"] = FieldInfo(
        alias="triggeredBy"
    )
    """
    How the job was triggered (SCHEDULED, USER_TRIGGERED_FROM_UI,
    TRIGGERED_FROM_API, RE_RUN, or SYSTEM). SYSTEM is used when the job was started
    by an internal admin acting on behalf of the project (the original user identity
    is not exposed).
    """

    ended_at: Optional[str] = FieldInfo(alias="endedAt", default=None)
    """When the job ended"""

    started_at: Optional[str] = FieldInfo(alias="startedAt", default=None)
    """When the job started"""


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more results available"""

    total: float
    """Total number of matching plan jobs"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor", default=None)
    """Cursor to use for fetching the next page"""


class SimulationRunPlanJobListResponse(BaseModel):
    """Paginated list of simulation run plan jobs"""

    data: List[Data]

    pagination: Pagination

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["SimulationAutoOptimizationListResponse", "Data", "DataQuestion", "DataRound", "Pagination"]


class DataQuestion(BaseModel):
    """A question the auto-optimization asked."""

    id: str

    answer: Optional[str]

    answered_at: Optional[str] = FieldInfo(alias="answeredAt")
    """ISO 8601."""

    default_option: str = FieldInfo(alias="defaultOption")
    """The answer it takes when nobody answers."""

    options: List[str]
    """The answers it offers."""

    paused_until: Optional[str] = FieldInfo(alias="pausedUntil")
    """
    When it stops waiting and takes the default, ISO 8601. Null for a question it
    did not pause for.
    """

    text: str

    was_default: Optional[bool] = FieldInfo(alias="wasDefault")
    """Whether the answer is the default it took."""


class DataRound(BaseModel):
    """One round of an auto-optimization."""

    id: str

    aim: str
    """What the round is for, in a few words."""

    conversation_count: Optional[int] = FieldInfo(alias="conversationCount")
    """How many conversations it placed."""

    estimated_cost_usd_micros: Optional[int] = FieldInfo(alias="estimatedCostUsdMicros")
    """
    What its conversations were priced at when it started, raised to what they were
    charged once that is more, in millionths of a dollar. Null when the key does not
    have the `billing:read` permission.
    """

    kind: Literal["OPENING", "FOLLOW_UP", "FINAL"]
    """
    OPENING: the simulation as started. FOLLOW_UP: tests chosen from what the rounds
    before it found. FINAL: the whole simulation again, to confirm.
    """

    number: int
    """Its place in the auto-optimization, from 1."""

    passed_conversation_count: Optional[int] = FieldInfo(alias="passedConversationCount")
    """How many of them passed every check. Null until the round has been graded."""

    simulation_run_plan_job_ids: List[str] = FieldInfo(alias="simulationRunPlanJobIds")
    """
    Its runs, oldest first. Read each with GET /v1/simulation/plan/job/{jobId} and
    its results with GET /v1/simulation/plan/job/{jobId}/results.
    """

    spent_usd_micros: Optional[int] = FieldInfo(alias="spentUsdMicros")
    """
    What it has been charged so far, in millionths of a dollar, with the build rate
    of calls an agent built on Roark answered. Null when it cannot be read, or when
    the key does not have the `billing:read` permission.
    """

    status: Literal["PLANNED", "RUNNING", "COMPLETED", "FAILED", "STOPPED"]
    """STOPPED: the auto-optimization was cancelled while this round ran."""

    summary: Optional[str]
    """What the round showed. Null until it has ended."""


class Data(BaseModel):
    """
    A simulation run in rounds: after each round it confirms what the agent got
    wrong, sharpens the tests within what it may change, and runs again, until a
    round finds nothing new or a limit is reached.
    """

    id: str

    capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]]
    """What it may change between rounds."""

    concluded_at: Optional[str] = FieldInfo(alias="concludedAt")
    """When it ended, ISO 8601."""

    counted_toward_cap_usd_micros: Optional[int] = FieldInfo(alias="countedTowardCapUsdMicros")
    """
    What is held against the cap so far, in millionths of a dollar: each round is
    counted at its price when it starts, and at what it was charged once that is
    more, so this usually runs ahead of `spentUsdMicros`. Null when the key does not
    have the `billing:read` permission.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """ISO 8601."""

    end_reason: Optional[Literal["RESULTS_HELD", "ROUND_LIMIT", "SPEND_LIMIT", "BLOCKED"]] = FieldInfo(
        alias="endReason"
    )
    """
    Why it completed: RESULTS_HELD (a round found nothing new), ROUND_LIMIT,
    SPEND_LIMIT, or BLOCKED (it could not go on without a change only you can make).
    Null until it completes.
    """

    error_message: Optional[str] = FieldInfo(alias="errorMessage")
    """Why it failed. Set when FAILED."""

    max_rounds: int = FieldInfo(alias="maxRounds")

    questions: List[DataQuestion]
    """The questions it asked, in order."""

    rounds: List[DataRound]
    """Its rounds, in order."""

    simulation_run_group_id: Optional[str] = FieldInfo(alias="simulationRunGroupId")
    """
    Its final report, read with GET /v1/simulation/run-group/{groupId}. Written once
    it has ended with two or more rounds reported.
    """

    simulation_run_plan_id: Optional[str] = FieldInfo(alias="simulationRunPlanId")
    """
    The plan it was started on. Its rounds run on a copy, so this plan is left as it
    is.
    """

    spend_cap_usd_micros: int = FieldInfo(alias="spendCapUsdMicros")
    """
    The limit on what it spends, in millionths of a dollar. It starts no round
    expected to pass it, but a round of calls longer than expected can end past it.
    """

    spent_usd_micros: Optional[int] = FieldInfo(alias="spentUsdMicros")
    """
    What it has been charged so far, in millionths of a dollar, with the build rate
    of calls an agent built on Roark answered. Null when it cannot be read, or when
    the key does not have the `billing:read` permission.
    """

    status: Literal["RUNNING", "NEEDS_INPUT", "COMPLETED", "CANCELLED", "FAILED"]
    """
    RUNNING, or NEEDS_INPUT while it waits on a question (it takes the default after
    5 minutes). It ends COMPLETED, CANCELLED or FAILED.
    """

    status_line: Optional[str] = FieldInfo(alias="statusLine")
    """What it is doing now, in a few words."""


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class SimulationAutoOptimizationListResponse(BaseModel):
    """A page of auto-optimizations, newest first"""

    data: List[Data]

    pagination: Pagination

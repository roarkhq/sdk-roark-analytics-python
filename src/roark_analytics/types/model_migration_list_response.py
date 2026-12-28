# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["ModelMigrationListResponse", "Data", "DataComparedSetting", "DataNamedModel", "Pagination"]


class DataComparedSetting(BaseModel):
    helper_reasoning_effort: Optional[str] = FieldInfo(alias="helperReasoningEffort")
    """
    The effort for router, guard, signal and filler prompts. Null: the same as
    `reasoningEffort`.
    """

    model: str

    reasoning_effort: Optional[str] = FieldInfo(alias="reasoningEffort")


class DataNamedModel(BaseModel):
    model: str

    recorded_name: str = FieldInfo(alias="recordedName")


class Data(BaseModel):
    """A check of whether an agent can move to other models"""

    id: str

    compared_settings: List[DataComparedSetting] = FieldInfo(alias="comparedSettings")
    """The settings compared with the model in use."""

    conversation_count: int = FieldInfo(alias="conversationCount")

    created_at: str = FieldInfo(alias="createdAt")
    """When it was started or imported (ISO 8601)."""

    current_model: str = FieldInfo(alias="currentModel")
    """The provider's name for the model in use."""

    current_model_label: str = FieldInfo(alias="currentModelLabel")

    evidence: Optional[Literal["RECORDED_REQUESTS_ONLY", "RECORDED_REQUESTS_AND_SIMULATION"]]
    """
    What the verdict rests on, which is not always all that ran.
    RECORDED_REQUESTS_ONLY: replayed recorded requests, and no model is recommended;
    simulated conversations may still have been played and graded, and when they
    were, the verdict summary says why none could be counted.
    RECORDED_REQUESTS_AND_SIMULATION: simulated conversations count too. Null while
    there is no result, and for an imported one.
    """

    finished_at: Optional[str] = FieldInfo(alias="finishedAt")
    """When it ended. Null while it has not (ISO 8601)."""

    headline: Optional[str]
    """
    The verdict in one sentence. While a re-run you started plays the answer the
    verdict waits on, it reads "Re-running with your answer." Null while there is no
    result.
    """

    held_back_on_safety: bool = FieldInfo(alias="heldBackOnSafety")
    """
    Whether simulation held a setting back for breaking a safety expectation. False
    while there is no result, and for a result stored before this was kept.
    """

    name: str

    named_models: List[DataNamedModel] = FieldInfo(alias="namedModels")
    """
    The model each recorded name Roark does not know was run as, where one was named
    at the start.
    """

    recommended_model_label: Optional[str] = FieldInfo(alias="recommendedModelLabel")
    """
    The model the result points to. Null when it names none, and while there is no
    result.
    """

    request_count: int = FieldInfo(alias="requestCount")

    source: Literal["IMPORTED", "ROARK"]
    """
    ROARK: a run Roark made. IMPORTED: a result Roark brought in from a run made
    elsewhere.
    """

    status: Literal[
        "PENDING", "RUNNING", "COMPLETED", "STOPPED_AT_SPEND_CAP", "STOPPED_AT_TIME_LIMIT", "CANCELLED", "FAILED"
    ]
    """
    PENDING and RUNNING: under way, ask again. A run goes on by itself after each
    9-hour stretch, with the same cap. STOPPED_AT_SPEND_CAP and
    STOPPED_AT_TIME_LIMIT: stopped with what it has; continue or finish it. For
    STOPPED_AT_TIME_LIMIT, `run.timeLimitStop` says why, what is done and what
    continuing costs at most. CANCELLED: stopped by a person. COMPLETED: it has a
    result. FAILED: see `run.failure`.
    """

    updated_at: str = FieldInfo(alias="updatedAt")
    """When it last changed (ISO 8601)."""

    verdict: Optional[Literal["SAFE", "SAFE_WITH_CHANGES", "NEEDS_CHANGES", "NEEDS_DECISION", "NOT_SAFE"]]
    """Null while there is no result."""

    verdict_basis: Literal["RESULT", "ANSWERS", "WAITING_ON_RERUN"] = FieldInfo(alias="verdictBasis")
    """
    RESULT: the verdict is the result's own. ANSWERS: it follows the answers given
    to the result's questions. WAITING_ON_RERUN: an answer needs a new run, so it is
    not known yet.
    """


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class ModelMigrationListResponse(BaseModel):
    """A page of model migrations, newest first"""

    data: List[Data]

    pagination: Pagination

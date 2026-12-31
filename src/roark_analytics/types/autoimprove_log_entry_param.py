# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["AutoimproveLogEntryParam", "Fact", "FactSource"]


class FactSource(TypedDict, total=False):
    answer_log_entry_id: Required[Annotated[Optional[str], PropertyInfo(alias="answerLogEntryId")]]
    """
    The worklog entry holding the customer's answer, for a fact they gave. Null
    otherwise.
    """

    answered_at: Required[Annotated[Optional[str], PropertyInfo(alias="answeredAt")]]
    """
    When the customer gave the answer (ISO 8601), for a fact they gave. Null
    otherwise.
    """

    kind: Required[Literal["AGENT_PROMPT", "KNOWLEDGE_BASE", "WEBSITE", "CUSTOMER_ANSWER"]]
    """
    Where the fact came from: the agent's own prompt, a knowledge base document, a
    page of the business website, or the customer's answer to the job's question.
    """

    knowledge_base_document_id: Required[Annotated[Optional[str], PropertyInfo(alias="knowledgeBaseDocumentId")]]
    """The knowledge base document, for a fact read from one. Null otherwise."""

    label: Required[str]
    """
    The page title, the knowledge base document name, or the question the customer
    answered.
    """

    url: Required[Optional[str]]
    """The website page, for a fact read from the website. Null otherwise."""


class Fact(TypedDict, total=False):
    """A business fact a change wrote into the agent, with the source it rests on."""

    quote: Required[str]
    """The words of the source that state it."""

    source: Required[FactSource]

    statement: Required[str]
    """The fact as the change wrote it."""


class AutoimproveLogEntryParam(TypedDict, total=False):
    id: Required[str]

    config_push_id: Required[Annotated[Optional[str], PropertyInfo(alias="configPushId")]]

    created_at: Required[Annotated[str, PropertyInfo(alias="createdAt")]]
    """When the entry was written (ISO 8601)."""

    facts: Required[Iterable[Fact]]
    """
    CHANGE entries: every business fact the change wrote, each with where it came
    from. Empty for a change that only tells the agent how to act, for other kinds,
    and for changes made before facts were recorded.
    """

    kind: Required[
        Literal[
            "STARTED",
            "REASONING",
            "CHANGE",
            "VALIDATION",
            "VERDICT",
            "SLEEP",
            "QUESTION",
            "GUIDANCE",
            "STATUS",
            "SETUP",
            "SUITE",
        ]
    ]

    order_index: Required[Annotated[int, PropertyInfo(alias="orderIndex")]]

    pass_rate_after: Required[Annotated[Optional[float], PropertyInfo(alias="passRateAfter")]]

    pass_rate_before: Required[Annotated[Optional[float], PropertyInfo(alias="passRateBefore")]]

    question_answer_by: Required[Annotated[Optional[str], PropertyInfo(alias="questionAnswerBy")]]
    """
    QUESTION entries: when the job goes ahead with its default if nobody has
    answered (ISO 8601).
    """

    question_default: Required[Annotated[Optional[str], PropertyInfo(alias="questionDefault")]]
    """QUESTION entries: the option the job goes ahead with if nobody answers."""

    question_kind: Required[Annotated[Optional[Literal["FACT", "TOOL_TEST_MODE"]], PropertyInfo(alias="questionKind")]]

    question_options: Required[Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="questionOptions")]]

    sent_by_id: Required[Annotated[Optional[str], PropertyInfo(alias="sentById")]]

    sent_via: Required[Annotated[Optional[Literal["PLATFORM", "ROARKY", "API"]], PropertyInfo(alias="sentVia")]]

    simulation_run_plan_job_id: Required[Annotated[Optional[str], PropertyInfo(alias="simulationRunPlanJobId")]]

    text: Required[str]

    trial_count: Required[Annotated[Optional[int], PropertyInfo(alias="trialCount")]]

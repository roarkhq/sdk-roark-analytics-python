# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AutoimproveLogEntry", "Fact", "FactSource"]


class FactSource(BaseModel):
    answer_log_entry_id: Optional[str] = FieldInfo(alias="answerLogEntryId")
    """
    The worklog entry holding the customer's answer, for a fact they gave. Null
    otherwise.
    """

    answered_at: Optional[str] = FieldInfo(alias="answeredAt")
    """
    When the customer gave the answer (ISO 8601), for a fact they gave. Null
    otherwise.
    """

    kind: Literal["AGENT_PROMPT", "KNOWLEDGE_BASE", "WEBSITE", "CUSTOMER_ANSWER"]
    """
    Where the fact came from: the agent's own prompt, a knowledge base document, a
    page of the business website, or the customer's answer to the job's question.
    """

    knowledge_base_document_id: Optional[str] = FieldInfo(alias="knowledgeBaseDocumentId")
    """The knowledge base document, for a fact read from one. Null otherwise."""

    label: str
    """
    The page title, the knowledge base document name, or the question the customer
    answered.
    """

    url: Optional[str]
    """The website page, for a fact read from the website. Null otherwise."""


class Fact(BaseModel):
    """A business fact a change wrote into the agent, with the source it rests on."""

    quote: str
    """The words of the source that state it."""

    source: FactSource

    statement: str
    """The fact as the change wrote it."""


class AutoimproveLogEntry(BaseModel):
    """
    One entry in the job's worklog: what Roark did or observed at that step.
    VALIDATION entries carry the batch's trial count and pass-rate movement;
    QUESTION entries carry the quick-reply options Roark is waiting on, and
    questionKind FACT when Roark asks for a fact about the business that no source
    states (answer it in your own words: the answer goes into the agent's prompt
    through the job's next change) or TOOL_TEST_MODE when it asks whether tests mock
    tools that change data or really call them (the answer is saved as the `inTests`
    of those tools); CHANGE entries carry the facts they wrote.
    """

    id: str

    config_push_id: Optional[str] = FieldInfo(alias="configPushId")

    created_at: str = FieldInfo(alias="createdAt")
    """When the entry was written (ISO 8601)."""

    facts: List[Fact]
    """
    CHANGE entries: every business fact the change wrote, each with where it came
    from. Empty for a change that only tells the agent how to act, for other kinds,
    and for changes made before facts were recorded.
    """

    kind: Literal[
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

    order_index: int = FieldInfo(alias="orderIndex")

    pass_rate_after: Optional[float] = FieldInfo(alias="passRateAfter")

    pass_rate_before: Optional[float] = FieldInfo(alias="passRateBefore")

    question_answer_by: Optional[str] = FieldInfo(alias="questionAnswerBy")
    """
    QUESTION entries: when the job goes ahead with its default if nobody has
    answered (ISO 8601).
    """

    question_default: Optional[str] = FieldInfo(alias="questionDefault")
    """QUESTION entries: the option the job goes ahead with if nobody answers."""

    question_kind: Optional[Literal["FACT", "TOOL_TEST_MODE"]] = FieldInfo(alias="questionKind")

    question_options: Optional[List[str]] = FieldInfo(alias="questionOptions")

    sent_by_id: Optional[str] = FieldInfo(alias="sentById")

    sent_via: Optional[Literal["PLATFORM", "ROARKY", "API"]] = FieldInfo(alias="sentVia")

    simulation_run_plan_job_id: Optional[str] = FieldInfo(alias="simulationRunPlanJobId")

    text: str

    trial_count: Optional[int] = FieldInfo(alias="trialCount")

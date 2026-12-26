# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AgentAutoimproveSuiteGetResponse", "Data", "DataCase", "DataCaseCheck", "DataCaseLastResult", "DataChange"]


class DataCaseCheck(BaseModel):
    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    name: str


class DataCaseLastResult(BaseModel):
    """How the case did the last time it ran. Null when it has not run yet."""

    at: str

    on_changes: bool = FieldInfo(alias="onChanges")
    """Whether it ran on an Autoimprove job's changes, not the live agent."""

    outcome: Literal["PASSED", "FAILED", "FLAKY", "UNGRADED"]
    """
    PASSED, FAILED, FLAKY (failed its first call on an Autoimprove job and passed
    the second try) or UNGRADED (no check applied to the call).
    """


class DataCase(BaseModel):
    id: str

    added_at: str = FieldInfo(alias="addedAt")

    checks: List[DataCaseCheck]
    """The checks graded on the case, its own first. At most three, after merges."""

    customer_flow_ids: List[str] = FieldInfo(alias="customerFlowIds")
    """The customer flows the case runs."""

    fix_id: Optional[str] = FieldInfo(alias="fixId")
    """
    The Autoimprove job whose test this case is. Null for a case the suite held
    before cases were recorded.
    """

    flaky: bool
    """Flaky in at least 3 of its last 10 runs, so worth a look."""

    issue_id: Optional[str] = FieldInfo(alias="issueId")
    """The issue the case tests. Null when none."""

    kind: Literal["FLOW", "SEQUENCE"]
    """FLOW: one customer flow. SEQUENCE: several flows run as one conversation."""

    last_result: Optional[DataCaseLastResult] = FieldInfo(alias="lastResult")
    """How the case did the last time it ran. Null when it has not run yet."""

    merge_pending: bool = FieldInfo(alias="mergePending")
    """
    A case was merged into this one and the merge is not proven yet: the suite's
    next run must grade every check on it, or the merged case comes back.
    """

    severity: Optional[Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"]]
    """
    The issue's severity, which ranks the case: the lowest gives way first when the
    suite is full, and Critical runs first when the month's test calls cannot pay
    for every case. Null when the case has no issue; it ranks as MEDIUM.
    """

    title: str


class DataChange(BaseModel):
    id: str

    at: str

    case_id: str = FieldInfo(alias="caseId")

    case_title: str = FieldInfo(alias="caseTitle")

    decided_by: Literal["RULE", "MODEL"] = FieldInfo(alias="decidedBy")
    """
    RULE: a fixed rule of the suite. MODEL: Roark's curation step, inside those
    rules.
    """

    fix_id: Optional[str] = FieldInfo(alias="fixId")
    """The Autoimprove job that made the change. Null when none did."""

    kind: Literal["ADDED", "REPLACED", "RETIRED", "TRIMMED", "DROPPED", "MERGED", "RESTORED"]
    """
    ADDED, REPLACED (a newer case tests the same issue), RETIRED (its issue stayed
    closed and it passed for 30 days), TRIMMED (the suite was full and it ranked
    lowest), DROPPED (its flow or check is gone, or another case covers it), MERGED
    (one call now tests it with another case) or RESTORED (a merge was not proven,
    so it runs on its own again).
    """

    reason: str

    related_case_id: Optional[str] = FieldInfo(alias="relatedCaseId")
    """
    The other case of a merge or replacement: the one this case went into or was
    replaced by.
    """


class Data(BaseModel):
    cases: List[DataCase]
    """At most 10, the highest severity first."""

    changes: List[DataChange]
    """The latest 50 changes, the newest first."""

    run_plan_id: Optional[str] = FieldInfo(alias="runPlanId")
    """
    The suite's run plan. You can run and copy it; only Roark changes it. Null until
    a fix on the agent is approved.
    """


class AgentAutoimproveSuiteGetResponse(BaseModel):
    data: Data

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .autoimprove_log_entry import AutoimproveLogEntry
from .autoimprove_job_effect import AutoimproveJobEffect
from .autoimprove_job_pull_request import AutoimproveJobPullRequest

__all__ = [
    "AutoimproveJobGetByIDResponse",
    "Data",
    "DataConfigChange",
    "DataConfigChangeFile",
    "DataConfigChangeLeftOut",
]


class DataConfigChangeFile(BaseModel):
    action: Literal["SET", "INSERT", "REMOVE", "REPLACE"]

    after_line: Optional[str] = FieldInfo(alias="afterLine")

    file: Optional[str]

    hint: Optional[str]

    instruction: str

    lines: str

    prompt_text: Optional[str] = FieldInfo(alias="promptText")

    settings: List[str]

    take_out: List[str] = FieldInfo(alias="takeOut")


class DataConfigChangeLeftOut(BaseModel):
    reason: str

    settings: List[str]


class DataConfigChange(BaseModel):
    """
    For an agent managed by config as code: what to change in its config. While the
    job is in AWAITING_PROMOTE, the change that makes it live; once it is live
    through the config, the change that undoes it. Worked out from the agent's live
    settings on each read. Null for any other job, and when it cannot be worked out.
    """

    commit_sha: Optional[str] = FieldInfo(alias="commitSha")

    files: List[DataConfigChangeFile]

    left_out: List[DataConfigChangeLeftOut] = FieldInfo(alias="leftOut")

    note: Optional[str]

    purpose: Literal["APPLY", "UNDO"]

    text: str

    title: str


class Data(BaseModel):
    """
    One Autoimprove job: Roark autonomously improving one agent toward one objective
    metric. Roark only ever changes a staging copy: a shadow clone by default, or a
    copy of the agent's own settings for an agent hosted on Roark. Production
    changes only when verified changes are promoted, or when you roll that promotion
    back.
    """

    id: str

    agent_id: str = FieldInfo(alias="agentId")

    baseline_value: Optional[float] = FieldInfo(alias="baselineValue")

    concluded_at: Optional[str] = FieldInfo(alias="concludedAt")
    """When the job reached a terminal status (ISO 8601)."""

    config_change: Optional[DataConfigChange] = FieldInfo(alias="configChange")
    """
    For an agent managed by config as code: what to change in its config. While the
    job is in AWAITING_PROMOTE, the change that makes it live; once it is live
    through the config, the change that undoes it. Worked out from the agent's live
    settings on each read. Null for any other job, and when it cannot be worked out.
    """

    config_outcome: Optional[Literal["LIVE_AS_TESTED", "LIVE_WITH_CHANGES", "UNDONE", "OUT_OF_DATE"]] = FieldInfo(
        alias="configOutcome"
    )
    """
    For an agent managed by config as code: what an apply of the config did with the
    job. LIVE_AS_TESTED: the config has the job's changes as they were tested.
    LIVE_WITH_CHANGES: it has all of them, with other edits in the same settings.
    UNDONE: the changes were live and a later apply took them out. OUT_OF_DATE: the
    job waited, and an apply changed the same settings to something else, so it
    ended. Null when no apply decided it.
    """

    config_version_id: Optional[str] = FieldInfo(alias="configVersionId")
    """
    The version of the agent made by the apply that `configOutcome` is about. Null
    with it.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """When the job was created (ISO 8601)."""

    current_value: Optional[float] = FieldInfo(alias="currentValue")

    customer_integration_id: Optional[str] = FieldInfo(alias="customerIntegrationId")

    dismiss_note: Optional[str] = FieldInfo(alias="dismissNote")
    """
    What the person who dismissed the job wrote about why. Null when they wrote
    nothing.
    """

    dismiss_reason: Optional[
        Literal["NOT_A_REAL_PROBLEM", "FIX_IS_WRONG", "WANTED_BEHAVIOUR", "OTHER", "PULL_REQUEST_CLOSED"]
    ] = FieldInfo(alias="dismissReason")
    """
    Why the job was dismissed: NOT_A_REAL_PROBLEM, FIX_IS_WRONG, WANTED_BEHAVIOUR
    (the agent should keep doing this), OTHER, or PULL_REQUEST_CLOSED (its pull
    request on GitHub was closed without merging). Null unless it was dismissed with
    a reason.
    """

    dismissed_at: Optional[str] = FieldInfo(alias="dismissedAt")
    """When a person dismissed the job (ISO 8601). Null unless it was."""

    dismissed_by_user_id: Optional[str] = FieldInfo(alias="dismissedByUserId")
    """Who dismissed the job. Null unless a person did."""

    effect: Optional[AutoimproveJobEffect]
    """
    For a promoted job: how its issue went on live calls and chats since the fix
    went live. Null until it is promoted, and for a job with no issue to watch.
    """

    final_report: Optional[str] = FieldInfo(alias="finalReport")

    initiated_by_user_id: Optional[str] = FieldInfo(alias="initiatedByUserId")

    issue_id: Optional[str] = FieldInfo(alias="issueId")

    issue_reopened_at: Optional[str] = FieldInfo(alias="issueReopenedAt")
    """
    When rolling the job back also reopened the issue it had resolved (ISO 8601).
    Null when the issue stayed as it was. Roark does not start another job for a
    reopened issue by itself.
    """

    iteration_count: int = FieldInfo(alias="iterationCount")

    log_entries: List[AutoimproveLogEntry] = FieldInfo(alias="logEntries")
    """The full worklog, oldest first."""

    max_iterations: int = FieldInfo(alias="maxIterations")

    max_sim_calls: int = FieldInfo(alias="maxSimCalls")

    objective_id: Optional[str] = FieldInfo(alias="objectiveId")

    objective_label: str = FieldInfo(alias="objectiveLabel")

    objective_metric_definition_id: Optional[str] = FieldInfo(alias="objectiveMetricDefinitionId")
    """
    The metric the job moves. Null while the job has yet to create one, for an
    objective no metric measures.
    """

    organization_id: str = FieldInfo(alias="organizationId")

    project_id: str = FieldInfo(alias="projectId")

    promoted_at: Optional[str] = FieldInfo(alias="promotedAt")
    """When the job was promoted (ISO 8601). Null until it is."""

    promoted_by_user_id: Optional[str] = FieldInfo(alias="promotedByUserId")
    """
    Who promoted the job. Null when it is not promoted, or when Roark promoted it on
    its own.
    """

    promoted_version_id: Optional[str] = FieldInfo(alias="promotedVersionId")
    """
    For an agent hosted on Roark: the version that promoting the job published. Null
    until then.
    """

    pull_request: Optional[AutoimproveJobPullRequest] = FieldInfo(alias="pullRequest")
    """
    The GitHub pull request that makes the fix live, for an agent managed by config
    as code whose repository is connected. Null when there is none.
    """

    rolled_back_at: Optional[str] = FieldInfo(alias="rolledBackAt")
    """When the promoted changes were rolled back (ISO 8601). Null otherwise."""

    rolled_back_by_user_id: Optional[str] = FieldInfo(alias="rolledBackByUserId")
    """Who rolled the promoted version back. Null until a person does."""

    saved_tests_cases_checked: Optional[int] = FieldInfo(alias="savedTestsCasesChecked")
    """
    How many of the Autoimprove suite's cases ran on the changes. Fewer than
    savedTestsCasesTotal when the month's suite test calls paid for only some. Null
    until the suite ran on the changes.
    """

    saved_tests_cases_total: Optional[int] = FieldInfo(alias="savedTestsCasesTotal")
    """
    How many cases the Autoimprove suite held when it ran on the changes. Null until
    it ran.
    """

    saved_tests_checked_at: Optional[str] = FieldInfo(alias="savedTestsCheckedAt")
    """
    When the agent's Autoimprove suite was last run on the job's changes (ISO 8601).
    Null until it was.
    """

    saved_tests_copy_run_plan_job_id: Optional[str] = FieldInfo(alias="savedTestsCopyRunPlanJobId")
    """
    The run of the agent's Autoimprove suite on the job's changes. Null when none
    ran.
    """

    saved_tests_live_run_plan_job_id: Optional[str] = FieldInfo(alias="savedTestsLiveRunPlanJobId")
    """
    The run of the Autoimprove suite on the live agent that the changes were
    compared with. Null when none ran.
    """

    saved_tests_regressed_metric_definition_ids: Optional[List[str]] = FieldInfo(
        alias="savedTestsRegressedMetricDefinitionIds"
    )
    """
    The suite checks that passed on the live agent and failed on the changes. Null
    unless REGRESSED.
    """

    saved_tests_result: Optional[Literal["PASSED", "REGRESSED", "NO_SAVED_TESTS", "BUDGET_USED", "NO_VERDICT"]] = (
        FieldInfo(alias="savedTestsResult")
    )
    """
    How the agent's Autoimprove suite did on the job's changes before it was
    offered: PASSED, REGRESSED (a suite check that passes on the live agent failed
    on the changes, so the job was not offered), NO_SAVED_TESTS (the agent has no
    suite yet), BUDGET_USED (the suite's share of the month's automatic-fix budget
    could not pay for the run) or NO_VERDICT (the run graded nothing). Null until a
    job reaches that step.
    """

    saved_tests_retry_run_plan_job_id: Optional[str] = FieldInfo(alias="savedTestsRetryRunPlanJobId")
    """
    The second try of the suite cases that failed on the changes and passed on the
    live agent. Null when no case needed one.
    """

    sim_calls_used: int = FieldInfo(alias="simCallsUsed")

    staging_agent_id: str = FieldInfo(alias="stagingAgentId")

    staging_base_version_id: Optional[str] = FieldInfo(alias="stagingBaseVersionId")
    """
    For an agent hosted on Roark: the version that was live when the job copied its
    settings. Rolling back returns to it. Null for every other agent.
    """

    staging_kind: Literal["DESIGNATED", "SHADOW", "CHANNEL", "VERSION"] = FieldInfo(alias="stagingKind")

    status: Literal[
        "RUNNING",
        "NEEDS_INPUT",
        "PAUSED",
        "AWAITING_PROMOTE",
        "PROMOTED",
        "NO_FIX",
        "CANCELLED",
        "FAILED",
        "DISMISSED",
        "NOT_REPRODUCED",
    ]

    target_value: float = FieldInfo(alias="targetValue")

    trigger: Literal["ISSUE", "RUN_THRESHOLD_FAILED", "USER", "DEGRADATION"]

    updated_at: str = FieldInfo(alias="updatedAt")
    """When the job last changed (ISO 8601)."""

    validation_run_plan_id: Optional[str] = FieldInfo(alias="validationRunPlanId")

    working_memory: Optional[str] = FieldInfo(alias="workingMemory")


class AutoimproveJobGetByIDResponse(BaseModel):
    data: Data

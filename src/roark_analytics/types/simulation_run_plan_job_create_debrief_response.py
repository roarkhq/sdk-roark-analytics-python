# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "SimulationRunPlanJobCreateDebriefResponse",
    "Data",
    "DataReport",
    "DataReportAcknowledgedTheme",
    "DataReportAcknowledgedThemeIssue",
    "DataReportAcknowledgedThemeSuggestedMetric",
    "DataReportAcknowledgedThemeSuggestedMetricTrial",
    "DataReportExecutiveSummary",
    "DataReportExecutiveSummarySection",
    "DataReportKeyFinding",
    "DataReportQuestion",
    "DataReportRecommendation",
    "DataReportTrend",
    "DataReportTrendRow",
]


class DataReportAcknowledgedThemeIssue(BaseModel):
    """
    The project issue the theme was recorded on, with the issue's status now. Null
    on reports written before themes were recorded as issues, and on a theme that
    was set aside.
    """

    id: str

    status: Literal["OPEN", "ACKED", "RESOLVED"]
    """Lifecycle state"""


class DataReportAcknowledgedThemeSuggestedMetricTrial(BaseModel):
    """
    For CREATE_METRIC: how the drafted metric did on this run's calls. It was tried
    on the calls the theme rests on and on other calls of the run.
    """

    finding_calls_failed: int = FieldInfo(alias="findingCallsFailed")

    finding_calls_tried: int = FieldInfo(alias="findingCallsTried")

    other_calls_failed: int = FieldInfo(alias="otherCallsFailed")

    other_calls_tried: int = FieldInfo(alias="otherCallsTried")


class DataReportAcknowledgedThemeSuggestedMetric(BaseModel):
    """
    On a REVIEW theme: a metric that would measure this on later runs. Null when
    none is suggested, and for a short while after the report is ready, while
    suggestions are worked out.
    """

    description: str
    """
    What the metric measures. For CREATE_METRIC this is the rule the agent is held
    to: use it as the instructions of a new custom metric.
    """

    kind: Literal["ADD_METRIC", "CREATE_METRIC"]
    """
    ADD_METRIC: a metric the project already has measures this and was not on the
    run. CREATE_METRIC: a yes/no metric drafted for it.
    """

    metric_definition_id: Optional[str] = FieldInfo(alias="metricDefinitionId")
    """
    The metric to add to the run plan: the existing one for ADD_METRIC, and the
    created one once a CREATE_METRIC suggestion is APPLIED. Null for a drafted
    metric that has not been created.
    """

    min_pass_rate: Optional[float] = FieldInfo(alias="minPassRate")
    """
    The suggested share of calls that must pass, 0 to 100. Null when the metric is
    measured without counting towards the result.
    """

    name: str

    status: Literal["PROPOSED", "APPLIED", "DISMISSED"]
    """PROPOSED until it is added to the run plan, then APPLIED."""

    trial: Optional[DataReportAcknowledgedThemeSuggestedMetricTrial]
    """
    For CREATE_METRIC: how the drafted metric did on this run's calls. It was tried
    on the calls the theme rests on and on other calls of the run.
    """


class DataReportAcknowledgedTheme(BaseModel):
    affected_call_count: int = FieldInfo(alias="affectedCallCount")

    analysis: str

    call_ids: List[str] = FieldInfo(alias="callIds")

    check_names: List[str] = FieldInfo(alias="checkNames")

    impact: Optional[Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]]

    issue: Optional[DataReportAcknowledgedThemeIssue]
    """
    The project issue the theme was recorded on, with the issue's status now. Null
    on reports written before themes were recorded as issues, and on a theme that
    was set aside.
    """

    lifecycle: Optional[Literal["NEW", "PERSISTENT", "IMPROVING", "FIXED"]]

    missed_by_metrics: List[str] = FieldInfo(alias="missedByMetrics")
    """
    On a REVIEW theme: the measured metrics that judge this behaviour and did not
    flag these calls. Empty when none covers it.
    """

    prevalence: Optional[Literal["WIDESPREAD", "RECURRING", "ISOLATED"]]

    root_cause_channel: Optional[
        Literal["PROMPT", "VOICE_CONFIG", "STT", "SPEECH_MODEL", "LLM_MODEL", "INFRA", "EXTERNAL"]
    ] = FieldInfo(alias="rootCauseChannel")

    severity: Literal["HIGH", "MEDIUM", "LOW"]

    slug: str

    source: Literal["CHECK", "REVIEW"]
    """
    CHECK when a check on the run failed. REVIEW when the blindspot review found it
    and no measured metric did.
    """

    suggested_metric: Optional[DataReportAcknowledgedThemeSuggestedMetric] = FieldInfo(alias="suggestedMetric")
    """
    On a REVIEW theme: a metric that would measure this on later runs. Null when
    none is suggested, and for a short while after the report is ready, while
    suggestions are worked out.
    """

    title: str

    total_call_count: int = FieldInfo(alias="totalCallCount")


class DataReportExecutiveSummarySection(BaseModel):
    body: str

    heading: Optional[str]

    metric_definition_ids: List[str] = FieldInfo(alias="metricDefinitionIds")
    """
    Ids of the checks this text names. Empty when it names none, and on reports
    generated before references were recorded.
    """

    theme_slugs: List[str] = FieldInfo(alias="themeSlugs")
    """
    Slugs of the failure themes this text is about. Each matches a `slug` in
    `themes`, which lists the calls. Empty when it is about none, and on reports
    generated before references were recorded.
    """


class DataReportExecutiveSummary(BaseModel):
    paragraphs: List[str]

    sections: List[DataReportExecutiveSummarySection]


class DataReportKeyFinding(BaseModel):
    body: str

    call_ids: List[str] = FieldInfo(alias="callIds")
    """The calls the finding is about."""

    metric_definition_ids: List[str] = FieldInfo(alias="metricDefinitionIds")
    """
    Ids of the checks this text names. Empty when it names none, and on reports
    generated before references were recorded.
    """

    theme_slugs: List[str] = FieldInfo(alias="themeSlugs")
    """
    Slugs of the failure themes this text is about. Each matches a `slug` in
    `themes`, which lists the calls. Empty when it is about none, and on reports
    generated before references were recorded.
    """

    title: str


class DataReportQuestion(BaseModel):
    affected_call_count: int = FieldInfo(alias="affectedCallCount")

    analysis: str

    call_ids: List[str] = FieldInfo(alias="callIds")

    impact: Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]

    question: str

    slug: str

    title: str

    total_call_count: int = FieldInfo(alias="totalCallCount")


class DataReportRecommendation(BaseModel):
    body: str

    channel: Optional[Literal["PROMPT", "VOICE_CONFIG", "STT", "SPEECH_MODEL", "LLM_MODEL", "INFRA", "EXTERNAL"]]

    current_text: Optional[str] = FieldInfo(alias="currentText")
    """For a prompt fix: the text to replace."""

    order: int

    severity: Optional[Literal["HIGH", "MEDIUM", "LOW"]]

    suggested_text: Optional[str] = FieldInfo(alias="suggestedText")
    """For a prompt fix: the replacement."""

    theme_slugs: List[str] = FieldInfo(alias="themeSlugs")

    title: str


class DataReportTrendRow(BaseModel):
    check_name: str = FieldInfo(alias="checkName")

    current_pass_rate: Optional[float] = FieldInfo(alias="currentPassRate")

    lifecycle: Optional[Literal["NEW", "PERSISTENT", "IMPROVING", "FIXED"]]

    previous_pass_rate: Optional[float] = FieldInfo(alias="previousPassRate")


class DataReportTrend(BaseModel):
    """The checks against the previous run, as of generation."""

    baseline_run_number: Optional[int] = FieldInfo(alias="baselineRunNumber")

    baseline_run_plan_job_id: str = FieldInfo(alias="baselineRunPlanJobId")

    rows: List[DataReportTrendRow]


class DataReport(BaseModel):
    acknowledged_themes: List[DataReportAcknowledgedTheme] = FieldInfo(alias="acknowledgedThemes")
    """
    Themes whose issue was already acknowledged, or marked as not an issue, when the
    report was written. Kept out of `themes`: the report does not raise them again.
    """

    executive_summary: DataReportExecutiveSummary = FieldInfo(alias="executiveSummary")

    generated_at: str = FieldInfo(alias="generatedAt")

    key_findings: List[DataReportKeyFinding] = FieldInfo(alias="keyFindings")

    questions: List[DataReportQuestion]
    """
    Behaviour the blindspot review saw that may be intended. Each is a question for
    the agent owner, with the calls it was seen on.
    """

    recommendations: List[DataReportRecommendation]

    themes: List[DataReportAcknowledgedTheme]
    """Failure themes, clustered across the run’s failing calls."""

    trend: Optional[DataReportTrend]
    """The checks against the previous run, as of generation."""

    verdict: Literal["PASSED", "THRESHOLD_FAILED"]

    verdict_summary: str = FieldInfo(alias="verdictSummary")
    """
    One-paragraph verdict, e.g. "Not ready to promote. ..."
    """

    went_well: List[DataReportKeyFinding] = FieldInfo(alias="wentWell")


class Data(BaseModel):
    """
    The run’s written debrief: executive summary, failure themes and
    recommendations. Generated automatically when a run with graded calls settles.
    """

    completed_at: Optional[str] = FieldInfo(alias="completedAt")

    created_at: str = FieldInfo(alias="createdAt")

    debrief_id: str = FieldInfo(alias="debriefId")

    error_message: Optional[str] = FieldInfo(alias="errorMessage")

    report: Optional[DataReport]
    """Present once READY."""

    status: Literal["PENDING", "GENERATING", "READY", "FAILED"]
    """
    PENDING and GENERATING while it is written (usually a few minutes), then READY
    or FAILED.
    """


class SimulationRunPlanJobCreateDebriefResponse(BaseModel):
    data: Data
    """
    The run’s written debrief: executive summary, failure themes and
    recommendations. Generated automatically when a run with graded calls settles.
    """

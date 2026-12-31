# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "SimulationRunPlanJobGetResultsResponse",
    "Data",
    "DataAttemptSummary",
    "DataBreakdown",
    "DataBreakdownByAgent",
    "DataCall",
    "DataCallCheck",
    "DataCallValue",
    "DataComparison",
    "DataComparisonBaselineRun",
    "DataComparisonCheck",
    "DataDebrief",
    "DataDebriefReport",
    "DataDebriefReportAcknowledgedTheme",
    "DataDebriefReportAcknowledgedThemeIssue",
    "DataDebriefReportAcknowledgedThemeSuggestedMetric",
    "DataDebriefReportAcknowledgedThemeSuggestedMetricTrial",
    "DataDebriefReportExecutiveSummary",
    "DataDebriefReportExecutiveSummarySection",
    "DataDebriefReportKeyFinding",
    "DataDebriefReportQuestion",
    "DataDebriefReportRecommendation",
    "DataDebriefReportTrend",
    "DataDebriefReportTrendRow",
    "DataFlowSequenceRun",
    "DataFlowSequenceRunCheck",
    "DataFlowSequenceRunCustomer",
    "DataFlowSequenceRunStep",
    "DataFlowSequenceSummary",
    "DataMetric",
    "DataMetricCheck",
    "DataMetricCustomerFlow",
    "DataMetricDistribution",
    "DataMetricNumeric",
    "DataRun",
    "DataSummary",
    "DataSweepAttribution",
    "DataSweepAttributionCheck",
    "DataSweepAttributionCheckWorseValue",
    "DataSweepAttributionNeverSpokeValue",
    "DataSweepAttributionValue",
    "DataVerdict",
    "DataVerdictCheck",
    "DataVerdictFailureUnionMember0",
    "DataVerdictFailureUnionMember1",
    "DataVerdictFailureUnionMember2",
    "DataVerdictFailureUnionMember3",
    "DataVerdictFailureUnionMember4",
]


class DataAttemptSummary(BaseModel):
    """
    The run’s simulations against its test cases. Differs from a plain job count
    only when the run retried invalidated simulations.
    """

    attempt_count: int = FieldInfo(alias="attemptCount")
    """Every simulation placed, retries included. Each is a separate, billed call."""

    retry_count: int = FieldInfo(alias="retryCount")
    """Simulations placed as a retry of an earlier attempt that was invalidated."""

    silent_attempt_count: int = FieldInfo(alias="silentAttemptCount")
    """
    Simulations your agent never spoke on, including the ones a retry replaced.
    Leaves out the ones nobody spoke on with an agent built on Roark that waits for
    the caller to speak first.
    """

    still_silent_test_case_count: int = FieldInfo(alias="stillSilentTestCaseCount")
    """
    Test cases whose final attempt your agent still never spoke on. This is what the
    `AGENT_NEVER_SPOKE` verdict failure counts.
    """

    test_case_count: int = FieldInfo(alias="testCaseCount")
    """
    Test cases in the run. Each one has a single final attempt that its result is
    read from.
    """


class DataBreakdownByAgent(BaseModel):
    call_pass_rate: Optional[float] = FieldInfo(alias="callPassRate")
    """0-100. Null when nothing was evaluated."""

    calls: int
    """Counted simulations in the group."""

    evaluated_calls: int = FieldInfo(alias="evaluatedCalls")

    key: str
    """The agent or persona ID."""

    label: str

    passed_calls: int = FieldInfo(alias="passedCalls")

    score: Optional[float]
    """The group’s own score. 0-100. Null when nothing was evaluated."""


class DataBreakdown(BaseModel):
    by_agent: List[DataBreakdownByAgent] = FieldInfo(alias="byAgent")

    by_persona: List[DataBreakdownByAgent] = FieldInfo(alias="byPersona")


class DataCallCheck(BaseModel):
    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    metric_name: str = FieldInfo(alias="metricName")

    passed: bool


class DataCallValue(BaseModel):
    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    metric_name: str = FieldInfo(alias="metricName")

    output_type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"] = FieldInfo(
        alias="outputType"
    )

    participant_role: Optional[Literal["AGENT", "CUSTOMER", "SIMULATED_CUSTOMER", "BACKGROUND_SPEAKER"]] = FieldInfo(
        alias="participantRole"
    )

    reasoning: Optional[str]

    value: Union[float, bool, str, None]


class DataCall(BaseModel):
    agent_name: Optional[str] = FieldInfo(alias="agentName")

    attempt_number: int = FieldInfo(alias="attemptNumber")

    call_id: Optional[str] = FieldInfo(alias="callId")
    """
    Use with GET /v1/call/{callId} for the transcript, recording and every metric
    value.
    """

    checks: List[DataCallCheck]

    counted: bool
    """False for an invalidated simulation: listed, never scored."""

    duration_ms: Optional[int] = FieldInfo(alias="durationMs")

    passed: Optional[bool]
    """
    Passed every check that graded it. Null when no check graded it, or it does not
    count.
    """

    persona_name: Optional[str] = FieldInfo(alias="personaName")

    retry_of_simulation_job_id: Optional[str] = FieldInfo(alias="retryOfSimulationJobId")

    simulation_job_id: str = FieldInfo(alias="simulationJobId")

    status: Literal[
        "QUEUED",
        "CONNECTING",
        "IN_CALL",
        "PROCESSING",
        "COMPLETED",
        "ERROR",
        "TIMED_OUT",
        "CANCELLED",
        "INVALIDATED",
        "NOT_RUN",
    ]
    """
    QUEUED, CONNECTING, IN_CALL and PROCESSING while the simulation runs. Once
    settled: COMPLETED, TIMED_OUT (ran to the maximum duration, still graded), ERROR
    (failed on the agent’s side), NOT_RUN (failed on Roark’s side, or was refused,
    before producing a result), CANCELLED, or INVALIDATED (ran, but was invalidated,
    so its result does not count).
    """

    values: List[DataCallValue]
    """
    Call-level values of the run’s other metrics. Empty without the `metric:read`
    permission. Per-turn values are on GET /v1/call/{callId}/metrics.
    """


class DataComparisonBaselineRun(BaseModel):
    ended_at: Optional[str] = FieldInfo(alias="endedAt")

    run_number: Optional[int] = FieldInfo(alias="runNumber")

    simulation_run_plan_job_id: str = FieldInfo(alias="simulationRunPlanJobId")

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


class DataComparisonCheck(BaseModel):
    baseline_pass_rate: Optional[float] = FieldInfo(alias="baselinePassRate")

    current_pass_rate: Optional[float] = FieldInfo(alias="currentPassRate")

    delta: Optional[float]

    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    metric_name: str = FieldInfo(alias="metricName")


class DataComparison(BaseModel):
    baseline_call_pass_rate: Optional[float] = FieldInfo(alias="baselineCallPassRate")

    baseline_run: DataComparisonBaselineRun = FieldInfo(alias="baselineRun")

    baseline_score: Optional[float] = FieldInfo(alias="baselineScore")

    baseline_source: Literal["PREVIOUS_RUN", "REQUESTED"] = FieldInfo(alias="baselineSource")
    """REQUESTED when `compareToJobId` picked the baseline, PREVIOUS_RUN otherwise."""

    call_pass_rate_delta: Optional[float] = FieldInfo(alias="callPassRateDelta")

    checks: List[DataComparisonCheck]
    """Every check either run was graded on. A side that did not grade it reads null."""

    current_call_pass_rate: Optional[float] = FieldInfo(alias="currentCallPassRate")

    current_score: Optional[float] = FieldInfo(alias="currentScore")

    score_delta: Optional[float] = FieldInfo(alias="scoreDelta")
    """Current minus baseline, in points."""


class DataDebriefReportAcknowledgedThemeIssue(BaseModel):
    """
    The project issue the theme was recorded on, with the issue's status now. Null
    on reports written before themes were recorded as issues, and on a theme that
    was set aside.
    """

    id: str

    status: Literal["OPEN", "ACKED", "RESOLVED"]
    """Lifecycle state"""


class DataDebriefReportAcknowledgedThemeSuggestedMetricTrial(BaseModel):
    """
    For CREATE_METRIC: how the drafted metric did on this run's calls. It was tried
    on the calls the theme rests on and on other calls of the run.
    """

    finding_calls_failed: int = FieldInfo(alias="findingCallsFailed")

    finding_calls_tried: int = FieldInfo(alias="findingCallsTried")

    other_calls_failed: int = FieldInfo(alias="otherCallsFailed")

    other_calls_tried: int = FieldInfo(alias="otherCallsTried")


class DataDebriefReportAcknowledgedThemeSuggestedMetric(BaseModel):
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

    trial: Optional[DataDebriefReportAcknowledgedThemeSuggestedMetricTrial]
    """
    For CREATE_METRIC: how the drafted metric did on this run's calls. It was tried
    on the calls the theme rests on and on other calls of the run.
    """


class DataDebriefReportAcknowledgedTheme(BaseModel):
    affected_call_count: int = FieldInfo(alias="affectedCallCount")

    analysis: str

    call_ids: List[str] = FieldInfo(alias="callIds")

    check_names: List[str] = FieldInfo(alias="checkNames")

    impact: Optional[Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]]

    issue: Optional[DataDebriefReportAcknowledgedThemeIssue]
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

    suggested_metric: Optional[DataDebriefReportAcknowledgedThemeSuggestedMetric] = FieldInfo(alias="suggestedMetric")
    """
    On a REVIEW theme: a metric that would measure this on later runs. Null when
    none is suggested, and for a short while after the report is ready, while
    suggestions are worked out.
    """

    title: str

    total_call_count: int = FieldInfo(alias="totalCallCount")


class DataDebriefReportExecutiveSummarySection(BaseModel):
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


class DataDebriefReportExecutiveSummary(BaseModel):
    paragraphs: List[str]

    sections: List[DataDebriefReportExecutiveSummarySection]


class DataDebriefReportKeyFinding(BaseModel):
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


class DataDebriefReportQuestion(BaseModel):
    affected_call_count: int = FieldInfo(alias="affectedCallCount")

    analysis: str

    call_ids: List[str] = FieldInfo(alias="callIds")

    impact: Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]

    question: str

    slug: str

    title: str

    total_call_count: int = FieldInfo(alias="totalCallCount")


class DataDebriefReportRecommendation(BaseModel):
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


class DataDebriefReportTrendRow(BaseModel):
    check_name: str = FieldInfo(alias="checkName")

    current_pass_rate: Optional[float] = FieldInfo(alias="currentPassRate")

    lifecycle: Optional[Literal["NEW", "PERSISTENT", "IMPROVING", "FIXED"]]

    previous_pass_rate: Optional[float] = FieldInfo(alias="previousPassRate")


class DataDebriefReportTrend(BaseModel):
    """The checks against the previous run, as of generation."""

    baseline_run_number: Optional[int] = FieldInfo(alias="baselineRunNumber")

    baseline_run_plan_job_id: str = FieldInfo(alias="baselineRunPlanJobId")

    rows: List[DataDebriefReportTrendRow]


class DataDebriefReport(BaseModel):
    acknowledged_themes: List[DataDebriefReportAcknowledgedTheme] = FieldInfo(alias="acknowledgedThemes")
    """
    Themes whose issue was already acknowledged, or marked as not an issue, when the
    report was written. Kept out of `themes`: the report does not raise them again.
    """

    executive_summary: DataDebriefReportExecutiveSummary = FieldInfo(alias="executiveSummary")

    generated_at: str = FieldInfo(alias="generatedAt")

    key_findings: List[DataDebriefReportKeyFinding] = FieldInfo(alias="keyFindings")

    questions: List[DataDebriefReportQuestion]
    """
    Behaviour the blindspot review saw that may be intended. Each is a question for
    the agent owner, with the calls it was seen on.
    """

    recommendations: List[DataDebriefReportRecommendation]

    themes: List[DataDebriefReportAcknowledgedTheme]
    """Failure themes, clustered across the run’s failing calls."""

    trend: Optional[DataDebriefReportTrend]
    """The checks against the previous run, as of generation."""

    verdict: Literal["PASSED", "THRESHOLD_FAILED"]

    verdict_summary: str = FieldInfo(alias="verdictSummary")
    """
    One-paragraph verdict, e.g. "Not ready to promote. ..."
    """

    went_well: List[DataDebriefReportKeyFinding] = FieldInfo(alias="wentWell")


class DataDebrief(BaseModel):
    """
    The run’s written debrief: executive summary, failure themes and
    recommendations. Generated automatically when a run with graded calls settles.
    """

    completed_at: Optional[str] = FieldInfo(alias="completedAt")

    created_at: str = FieldInfo(alias="createdAt")

    debrief_id: str = FieldInfo(alias="debriefId")

    error_message: Optional[str] = FieldInfo(alias="errorMessage")

    report: Optional[DataDebriefReport]
    """Present once READY."""

    status: Literal["PENDING", "GENERATING", "READY", "FAILED"]
    """
    PENDING and GENERATING while it is written (usually a few minutes), then READY
    or FAILED.
    """


class DataFlowSequenceRunCheck(BaseModel):
    """How one check of the run went over one sequence run."""

    failed_steps: List[int] = FieldInfo(alias="failedSteps")
    """The steps the check graded and failed, from 1."""

    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    metric_id: str = FieldInfo(alias="metricId")
    """The check’s slug."""

    name: str

    passed: Optional[bool]
    """
    True when every step the check graded passed it, false when any failed. Null
    when it graded no step, e.g. Memory Accuracy, which does not grade a first step.
    """


class DataFlowSequenceRunCustomer(BaseModel):
    """Who went through it. All null for a sequence with no customers listed."""

    label: Optional[str]

    persona_id: Optional[str] = FieldInfo(alias="personaId")

    position: Optional[int]
    """
    The customer's place in the sequence's customer list, from 1. Tells apart two
    customers with the same persona.
    """


class DataFlowSequenceRunStep(BaseModel):
    outcome: Literal["WAITING", "IN_PROGRESS", "COMPLETED", "DID_NOT_COMPLETE", "SKIPPED"]
    """
    `WAITING` for its turn, `IN_PROGRESS`, `COMPLETED` when its conversation
    happened (whatever its checks scored), `DID_NOT_COMPLETE` (no answer, busy, the
    agent never spoke, the maximum duration, an invalidation, a timeout or a
    cancel), `SKIPPED` after an earlier step did not complete under `STOP`.
    """

    simulation_job_id: str = FieldInfo(alias="simulationJobId")
    """The step's latest attempt."""

    step: int
    """Position in the sequence, from 1."""


class DataFlowSequenceRun(BaseModel):
    """
    One customer going through one flow sequence, with how each check went over its
    steps.
    """

    id: str

    checks: List[DataFlowSequenceRunCheck]
    """
    Every check of the run, over this sequence run's steps: each step read off its
    latest attempt, a step that does not count left out.
    """

    customer: DataFlowSequenceRunCustomer
    """Who went through it. All null for a sequence with no customers listed."""

    ended_at: Optional[str] = FieldInfo(alias="endedAt")

    flow_sequence_id: str = FieldInfo(alias="flowSequenceId")
    """The plan's sequence this run came from."""

    iteration: int
    """This customer's run of the sequence, from 1."""

    name: str

    next_step_not_before: Optional[str] = FieldInfo(alias="nextStepNotBefore")
    """
    While running: the earliest the next step dials (the previous call end plus the
    wait).
    """

    started_at: Optional[str] = FieldInfo(alias="startedAt")
    """When its first step started. Null while pending."""

    status: Literal["PENDING", "RUNNING", "COMPLETED", "STOPPED", "CANCELLED"]
    """
    `PENDING` until its first step dials, `RUNNING`, `COMPLETED` when every step
    ran, `STOPPED` when a step did not complete and the rest were skipped,
    `CANCELLED` with the run.
    """

    step_count: int = FieldInfo(alias="stepCount")
    """Steps in the sequence, skipped ones included."""

    steps: List[DataFlowSequenceRunStep]

    stop_reason: Optional[str] = FieldInfo(alias="stopReason")

    stopped_at_step: Optional[int] = FieldInfo(alias="stoppedAtStep")
    """The step that did not complete, from 1."""


class DataFlowSequenceSummary(BaseModel):
    cancelled: int

    completed: int
    """Sequence runs whose every step ran."""

    pending: int

    running: int

    skipped_steps: int = FieldInfo(alias="skippedSteps")
    """Steps skipped because an earlier step did not complete."""

    stopped: int
    """
    Sequence runs that stopped because a step did not complete. Not zero means part
    of the run was skipped, whether or not the plan has checks.
    """

    total: int
    """Sequence runs: one per customer, iteration and agent endpoint."""


class DataMetricCheck(BaseModel):
    """The check’s tally. Null for a metric that is not a check."""

    evaluated_calls: int = FieldInfo(alias="evaluatedCalls")

    failed_calls: int = FieldInfo(alias="failedCalls")

    pass_rate: Optional[float] = FieldInfo(alias="passRate")
    """0-100. Null when nothing was evaluated."""

    passed_calls: int = FieldInfo(alias="passedCalls")


class DataMetricCustomerFlow(BaseModel):
    """A flow one of the run's metrics is attached to."""

    id: str
    """The flow."""

    name: Optional[str]
    """The flow as the run ran it. Null when no simulation of the run ran the flow."""


class DataMetricDistribution(BaseModel):
    count: int

    value: str


class DataMetricNumeric(BaseModel):
    """
    For NUMERIC, SCALE, COUNT and OFFSET metrics. Null when nothing was captured, or
    without the `metric:read` permission.
    """

    average: float

    max: float

    median: float

    min: float

    p95: float


class DataMetric(BaseModel):
    check: Optional[DataMetricCheck]
    """The check’s tally. Null for a metric that is not a check."""

    customer_flows: Optional[List[DataMetricCustomerFlow]] = FieldInfo(alias="customerFlows")
    """
    The flows the metric is attached to: it is collected only on simulations of
    these flows. Null when it is run-wide, collected on every simulation.
    """

    distribution: Optional[List[DataMetricDistribution]]
    """
    How many values took each reading, for BOOLEAN, SCALE and CLASSIFICATION
    metrics. Null without the `metric:read` permission.
    """

    evaluated_calls: int = FieldInfo(alias="evaluatedCalls")
    """Counted simulations with at least one value."""

    in_scope_calls: int = FieldInfo(alias="inScopeCalls")
    """
    Counted simulations the metric applies to: all of them for a run-wide metric,
    those of `customerFlows` otherwise.
    """

    is_check: bool = FieldInfo(alias="isCheck")
    """A threshold: one of the checks the run is judged on."""

    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    metric_id: str = FieldInfo(alias="metricId")
    """The metric’s slug."""

    name: str

    numeric: Optional[DataMetricNumeric]
    """
    For NUMERIC, SCALE, COUNT and OFFSET metrics. Null when nothing was captured, or
    without the `metric:read` permission.
    """

    output_type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"] = FieldInfo(
        alias="outputType"
    )

    sample_size: int = FieldInfo(alias="sampleSize")
    """Values across those simulations. A per-turn metric has several per call."""

    unit_symbol: Optional[str] = FieldInfo(alias="unitSymbol")
    """Unit of `numeric`, e.g. `ms`."""


class DataRun(BaseModel):
    created_at: str = FieldInfo(alias="createdAt")

    duration_ms: Optional[int] = FieldInfo(alias="durationMs")
    """Wall-clock run time. Null until the run ends."""

    ended_at: Optional[str] = FieldInfo(alias="endedAt")

    run_number: Optional[int] = FieldInfo(alias="runNumber")
    """Per-project run number, shown as SR-42 in the app."""

    simulation_run_plan_id: str = FieldInfo(alias="simulationRunPlanId")

    simulation_run_plan_job_id: str = FieldInfo(alias="simulationRunPlanJobId")

    simulation_run_plan_name: Optional[str] = FieldInfo(alias="simulationRunPlanName")
    """The run plan’s name. Null when the plan has since been deleted."""

    started_at: Optional[str] = FieldInfo(alias="startedAt")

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

    triggered_by: Literal["SCHEDULED", "USER_TRIGGERED_FROM_UI", "RE_RUN", "TRIGGERED_FROM_API", "SYSTEM"] = FieldInfo(
        alias="triggeredBy"
    )


class DataSummary(BaseModel):
    call_pass_rate: Optional[float] = FieldInfo(alias="callPassRate")
    """passedCalls / evaluatedCalls, 0-100. Null when nothing was evaluated."""

    check_pass_rate: Optional[float] = FieldInfo(alias="checkPassRate")
    """
    Every (check, simulation) verdict pooled. 0-100. Null when nothing was
    evaluated.
    """

    completed_calls: int = FieldInfo(alias="completedCalls")
    """Counted simulations that connected and produced a conversation."""

    counted_calls: int = FieldInfo(alias="countedCalls")
    """Simulations whose results count: all but the invalidated ones."""

    evaluated_calls: int = FieldInfo(alias="evaluatedCalls")
    """Counted simulations at least one check graded."""

    failed_calls: int = FieldInfo(alias="failedCalls")
    """Evaluated simulations that failed at least one check."""

    passed_calls: int = FieldInfo(alias="passedCalls")
    """Evaluated simulations that passed every check."""

    score: Optional[float]
    """
    The run’s score: the mean of each check’s pass rate, the same number as
    `verdict.score`. 0-100. Null when nothing was evaluated.
    """

    total_calls: int = FieldInfo(alias="totalCalls")
    """Every simulation of the run, retries included."""


class DataSweepAttributionCheckWorseValue(BaseModel):
    """A value that failed a check significantly more often than the rest of the run."""

    adjusted_p_value: float = FieldInfo(alias="adjustedPValue")
    """
    How likely a difference at least this large would be by chance alone, after
    correcting for every comparison in the run (Benjamini-Hochberg). The value is
    called worse only when this is at most `falseDiscoveryRate`.
    """

    evaluated: int

    failed: int

    failure_rate: Optional[float] = FieldInfo(alias="failureRate")
    """Share of the counted simulations at this value that failed the check, 0-100."""

    key: str
    """
    The arm's identity: the override signature its calls ran with, e.g.
    `BACKGROUND_NOISE=DRIVING;BACKGROUND_NOISE_VOLUME=0.7`. Join on this rather than
    on `value`: a sweep can run one value as several arms (Driving at 70% and at
    100%), and those share a value.
    """

    label: str

    rest_failure_rate: Optional[float] = FieldInfo(alias="restFailureRate")
    """
    The same share across every other value combined, 0-100. This is what the value
    is compared with.
    """

    value: str


class DataSweepAttributionCheck(BaseModel):
    """How one check's failures relate to the swept property."""

    attribution: Literal["PROPERTY_ATTRIBUTABLE", "FOUND_UNATTRIBUTED", "WITHIN_NOISE"]
    """
    How this check relates to the swept property:
    - `PROPERTY_ATTRIBUTABLE`: at least one value failed it significantly more often
    than every other value combined. `worseValues` names them. This is the only case
    in which a value is called worse. - `FOUND_UNATTRIBUTED`: no value stands out,
    but the check failed on at least `foundUnattributedFailureRate`% of counted
    simulations overall. A real issue with the agent on which no value stood out, so
    the run cannot tie it to the property. It does not show the property had no
    effect: a small run may be unable to see one. - `WITHIN_NOISE`: neither. Any
    differences between values are within what chance produces.
    """

    evaluated: int

    failed: int

    failure_rate: Optional[float] = FieldInfo(alias="failureRate")
    """Share of counted simulations across every value that failed the check, 0-100."""

    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    metric_name: str = FieldInfo(alias="metricName")

    worse_values: List[DataSweepAttributionCheckWorseValue] = FieldInfo(alias="worseValues")
    """
    The values significantly worse than the rest, most significant first. Empty
    unless `attribution` is `PROPERTY_ATTRIBUTABLE`.
    """


class DataSweepAttributionNeverSpokeValue(BaseModel):
    """
    A value your agent never spoke on significantly more often than the rest of the
    run.
    """

    adjusted_p_value: float = FieldInfo(alias="adjustedPValue")
    """
    How likely a difference at least this large would be by chance alone, after
    correcting across the values (Benjamini-Hochberg).
    """

    attempted: int
    """Simulations run at this value."""

    key: str
    """
    The arm's identity: the override signature its calls ran with, e.g.
    `BACKGROUND_NOISE=DRIVING;BACKGROUND_NOISE_VOLUME=0.7`. Join on this rather than
    on `value`: a sweep can run one value as several arms (Driving at 70% and at
    100%), and those share a value.
    """

    label: str

    rest_attempted: int = FieldInfo(alias="restAttempted")
    """Simulations run across every other value combined."""

    rest_silent_attempts: int = FieldInfo(alias="restSilentAttempts")
    """Simulations your agent never spoke on across every other value combined."""

    retries: int
    """Retries placed at this value because your agent never spoke."""

    silent_attempts: int = FieldInfo(alias="silentAttempts")
    """Simulations at this value your agent never spoke on, retried or not."""

    value: str


class DataSweepAttributionValue(BaseModel):
    """One value of the swept property."""

    attempted: int
    """
    Simulations run at this value. Simulations that failed on the Roark platform are
    left out, since they say nothing about your agent.
    """

    counted: int
    """
    Simulations that actually tested the property: not invalidated, and graded by at
    least one check. Only these are used in the comparison.
    """

    is_baseline: bool = FieldInfo(alias="isBaseline")
    """Whether this is the baseline the plan named."""

    key: str
    """
    The arm's identity: the override signature its calls ran with, e.g.
    `BACKGROUND_NOISE=DRIVING;BACKGROUND_NOISE_VOLUME=0.7`. Join on this rather than
    on `value`: a sweep can run one value as several arms (Driving at 70% and at
    100%), and those share a value.
    """

    label: str
    """
    The value in words, with what else the arm pinned, e.g. `American` or `Driving
    (70% noise)`.
    """

    retries: int
    """
    Of `attempted`, the retries of simulations your agent never spoke on. Zero
    unless the plan retries silent simulations.
    """

    score: Optional[float]
    """
    The mean of each check's pass rate at this value, 0-100, the same rule as the
    run's `score`. Descriptive only: a lower score alone never makes a value worse.
    Null when nothing counted.
    """

    silent_attempts: int = FieldInfo(alias="silentAttempts")
    """
    Of `attempted`, the simulations your agent never spoke on, whether or not a
    retry followed. They are invalidated, so they are never in `counted`.
    """

    testable: bool
    """
    Whether this value had at least `minArmCalls` counted simulations. A value below
    that is "insufficient data": it is reported with its numbers but never compared
    or ranked, because a rate from one or two calls cannot be told apart from luck.
    """

    value: str
    """The stored value of the swept property, e.g. `US`."""


class DataSweepAttribution(BaseModel):
    """
    For a run that swept a property (accent, background noise, speech pace and so
    on): which check failures the property caused.
    Each value is compared with every other value combined using a one-sided Fisher
    exact test, and every comparison in the run is corrected together with
    Benjamini-Hochberg. A value is only called worse when the difference is
    statistically significant, so a value that happened to fail a few more
    simulations by chance is not reported as a problem. Invalidated simulations and
    simulations that failed on the Roark platform are left out.
    """

    caveats: List[str]
    """Plain sentences on what this run could not see, ready to show to a reader."""

    checks: List[DataSweepAttributionCheck]
    """
    Every check the run was graded on: `PROPERTY_ATTRIBUTABLE` first, then
    `FOUND_UNATTRIBUTED`, then `WITHIN_NOISE`.
    """

    false_discovery_rate: float = FieldInfo(alias="falseDiscoveryRate")
    """The Benjamini-Hochberg false discovery rate the comparisons are held to."""

    found_unattributed_failure_rate: float = FieldInfo(alias="foundUnattributedFailureRate")
    """
    The overall failure rate, 0-100, at which a check with no standout value is
    reported as `FOUND_UNATTRIBUTED`.
    """

    min_arm_calls: int = FieldInfo(alias="minArmCalls")
    """Counted simulations a value needs before it is compared."""

    minimum_detectable_gap: Optional[float] = FieldInfo(alias="minimumDetectableGap")
    """
    Roughly how many percentage points more often a value would need to fail than
    the rest of the run to be flagged at this sample size. Optimistic: it uses
    simulation counts rather than the verdicts on each check and ignores the
    correction, so checks graded on fewer simulations need larger gaps. Large when
    few simulations ran per value: finding no significant difference then means the
    run could not see one, not that none exists.
    """

    never_spoke_values: List[DataSweepAttributionNeverSpokeValue] = FieldInfo(alias="neverSpokeValues")
    """
    The values your agent never spoke on significantly more often than the rest of
    the run, most significant first, tested the same way as `worseValues`. Empty on
    a run with no silent simulations.
    """

    testable_value_count: int = FieldInfo(alias="testableValueCount")
    """How many values had enough counted simulations to be compared."""

    tested_comparison_count: int = FieldInfo(alias="testedComparisonCount")
    """
    How many value and check pairs were actually tested. A value can have enough
    simulations and still go untested (no other value graded that check, or too few
    verdicts on it). When this is 0 no comparison ran, so an empty `worseValues`
    everywhere means nothing was tested, not that no value did worse.
    """

    values: List[DataSweepAttributionValue]
    """Every value of the swept property, baseline first."""


class DataVerdictCheck(BaseModel):
    """
    How one check did. Present for every check the run was judged on, passing or
    not.
    A check is a metric that yields a pass/fail: a threshold (`Silence Duration <=
    2s`) or a yes/no metric you authored. Provider readings such as `Comprehension
    Failure` are observations, not checks: their `true` is whatever the underlying
    field happens to mean, so they carry no passing side and never appear here. Put
    a threshold on one to judge it.
    """

    customer_flows: Optional[List[DataMetricCustomerFlow]] = FieldInfo(alias="customerFlows")
    """
    The flows this check is attached to. It is evaluated only on simulations of
    these flows, and the rest of the run is out of its scope. Null when the check is
    run-wide: attached to the run plan, so every simulation is in scope.
    """

    evaluated_sims: int = FieldInfo(alias="evaluatedSims")

    in_scope_sims: int = FieldInfo(alias="inScopeSims")
    """
    Simulations the check applies to: every counted simulation for a run-wide check,
    those of `customerFlows` otherwise. `evaluatedSims` can be lower: a check
    returns no verdict on a simulation with nothing for it to grade, and that
    simulation is left out of `passRate`.
    """

    inherited: bool
    """
    Whether `minPassRate` is the 80% default (`true`) or a minimum this metric set
    for itself.
    """

    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    min_pass_rate: float = FieldInfo(alias="minPassRate")
    """
    THE BAR it was judged against: the share of the run's simulations it had to
    pass.
    """

    pass_rate: Optional[float] = FieldInfo(alias="passRate")
    """
    This check's own pass rate, 0-100: the share of sims it evaluated that passed
    it. Null when it evaluated nothing.
    """

    passed: bool
    """`passRate >= minPassRate`. True for a check that was not applicable to any call."""

    passed_sims: int = FieldInfo(alias="passedSims")

    metric_name: Optional[str] = FieldInfo(alias="metricName", default=None)

    not_applicable: Optional[bool] = FieldInfo(alias="notApplicable", default=None)
    """
    Present and `true` when every call the check graded was not applicable to it
    (each value has `captureStatus: NOT_APPLICABLE`). It neither passes nor fails
    the run, and `passRate` is null.
    """


class DataVerdictFailureUnionMember0(BaseModel):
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
    """The status the run actually ended in."""

    type: Literal["RUN_NOT_COMPLETED"]


class DataVerdictFailureUnionMember1(BaseModel):
    evaluated_calls: int = FieldInfo(alias="evaluatedCalls")

    expected_calls: int = FieldInfo(alias="expectedCalls")

    type: Literal["INCOMPLETE_COVERAGE"]


class DataVerdictFailureUnionMember2(BaseModel):
    """
    Your agent never spoke on more than `maxShare` percent of the run. Those
    simulations are left out of every check, so the run fails on them whatever the
    checks say.
    """

    max_share: float = FieldInfo(alias="maxShare")
    """
    The largest share of simulations, 0-100, your agent may never speak on while the
    run can pass.
    """

    never_spoke_calls: int = FieldInfo(alias="neverSpokeCalls")
    """
    Test cases your agent never spoke on, judged on each test case’s last attempt: a
    silent simulation a retry later reached your agent on does not count here.
    Neither does one nobody spoke on with an agent built on Roark that waits for the
    caller to speak first.
    """

    total_calls: int = FieldInfo(alias="totalCalls")
    """
    Every test case of the run whose last attempt reached your agent, except the
    ones it was waiting for the caller on.
    """

    type: Literal["AGENT_NEVER_SPOKE"]

    agent_name: Optional[str] = FieldInfo(alias="agentName", default=None)
    """
    The agent as the run tested it. Null when the simulations tested more than one
    agent.
    """

    both_waited_calls: Optional[int] = FieldInfo(alias="bothWaitedCalls", default=None)
    """
    Of `neverSpokeCalls`, the test cases on which the simulated caller was waiting
    for your agent to speak first, so nobody spoke.
    """

    silent_attempts: Optional[int] = FieldInfo(alias="silentAttempts", default=None)
    """
    Every simulation your agent never spoke on, including the ones a retry replaced.
    Above `neverSpokeCalls` only when the plan retries invalidated simulations
    (`maxInvalidatedRetries`).
    """


class DataVerdictFailureUnionMember3(BaseModel):
    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    type: Literal["METRIC_NOT_EVALUATED"]

    metric_name: Optional[str] = FieldInfo(alias="metricName", default=None)
    """The check’s name, for rendering the failure."""


class DataVerdictFailureUnionMember4(BaseModel):
    inherited: bool
    """Whether the missed minimum was the 80% default (`true`) or this metric's own."""

    metric_definition_id: str = FieldInfo(alias="metricDefinitionId")

    min_pass_rate: float = FieldInfo(alias="minPassRate")

    pass_rate: float = FieldInfo(alias="passRate")

    type: Literal["METRIC_BELOW_MIN_PASS_RATE"]

    metric_name: Optional[str] = FieldInfo(alias="metricName", default=None)
    """The check’s name, for rendering the failure."""


class DataVerdict(BaseModel):
    """
    Pass/fail verdict for the run, judged against the success criteria pinned on the
    run plan when the run started.
    """

    checks: List[DataVerdictCheck]
    """
    Every check the run was judged on, with its rate and the minimum it had to
    reach.
    Thresholds and authored yes/no metrics only. See `SimulationRunPlanJobCheck` for
    why a provider reading is not one.
    """

    counted_sims: int = FieldInfo(alias="countedSims")
    """
    Every simulation of the run that counts: the most any check can have in scope.
    Compare a check's `inScopeSims` against it to see how much of the run the check
    covers.
    """

    failures: List[
        Union[
            DataVerdictFailureUnionMember0,
            DataVerdictFailureUnionMember1,
            DataVerdictFailureUnionMember2,
            DataVerdictFailureUnionMember3,
            DataVerdictFailureUnionMember4,
        ]
    ]
    """Every criterion the run missed. Empty when it passed."""

    passed: bool
    """
    Whether every check cleared its own `minPassRate` (and the run completed with
    full coverage). Use this as the CI exit status.
    Never derived from `score`: a run can score 95 and still fail, or score 40 and
    still pass.
    """

    score: Optional[float]
    """
    The run's headline quality number, 0-100: the mean of each check's own pass
    rate.
    Every check weighs the same, however many simulations it evaluated, which is the
    same way `passed` treats them. It is the number the Roark dashboard shows for
    this run.
    REPORTING ONLY, for dashboards and trend lines. Nothing is judged against it.
    Null when nothing was evaluated.
    """


class Data(BaseModel):
    """Everything the run report shows, in one response."""

    attempt_summary: DataAttemptSummary = FieldInfo(alias="attemptSummary")
    """
    The run’s simulations against its test cases. Differs from a plain job count
    only when the run retried invalidated simulations.
    """

    breakdowns: DataBreakdown

    calls: List[DataCall]

    comparison: Optional[DataComparison]
    """Null when there is no earlier run of the plan to compare against."""

    debrief: Optional[DataDebrief]
    """
    The latest debrief. Null when none was generated, e.g. a run with no graded
    calls.
    """

    flow_sequence_runs: List[DataFlowSequenceRun] = FieldInfo(alias="flowSequenceRuns")
    """
    One entry per customer going through a flow sequence in this run, with how each
    check went over its steps. Empty for a run without sequences.
    """

    flow_sequence_summary: DataFlowSequenceSummary = FieldInfo(alias="flowSequenceSummary")
    """
    The run's flow sequence runs by status. `stopped` above zero means steps were
    skipped, which the `verdict` reports only when the plan has checks.
    """

    metrics: List[DataMetric]
    """Checks first, then other metrics."""

    run: DataRun

    summary: DataSummary

    sweep_attribution: Optional[DataSweepAttribution] = FieldInfo(alias="sweepAttribution")
    """
    For a run that swept a property: which values the failures concentrate on. Null
    otherwise.
    """

    verdict: Optional[DataVerdict]
    """Null until the run ends, and for a run with no check to judge."""


class SimulationRunPlanJobGetResultsResponse(BaseModel):
    data: Data
    """Everything the run report shows, in one response."""

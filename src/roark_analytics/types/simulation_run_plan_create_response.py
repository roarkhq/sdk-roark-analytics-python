# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "SimulationRunPlanCreateResponse",
    "Data",
    "DataRunPlan",
    "DataRunPlanAgentEndpoint",
    "DataRunPlanCoreMetric",
    "DataRunPlanFlow",
    "DataRunPlanFlowEdgeCaseUnionMember1",
    "DataRunPlanFlowOverride",
    "DataRunPlanFlowSequence",
    "DataRunPlanFlowSequenceCustomer",
    "DataRunPlanFlowSequenceStep",
    "DataRunPlanFlowSequenceStepEdgeCase",
    "DataRunPlanJob",
    "DataRunPlanMetric",
    "DataRunPlanMetricSetting",
    "DataRunPlanMetricSettingPronunciation",
    "DataRunPlanNotification",
    "DataRunPlanNotificationEmail",
    "DataRunPlanNotificationSlack",
    "DataRunPlanScenario",
]


class DataRunPlanAgentEndpoint(BaseModel):
    id: str


class DataRunPlanCoreMetric(BaseModel):
    id: str
    """Metric definition ID"""

    slug: str
    """Stable metric slug"""


class DataRunPlanFlowSequenceCustomer(BaseModel):
    label: Optional[str]
    """Null shows the persona's name."""

    persona_id: str = FieldInfo(alias="personaId")

    variables: Optional[Dict[str, str]] = None


class DataRunPlanFlowSequenceStepEdgeCase(BaseModel):
    """The edge case this step runs. Null runs the happy path."""

    id: str


class DataRunPlanFlowSequenceStep(BaseModel):
    id: str
    """The customer flow this step runs."""

    edge_case: Optional[DataRunPlanFlowSequenceStepEdgeCase] = FieldInfo(alias="edgeCase")
    """The edge case this step runs. Null runs the happy path."""

    variables: Optional[Dict[str, str]] = None
    """This step's `{{variable}}` values."""


class DataRunPlanFlowSequence(BaseModel):
    id: str

    customers: List[DataRunPlanFlowSequenceCustomer]
    """Empty when the sequence runs as its first step's persona."""

    iteration_count: Optional[int] = FieldInfo(alias="iterationCount")
    """Null follows the plan's `iterationCount`."""

    name: str

    on_step_failure: Literal["STOP", "CONTINUE"] = FieldInfo(alias="onStepFailure")
    """
    `STOP` skips the remaining steps when a step does not complete, `CONTINUE` runs
    them anyway.
    """

    steps: List[DataRunPlanFlowSequenceStep]

    wait_between_steps_seconds: int = FieldInfo(alias="waitBetweenStepsSeconds")
    """Seconds between one step's call ending and the next step dialling."""


class DataRunPlanFlowEdgeCaseUnionMember1(BaseModel):
    id: Optional[str] = None
    """The edge case to run."""

    persona_id: Optional[str] = FieldInfo(alias="personaId", default=None)
    """
    Alias of `personaOverrideId`, accepted for compatibility. Use
    `personaOverrideId` for new integrations. Sending both with different values is
    rejected.
    """

    persona_override_id: Optional[str] = FieldInfo(alias="personaOverrideId", default=None)
    """Run this one as that persona instead of its own."""

    slug: Optional[str] = None
    """
    The edge case to run, by its stable slug, matched within this flow. Use instead
    of `id` for a run you keep in version control: a curated edge case’s id differs
    between deployments and changes outright if it is renamed. Your own edge cases
    have no slug and are named by `id`.
    """

    variables: Optional[Dict[str, str]] = None
    """Values for this one only."""


class DataRunPlanFlowOverride(BaseModel):
    """One persona or environment property, changed for this flow attachment only."""

    property: Literal[
        "ACCENT",
        "AGE",
        "BACKGROUND_NOISE",
        "BACKGROUND_NOISE_VOLUME",
        "BASE_EMOTION",
        "CONFIRMATION_STYLE",
        "GENDER",
        "INTENT_CLARITY",
        "LANGUAGE",
        "INTERRUPTION",
        "LINE_QUALITY",
        "MEMORY_RELIABILITY",
        "RESPONSE_TIMING",
        "SPEECH_CLARITY",
        "SPEECH_PACE",
    ]

    value: str


class DataRunPlanFlow(BaseModel):
    """
    One customer flow attached to a run plan, and which of its ways of running you
    cover.
    Attaching the same flow more than once with different overrides is how you fan
    it out across personas, environments or values.
    """

    id: Optional[str] = None
    """The customer flow to run."""

    edge_cases: Optional[Union[Literal["ALL"], List[DataRunPlanFlowEdgeCaseUnionMember1]]] = FieldInfo(
        alias="edgeCases", default=None
    )
    """
    `"ALL"` runs every edge case the flow has when the run starts, so one added
    later is covered. An array runs only the ones you name, each able to carry its
    own persona override and values.
    """

    environment_override_id: Optional[str] = FieldInfo(alias="environmentOverrideId", default=None)
    """
    Runs everything this attachment resolves in that environment instead of its own:
    one of this project's environments or a Roark preset. Omitted or `null` runs
    each one in its own. Attach the same flow twice with different values to run it
    in both.
    """

    happy_path: Optional[bool] = FieldInfo(alias="happyPath", default=None)
    """Run the flow's happy path. Resolved when the run starts, so it follows the flow."""

    overrides: Optional[List[DataRunPlanFlowOverride]] = None
    """
    Persona and environment properties to change for this attachment only, without
    editing the persona or the environment themselves. Each entry patches the
    per-run snapshot this attachment records, so the flow runs as a caller with that
    accent, or over that background noise, and everything else stays as authored.
    This is how you attach the same flow twice and vary one thing between them,
    which is what a sweep template builds for you. One value per property; a
    property named twice is rejected.
    """

    persona_id: Optional[str] = FieldInfo(alias="personaId", default=None)
    """
    Alias of `personaOverrideId`, accepted for compatibility. Use
    `personaOverrideId` for new integrations. Sending both with different values is
    rejected.
    """

    persona_override_id: Optional[str] = FieldInfo(alias="personaOverrideId", default=None)
    """Runs everything this attachment resolves as that persona instead of its own."""

    slug: Optional[str] = None
    """
    The Roark-curated flow to run, by its stable slug. Use instead of `id` for a run
    you keep in version control: a curated flow’s id differs between deployments,
    its slug does not. Your own flows have no slug and are named by `id`.
    """

    variables: Optional[Dict[str, str]] = None
    """Values for everything it resolves."""


class DataRunPlanMetricSettingPronunciation(BaseModel):
    list_id: str = FieldInfo(alias="listId")
    """
    The pronunciation list to score the agent against: one of yours, or one of
    Roark's.
    """

    strictness: Literal["STRICT", "NORMAL", "LENIENT"]
    """
    How close the spoken pronunciation has to be to one of the list's
    pronunciations: STRICT, NORMAL (the default) or LENIENT.
    """


class DataRunPlanMetricSetting(BaseModel):
    """
    Per-metric settings on a plan. A field the metric does not take is rejected with
    a 400.
    """

    pronunciation: Optional[DataRunPlanMetricSettingPronunciation] = None


class DataRunPlanMetric(BaseModel):
    id: str

    conversation_source: Optional[Literal["SIMULATED", "LIVE"]] = FieldInfo(alias="conversationSource")
    """
    Which side of an enriched run this metric is scored on. `null` means the
    default, SIMULATED.
    """

    min_pass_rate: Optional[float] = FieldInfo(alias="minPassRate")
    """
    THE BAR. The share of the run's simulations (0-100) that must pass this check.
    `null` means the 80% default.
    """

    runs_on_flows: Optional[Literal["SYSTEM", "CUSTOM"]] = FieldInfo(alias="runsOnFlows")
    """
    Which conversations this metric runs on: `CUSTOM` for those of your own flows,
    `SYSTEM` for those of Roark's flows, such as the attack tests. `null` means
    every conversation.
    """

    settings: Optional[DataRunPlanMetricSetting]
    """
    The metric's setting on this plan, such as a pronunciation metric's list. Null
    when it has none.
    """


class DataRunPlanNotificationEmail(BaseModel):
    enabled: bool

    recipients: List[str]


class DataRunPlanNotificationSlack(BaseModel):
    channel_id: str = FieldInfo(alias="channelId")

    channel_name: str = FieldInfo(alias="channelName")


class DataRunPlanNotification(BaseModel):
    """
    Where each run's report announces itself once it is ready. Email off and no
    Slack channels means the plan sends none.
    """

    email: DataRunPlanNotificationEmail

    slack: List[DataRunPlanNotificationSlack]


class DataRunPlanScenario(BaseModel):
    id: str

    variables: Optional[Dict[str, str]] = None
    """
    Template variables for this scenario instance. Absent when no variables are set.
    The same scenario can appear multiple times with different variables.
    """


class DataRunPlan(BaseModel):
    """A simulation run plan defining the test matrix"""

    id: str
    """Unique identifier of the run plan"""

    agent_endpoints: List[DataRunPlanAgentEndpoint] = FieldInfo(alias="agentEndpoints")
    """Agent endpoints included in this run plan"""

    calls_per_second: Optional[float] = FieldInfo(alias="callsPerSecond")
    """
    The most simulations a run starts per second (0.01-10), fractional allowed: 0.2
    starts one every 5 seconds. Omitted or `null` starts them as fast as
    `maxConcurrentJobs` allows. The concurrency limit still applies on top, so a run
    holds the rate only while calls last under `maxConcurrentJobs` /
    `callsPerSecond` seconds. A run reports the rate it achieved as
    `dialRate.achievedCallsPerSecond`. A rate above the project's concurrency limit
    / 30 is refused with 400: that limit could only hold it with calls under 30
    seconds.
    """

    comparison_baseline: Optional[str] = FieldInfo(alias="comparisonBaseline")
    """
    The reference value of `comparisonProperty`, such as `NONE` for
    `BACKGROUND_NOISE`: shown first in the results. Whether a value did
    significantly worse does not depend on it: that is decided against every other
    value combined (see `sweepAttribution`). `null` when no comparison is declared,
    or when the property has no obvious norm and none was chosen.
    """

    comparison_property: Optional[
        Literal[
            "ACCENT",
            "AGE",
            "BACKGROUND_NOISE",
            "BACKGROUND_NOISE_VOLUME",
            "BASE_EMOTION",
            "CONFIRMATION_STYLE",
            "GENDER",
            "INTENT_CLARITY",
            "LANGUAGE",
            "INTERRUPTION",
            "LINE_QUALITY",
            "MEMORY_RELIABILITY",
            "RESPONSE_TIMING",
            "SPEECH_CLARITY",
            "SPEECH_PACE",
        ]
    ] = FieldInfo(alias="comparisonProperty")
    """
    The property of the caller or their surroundings this plan investigates, such as
    `BACKGROUND_NOISE`. The run report compares the arms on it. `null` means the
    report works out for itself which property varies.
    """

    core_metrics: List[DataRunPlanCoreMetric] = FieldInfo(alias="coreMetrics")
    """
    The Core Analysis metrics every run collects on every simulation, on top of
    `metrics`: timing, latency, turn-taking and how the call ended. Read-only: a run
    adds them by itself, and a simulation collects only the ones that apply to it (a
    chat skips the call-only ones). They cost nothing and never decide pass or fail.
    To gate a run on one, add its check to `metrics`, such as
    `agent_responsive_check`.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """When the run plan was created"""

    direction: Literal["INBOUND", "OUTBOUND"]
    """Direction of the simulation (INBOUND or OUTBOUND)"""

    end_call_phrases: List[str] = FieldInfo(alias="endCallPhrases")
    """Phrases that trigger end of call. Empty array means disabled."""

    end_call_reasons: List[str] = FieldInfo(alias="endCallReasons")
    """
    Semantic conditions that trigger end of call. The LLM evaluates the conversation
    against these conditions. Empty array means disabled.
    """

    enrich_with_live_conversation: bool = FieldInfo(alias="enrichWithLiveConversation")
    """Whether this plan merges the customer's own live recording into each simulation."""

    evaluators: List[DataRunPlanAgentEndpoint]
    """Deprecated: Use metrics instead. Evaluators included in this run plan."""

    execution_mode: Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"] = FieldInfo(
        alias="executionMode"
    )
    """Execution mode (PARALLEL or SEQUENTIAL)"""

    flow_sequences: List[DataRunPlanFlowSequence] = FieldInfo(alias="flowSequences")
    """Flow sequences in this run plan, in order. Empty for a plan without any."""

    flows: List[DataRunPlanFlow]
    """Customer flows included in this run plan"""

    include_automatic_metrics: bool = FieldInfo(alias="includeAutomaticMetrics")
    """
    Whether this plan lets a run add metrics by itself off the attached flows (Agent
    Expectations, Keypad Entry), on top of its own list. False means no flow-earned
    metrics: the run collects `metrics` plus the Core Analysis set in `coreMetrics`,
    which every run collects whatever this is set to.
    """

    include_flow_metrics: bool = FieldInfo(alias="includeFlowMetrics")
    """
    Whether this plan also collects each attached flow's own metrics, on top of its
    own list.
    """

    is_autoimprove_suite: bool = FieldInfo(alias="isAutoimproveSuite")
    """
    Whether this plan is an agent's Autoimprove suite: the scenarios and checks
    Roark keeps from the fixes approved on the agent. Roark changes it; PUT and
    DELETE on it return 409 `autoimprove_suite_locked`. You can run it, or copy it
    and change the copy.
    """

    is_config_managed: bool = FieldInfo(alias="isConfigManaged")
    """
    Whether this plan is managed by config as code. A managed plan is reconciled
    from your config: PUT and DELETE on it return 409, and changes belong in the
    config file.
    """

    iteration_count: int = FieldInfo(alias="iterationCount")
    """Number of iterations to run for each test case"""

    max_concurrent_jobs: int = FieldInfo(alias="maxConcurrentJobs")
    """Maximum number of concurrent simulation jobs"""

    max_invalidated_retries: int = FieldInfo(alias="maxInvalidatedRetries")
    """
    How many more times to run a test case when an attempt is invalidated (0-3). 0
    turns retries off. An attempt is invalidated when it cannot be scored: your
    agent never responded, a strict flow went off script at a step that invalidates
    the call, the call ended before a stage its flow requires, or an issue on
    Roark’s side affected it. Failed checks are never retried.
    Each retry is a separate attempt, so a plan retrying N times can place up to N +
    1 calls per test case. A retry is billed like any other attempt, except that
    calls invalidated because nobody spoke, or by an issue on Roark’s side, are
    never charged. A retry after your agent never responded waits
    `noResponseRetryBackoffSeconds`; any other retry starts straight away. Every
    invalidated attempt stays on the run with its own call, and the run settles once
    each test case has a final attempt. A flow sequence step is retried only when
    your agent never responded: the sequence decides a step as soon as its call
    ends.
    """

    max_no_response_retries: int = FieldInfo(alias="maxNoResponseRetries")
    """Deprecated: the same value as `maxInvalidatedRetries`, which replaced it."""

    max_simulation_duration_seconds: int = FieldInfo(alias="maxSimulationDurationSeconds")
    """Maximum duration in seconds for each simulation"""

    metrics: List[DataRunPlanMetric]
    """Metric definitions included in this run plan"""

    name: str
    """Name of the run plan"""

    no_response_retry_backoff_seconds: int = FieldInfo(alias="noResponseRetryBackoffSeconds")
    """
    Seconds the retry of an attempt your agent never responded on waits before it
    dials (30-600). Any other retry starts straight away. Only used when
    `maxInvalidatedRetries` is above 0.
    """

    notifications: DataRunPlanNotification
    """
    Where each run's report announces itself once it is ready. Email off and no
    Slack channels means the plan sends none.
    """

    personas: List[DataRunPlanAgentEndpoint]
    """Personas included in this run plan. Only meaningful alongside `scenarios`."""

    ramp_up_seconds: Optional[int] = FieldInfo(alias="rampUpSeconds")
    """
    Seconds over which the rate climbs linearly from 0 to `callsPerSecond` (0-3600).
    Omitted, `null` or 0 starts at the full rate. Only used with `callsPerSecond`.
    """

    scenarios: List[DataRunPlanScenario]
    """Deprecated: use `flows` instead. Scenarios included in this run plan."""

    silence_timeout_seconds: int = FieldInfo(alias="silenceTimeoutSeconds")
    """Timeout in seconds for silence detection"""

    template: Optional[str]
    """
    The built-in template this plan was created from, as listed by GET
    /v1/simulation/template. `null` for a plan described field by field. Recorded
    once at creation: the plan does not follow later changes to the template.
    """

    test_case_count: int = FieldInfo(alias="testCaseCount")
    """Total number of test cases generated from the plan configuration"""

    updated_at: str = FieldInfo(alias="updatedAt")
    """When the run plan was last updated"""

    description: Optional[str] = None
    """Description of the run plan"""


class DataRunPlanJob(BaseModel):
    """Response when triggering a simulation run plan"""

    created_at: str = FieldInfo(alias="createdAt")
    """When the job was created"""

    simulation_run_plan_id: str = FieldInfo(alias="simulationRunPlanId")
    """ID of the simulation run plan that was executed"""

    simulation_run_plan_job_id: str = FieldInfo(alias="simulationRunPlanJobId")
    """ID of the simulation run plan job that was created"""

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
    """Initial status of the job"""


class Data(BaseModel):
    """Response when creating a run plan, optionally including a triggered job"""

    run_plan: DataRunPlan = FieldInfo(alias="runPlan")
    """A simulation run plan defining the test matrix"""

    run_plan_job: Optional[DataRunPlanJob] = FieldInfo(alias="runPlanJob", default=None)
    """The triggered job, only present if autoRun was true"""


class SimulationRunPlanCreateResponse(BaseModel):
    data: Data
    """Response when creating a run plan, optionally including a triggered job"""

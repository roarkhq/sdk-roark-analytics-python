# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "SimulationRunPlanUpdateParams",
    "AgentEndpoint",
    "ComparisonArm",
    "Flow",
    "FlowEdgeCaseUnionMember1",
    "FlowOverride",
    "FlowSequence",
    "FlowSequenceCustomer",
    "FlowSequenceStep",
    "FlowSequenceStepEdgeCase",
    "Metric",
    "MetricSetting",
    "MetricSettingPronunciation",
    "Notification",
    "NotificationEmail",
    "NotificationSlack",
    "Scenario",
]


class AgentEndpoint(TypedDict, total=False):
    id: Required[str]


class ComparisonArm(TypedDict, total=False):
    """
    One arm of a sweep: the swept value it runs, and what it pins besides that
    value. The OFFICE arm of a BACKGROUND_NOISE sweep playing at 60% while the other
    beds keep their level is `{ "value": "OFFICE", "backgroundNoiseVolume": 0.6 }`.
    The report compares the arms on the swept property only, so each sweep may pin
    just what its experiment calls for: a BACKGROUND_NOISE sweep may pin
    `backgroundNoiseVolume`, and no other sweep pins anything yet. A pin the sweep
    cannot account for is rejected with `400`.
    """

    value: Required[str]
    """The swept value this arm runs, a value of `comparisonProperty`."""

    background_noise_volume: Annotated[float, PropertyInfo(alias="backgroundNoiseVolume")]
    """
    The noise level this arm plays at, 0 to 1. The environment default is 0.1. Only
    a `BACKGROUND_NOISE` sweep may pin it.
    """


class FlowSequenceStepEdgeCase(TypedDict, total=False):
    """The flow's edge case this step runs. Omitted or null runs the flow's happy path."""

    id: str
    """The edge case to run."""

    slug: str
    """
    The Roark-curated edge case to run, by its stable slug, matched within this
    step’s flow.
    """


class FlowSequenceStep(TypedDict, total=False):
    """One step of a flow sequence: one conversation, running one flow."""

    id: str
    """The customer flow this step runs."""

    edge_case: Annotated[Optional[FlowSequenceStepEdgeCase], PropertyInfo(alias="edgeCase")]
    """The flow's edge case this step runs. Omitted or null runs the flow's happy path."""

    slug: str
    """The Roark-curated flow this step runs, by its stable slug. Use instead of `id`."""

    variables: Dict[str, str]
    """
    `{{variable}}` values, by name. A customer's value wins over the step's, both
    win over the plan's, and values given when the run starts win over all of them.
    """


class FlowSequenceCustomer(TypedDict, total=False):
    """
    One simulated customer of a flow sequence. Every step of their run uses this
    persona and these values.
    """

    persona_id: Required[Annotated[str, PropertyInfo(alias="personaId")]]
    """The persona every step of this customer runs as."""

    label: Optional[str]
    """A name for this customer in results. Omitted shows the persona's name."""

    variables: Dict[str, str]
    """
    `{{variable}}` values, by name. A customer's value wins over the step's, both
    win over the plan's, and values given when the run starts win over all of them.
    """


class FlowSequence(TypedDict, total=False):
    """
    Flows one simulated customer goes through in order, one conversation after
    another.
    """

    name: Required[str]
    """Shown on the run and in its results."""

    steps: Required[Iterable[FlowSequenceStep]]
    """
    The flows, in the order they dial (2 to 10). A step dials only after the
    previous step's conversation has ended.
    """

    id: str
    """
    The sequence's id, as a read returns it. Send it on update to keep the
    sequence's identity.
    """

    customers: Iterable[FlowSequenceCustomer]
    """
    Who goes through the sequence. Each customer runs every step of one iteration as
    their persona, from one caller number (a later iteration may use another
    number), with their values, and runs of the same customer never overlap.
    Different customers run in parallel up to the plan's `maxConcurrentJobs`.
    Omitted runs as the first step's persona, one run after another.
    """

    iteration_count: Annotated[Optional[int], PropertyInfo(alias="iterationCount")]
    """Runs per customer, instead of the plan's `iterationCount`."""

    on_step_failure: Annotated[Literal["STOP", "CONTINUE"], PropertyInfo(alias="onStepFailure")]
    """
    What happens when a step does not complete (no answer, busy, a call that hit its
    maximum duration, an `invalidation`, a cancel): `STOP` (default) skips the
    remaining steps, `CONTINUE` runs them anyway. A failed check is not a step that
    did not complete.
    """

    wait_between_steps_seconds: Annotated[int, PropertyInfo(alias="waitBetweenStepsSeconds")]
    """
    Seconds between one step's call ending and the next step dialling (0 to 900,
    default 0). The sequence keeps its concurrency slot meanwhile.
    """


class FlowEdgeCaseUnionMember1(TypedDict, total=False):
    id: str
    """The edge case to run."""

    persona_id: Annotated[Optional[str], PropertyInfo(alias="personaId")]
    """
    Alias of `personaOverrideId`, accepted for compatibility. Use
    `personaOverrideId` for new integrations. Sending both with different values is
    rejected.
    """

    persona_override_id: Annotated[Optional[str], PropertyInfo(alias="personaOverrideId")]
    """Run this one as that persona instead of its own."""

    slug: str
    """
    The edge case to run, by its stable slug, matched within this flow. Use instead
    of `id` for a run you keep in version control: a curated edge case’s id differs
    between deployments and changes outright if it is renamed. Your own edge cases
    have no slug and are named by `id`.
    """

    variables: Dict[str, str]
    """Values for this one only."""


class FlowOverride(TypedDict, total=False):
    """One persona or environment property, changed for this flow attachment only."""

    property: Required[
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
    ]

    value: Required[str]


class Flow(TypedDict, total=False):
    """
    One customer flow attached to a run plan, and which of its ways of running you
    cover.
    Attaching the same flow more than once with different overrides is how you fan
    it out across personas, environments or values.
    """

    id: str
    """The customer flow to run."""

    edge_cases: Annotated[Union[Literal["ALL"], Iterable[FlowEdgeCaseUnionMember1]], PropertyInfo(alias="edgeCases")]
    """
    `"ALL"` runs every edge case the flow has when the run starts, so one added
    later is covered. An array runs only the ones you name, each able to carry its
    own persona override and values.
    """

    environment_override_id: Annotated[Optional[str], PropertyInfo(alias="environmentOverrideId")]
    """
    Runs everything this attachment resolves in that environment instead of its own:
    one of this project's environments or a Roark preset. Omitted or `null` runs
    each one in its own. Attach the same flow twice with different values to run it
    in both.
    """

    happy_path: Annotated[bool, PropertyInfo(alias="happyPath")]
    """Run the flow's happy path. Resolved when the run starts, so it follows the flow."""

    overrides: Iterable[FlowOverride]
    """
    Persona and environment properties to change for this attachment only, without
    editing the persona or the environment themselves. Each entry patches the
    per-run snapshot this attachment records, so the flow runs as a caller with that
    accent, or over that background noise, and everything else stays as authored.
    This is how you attach the same flow twice and vary one thing between them,
    which is what a sweep template builds for you. One value per property; a
    property named twice is rejected.
    """

    persona_id: Annotated[Optional[str], PropertyInfo(alias="personaId")]
    """
    Alias of `personaOverrideId`, accepted for compatibility. Use
    `personaOverrideId` for new integrations. Sending both with different values is
    rejected.
    """

    persona_override_id: Annotated[Optional[str], PropertyInfo(alias="personaOverrideId")]
    """Runs everything this attachment resolves as that persona instead of its own."""

    slug: str
    """
    The Roark-curated flow to run, by its stable slug. Use instead of `id` for a run
    you keep in version control: a curated flow’s id differs between deployments,
    its slug does not. Your own flows have no slug and are named by `id`.
    """

    variables: Dict[str, str]
    """Values for everything it resolves."""


class MetricSettingPronunciation(TypedDict, total=False):
    list_id: Required[Annotated[str, PropertyInfo(alias="listId")]]
    """
    The pronunciation list to score the agent against: one of yours, or one of
    Roark's.
    """

    strictness: Required[Literal["STRICT", "NORMAL", "LENIENT"]]
    """
    How close the spoken pronunciation has to be to one of the list's
    pronunciations: STRICT, NORMAL (the default) or LENIENT.
    """


class MetricSetting(TypedDict, total=False):
    """
    Per-metric settings on a plan. A field the metric does not take is rejected with
    a 400.
    """

    pronunciation: MetricSettingPronunciation


class Metric(TypedDict, total=False):
    id: str
    """Metric definition UUID. Provide either this or `slug`, not both."""

    conversation_source: Annotated[Optional[Literal["SIMULATED", "LIVE"]], PropertyInfo(alias="conversationSource")]
    """
    Which side of an enriched run this metric is scored on. Only meaningful with
    `enrichWithLiveConversation: true`, where a run has both a simulated
    conversation and the customer's own live recording of it.
    Defaults to `SIMULATED`. Use `LIVE` for a metric that must be measured against
    the real recording (audio quality, provider latency) rather than the simulated
    leg. `null` means the same as omitting it, so a plan read back from GET can be
    sent straight to PUT.
    """

    metric_id: Annotated[str, PropertyInfo(alias="metricId")]
    """
    Alias of `slug` accepted for backwards compatibility. Use `slug` for new
    integrations.
    """

    min_pass_rate: Annotated[Optional[float], PropertyInfo(alias="minPassRate")]
    """
    THE BAR, and the only thing that decides pass/fail. The share of the run's
    simulations that must pass this check, 0-100.
    Applied to this check alone and never pooled: silence duration at 40 and word
    count at 80 means the run fails unless 40% of sims clear silence AND 80% clear
    word count. Omit or `null` for the 80% default.
    """

    runs_on_flows: Annotated[Optional[Literal["SYSTEM", "CUSTOM"]], PropertyInfo(alias="runsOnFlows")]
    """
    Which conversations this metric runs on: `CUSTOM` for those of your own flows,
    `SYSTEM` for those of Roark's flows, such as the attack tests. You are charged
    for a metric only on the conversations it runs on.
    `null` runs it on every conversation. When you leave it out, a metric already on
    the plan keeps what it has, a new check runs where its metric does, and any
    other new metric runs on every conversation. A metric that a check reads runs
    wherever the check does.
    """

    settings: Optional[MetricSetting]
    """
    Optional. The metric's setting on this plan. Today only pronunciation metrics
    take one, and they need it: `pronunciation` names the list to score against.
    Null means none, so a plan read back from GET can be sent straight to PUT.
    """

    slug: str
    """
    Stable metric slug (e.g. `customer_satisfaction`). Provide either this or `id`,
    not both.
    """


class NotificationEmail(TypedDict, total=False):
    enabled: Required[bool]
    """Whether each run's report is emailed when it is ready."""

    recipients: SequenceNotStr[str]
    """
    Addresses to email (at most 50), Roark users or not: the email attaches the
    report PDF. Empty emails every member of the project.
    """


class NotificationSlack(TypedDict, total=False):
    channel_id: Required[Annotated[str, PropertyInfo(alias="channelId")]]
    """The Slack channel id"""

    channel_name: Required[Annotated[str, PropertyInfo(alias="channelName")]]
    """The channel name, shown in Roark"""


class Notification(TypedDict, total=False):
    """Where each run's report announces itself once it is ready."""

    email: NotificationEmail

    slack: Iterable[NotificationSlack]
    """
    Channels in the project's connected Slack workspace to post the report to (at
    most 10). Slack must be connected to the project first.
    """


class Scenario(TypedDict, total=False):
    id: Required[str]
    """Scenario ID"""

    variables: Dict[str, str]
    """
    Template variables for this scenario instance. The same scenario can appear
    multiple times with different variables.
    """


class SimulationRunPlanUpdateParams(TypedDict, total=False):
    agent_endpoints: Annotated[Iterable[AgentEndpoint], PropertyInfo(alias="agentEndpoints")]
    """Agent endpoints to include in this run plan"""

    calls_per_second: Annotated[Optional[float], PropertyInfo(alias="callsPerSecond")]
    """
    The most simulations a run starts per second (0.01-10), fractional allowed: 0.2
    starts one every 5 seconds. Omitted or `null` starts them as fast as
    `maxConcurrentJobs` allows. The concurrency limit still applies on top, so a run
    holds the rate only while calls last under `maxConcurrentJobs` /
    `callsPerSecond` seconds. A run reports the rate it achieved as
    `dialRate.achievedCallsPerSecond`. A rate above the project's concurrency limit
    / 30 is refused with 400: that limit could only hold it with calls under 30
    seconds. Send `null` to remove the rate; omit to leave it unchanged.
    """

    comparison_baseline: Annotated[Optional[str], PropertyInfo(alias="comparisonBaseline")]
    """
    The reference value, shown first in the results. See `POST /v1/simulation/plan`.
    A real value cannot be sent on its own: the property it belongs to decides which
    values are legal, and an omitted property means "leave unchanged", which this
    endpoint cannot check a baseline against. Send `comparisonProperty` with it, or
    get a `400`.
    `null` on its own IS allowed, and clears just the baseline while leaving the
    property set. Nothing needs validating when clearing, and a property with no
    baseline is a real state: the report falls back to that property's own norm, and
    `GENDER` has no norm to fall back to.
    """

    comparison_property: Annotated[
        Optional[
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
        ],
        PropertyInfo(alias="comparisonProperty"),
    ]
    """
    The property this plan investigates. Send `null` to clear the comparison; omit
    the field to leave it unchanged. See `POST /v1/simulation/plan`.
    The pair moves together. Sending `comparisonProperty` without
    `comparisonBaseline` keeps the stored baseline when the property is unchanged
    and the baseline is still one of the values being run. Otherwise it becomes the
    new property's norm, or `null` when that norm is not being run either, because a
    baseline is a value of one specific property.
    """

    comparison_values: Annotated[List[Union[str, ComparisonArm]], PropertyInfo(alias="comparisonValues")]
    """
    The arms to run. See `POST /v1/simulation/plan`.
    Omitting it keeps the arms the plan already has, pins included, so an edit that
    only renames the plan never widens a sweep you deliberately narrowed, and never
    multiplies what it costs. Send it with `comparisonProperty` and `flows`, which
    the arms are rebuilt from.
    """

    description: str
    """Description of the run plan"""

    direction: Literal["INBOUND", "OUTBOUND"]
    """Direction of the simulation (INBOUND or OUTBOUND)"""

    end_call_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="endCallPhrases")]
    """Phrases that trigger end of call. Empty array disables the feature."""

    end_call_reasons: Annotated[SequenceNotStr[str], PropertyInfo(alias="endCallReasons")]
    """
    Semantic conditions that trigger end of call. The LLM evaluates the conversation
    against these conditions. Empty array disables the feature.
    """

    enrich_with_live_conversation: Annotated[bool, PropertyInfo(alias="enrichWithLiveConversation")]
    """
    Whether to merge the customer's own live recording into each simulation of this
    plan.
    """

    execution_mode: Annotated[
        Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"], PropertyInfo(alias="executionMode")
    ]
    """Execution mode (PARALLEL or SEQUENTIAL)"""

    flow_sequences: Annotated[Iterable[FlowSequence], PropertyInfo(alias="flowSequences")]
    """
    Replaces the plan's flow sequences. Omit to leave them unchanged; send an empty
    array to remove them all. A sequence sent with the `id` a read returned keeps
    its identity.
    """

    flows: Iterable[Flow]
    """
    Replaces the customer flows attached to this run plan. Omit to leave them
    unchanged; send an empty array to detach them all.
    """

    include_automatic_metrics: Annotated[bool, PropertyInfo(alias="includeAutomaticMetrics")]
    """
    Whether to let the run add metrics by itself off the attached flows. See `POST
    /v1/simulation/plan`.
    """

    include_flow_metrics: Annotated[bool, PropertyInfo(alias="includeFlowMetrics")]
    """
    Whether to also collect each attached flow's own metrics, on top of this plan's
    list.
    """

    is_hidden: Annotated[bool, PropertyInfo(alias="isHidden")]
    """
    Whether this plan is hidden from GET /v1/simulation/plan.
    A run started without `saveAsPlan` creates a hidden plan to carry it. Send `{
    "name": "...", "isHidden": false }` to keep that configuration as a reusable
    plan, which is what the app does when you save a one-off run.
    """

    iteration_count: Annotated[int, PropertyInfo(alias="iterationCount")]
    """Number of iterations to run for each test case (1-10000)"""

    max_concurrent_jobs: Annotated[int, PropertyInfo(alias="maxConcurrentJobs")]
    """Maximum number of concurrent simulation jobs"""

    max_invalidated_retries: Annotated[int, PropertyInfo(alias="maxInvalidatedRetries")]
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

    max_no_response_retries: Annotated[int, PropertyInfo(alias="maxNoResponseRetries")]
    """
    Deprecated: use `maxInvalidatedRetries`, which retries every invalidated
    attempt, not only those your agent never responded on. Still accepted (0-10) and
    read as `maxInvalidatedRetries`, capped at 3; ignored when
    `maxInvalidatedRetries` is given.
    """

    max_simulation_duration_seconds: Annotated[int, PropertyInfo(alias="maxSimulationDurationSeconds")]
    """Maximum duration in seconds for each simulation"""

    metrics: Iterable[Metric]
    """
    Metric definitions to include in this run plan. Reference each by `id` (UUID) or
    `slug`.
    """

    name: str
    """Name of the run plan"""

    no_response_retry_backoff_seconds: Annotated[int, PropertyInfo(alias="noResponseRetryBackoffSeconds")]
    """
    Seconds the retry of an attempt your agent never responded on waits before it
    dials (30-600). Any other retry starts straight away. Only used when
    `maxInvalidatedRetries` is above 0.
    """

    notifications: Optional[Notification]
    """
    Replaces where each run's report is sent, as a whole. `null` turns notifications
    off. Omitted keeps them. A run whose report already went out is not sent again.
    """

    personas: Iterable[AgentEndpoint]
    """Personas to include in this run plan"""

    ramp_up_seconds: Annotated[Optional[int], PropertyInfo(alias="rampUpSeconds")]
    """
    Seconds over which the rate climbs linearly from 0 to `callsPerSecond` (0-3600).
    Omitted, `null` or 0 starts at the full rate. Only used with `callsPerSecond`.
    Send `null` to remove the ramp; omit to leave it unchanged.
    """

    scenarios: Iterable[Scenario]
    """
    Deprecated: use `flows` instead. Replaces the scenarios on this run plan. Omit
    to leave them unchanged; send an empty array to detach them all, which is how a
    scenario-based plan is moved over to flows.
    """

    silence_timeout_seconds: Annotated[int, PropertyInfo(alias="silenceTimeoutSeconds")]
    """Timeout in seconds for silence detection"""

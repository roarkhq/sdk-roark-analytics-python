# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "SimulationRunPlanJobGetByIDResponse",
    "Data",
    "DataAgentVersion",
    "DataAttemptSummary",
    "DataDialRate",
    "DataFlowSequenceRun",
    "DataFlowSequenceRunCustomer",
    "DataFlowSequenceRunStep",
    "DataFlowSequenceSummary",
    "DataPendingRetry",
    "DataSimulationJob",
    "DataSimulationJobAgentEndpoint",
    "DataSimulationJobBackgroundNoise",
    "DataSimulationJobFlowSequence",
    "DataSimulationJobInvalidation",
    "DataSimulationJobPersona",
    "DataSimulationJobScenario",
    "DataSweepAttribution",
    "DataSweepAttributionCheck",
    "DataSweepAttributionCheckWorseValue",
    "DataSweepAttributionNeverSpokeValue",
    "DataSweepAttributionValue",
    "DataVerdict",
    "DataVerdictCheck",
    "DataVerdictCheckCustomerFlow",
    "DataVerdictFailureUnionMember0",
    "DataVerdictFailureUnionMember1",
    "DataVerdictFailureUnionMember2",
    "DataVerdictFailureUnionMember3",
    "DataVerdictFailureUnionMember4",
]


class DataAgentVersion(BaseModel):
    """The version of a Roark-hosted agent a run tested"""

    agent_id: str = FieldInfo(alias="agentId")
    """ID of the agent the run tested"""

    source: Literal["RECORDED", "LIVE_AT_START", "DRAFT"]
    """
    Where the version comes from. `RECORDED`: the version most of the run's
    conversations ran on. `LIVE_AT_START`: the version that was live when the run
    started, used when the conversations recorded none. `DRAFT`: the run tested
    draft settings, not a published version.
    """

    agent_version_id: Optional[str] = FieldInfo(alias="agentVersionId", default=None)
    """ID of the agent version. Null when the run tested draft settings."""

    version_number: Optional[int] = FieldInfo(alias="versionNumber", default=None)
    """
    Version number, as shown in the app ("v6"). Null when the run tested draft
    settings.
    """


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
    """One customer going through one flow sequence."""

    id: str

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


class DataPendingRetry(BaseModel):
    """
    A retry of an invalidated simulation, waiting to dial. One whose agent never
    spoke waits out the plan’s `noResponseRetryBackoffSeconds` first.
    """

    attempt_number: int = FieldInfo(alias="attemptNumber")
    """Its place among its test case’s attempts, 2 for the first retry."""

    max_attempts: int = FieldInfo(alias="maxAttempts")
    """
    The most attempts a test case can get on this run: the plan’s
    `maxInvalidatedRetries` plus 1.
    """

    scheduled_at: Optional[str] = FieldInfo(alias="scheduledAt")
    """
    When the retry dials, ISO 8601. It may wait longer behind the run’s concurrency
    limit.
    """

    simulation_job_id: str = FieldInfo(alias="simulationJobId")
    """The scheduled retry."""


class DataSimulationJobAgentEndpoint(BaseModel):
    """Agent endpoint used in a simulation"""

    id: str
    """Agent endpoint ID"""

    name: str
    """Agent endpoint name"""

    phone_number: Optional[str] = FieldInfo(alias="phoneNumber")
    """Agent endpoint phone number"""

    type: Literal[
        "PHONE",
        "WEBSOCKET",
        "LIVEKIT",
        "SMALL_WEBRTC",
        "ELEVENLABS_WS",
        "KORE",
        "GOOGLE_CES",
        "DAILY",
        "ROARK_WEBRTC",
        "ROARK_DEVICE",
    ]
    """Agent endpoint type"""


class DataSimulationJobBackgroundNoise(BaseModel):
    """
    The background noise the call actually ran with. `persona.backgroundNoise` is
    only what the persona was set to; a flow’s environment overrides it, and on a
    background-noise sweep every arm’s persona says NONE while the arms differ here.
    Filter by arm on this field.
    """

    background_noise: Literal[
        "NONE",
        "AIRPORT",
        "CHILDREN_PLAYING",
        "CITY",
        "COFFEE_SHOP",
        "CONSTRUCTION",
        "CRYING_BABY",
        "DRIVING",
        "LIBRARY",
        "OFFICE",
        "THUNDERSTORM",
        "TRAIN",
    ] = FieldInfo(alias="backgroundNoise")
    """
    The noise bed the simulated caller was placed with. NONE when the call ran in
    silence.
    """

    background_noise_volume: float = FieldInfo(alias="backgroundNoiseVolume")
    """Linear gain (0..1) the bed played at. 1 is as loud as the caller’s voice."""

    source: Literal["ENVIRONMENT", "PERSONA"]
    """
    `ENVIRONMENT` when the flow’s environment decided the bed (a sweep arm, or an
    environment with noise), `PERSONA` when the persona’s own setting did.
    """


class DataSimulationJobFlowSequence(BaseModel):
    """Where this job sits in a flow sequence. Null for a job outside one."""

    flow_sequence_run_id: str = FieldInfo(alias="flowSequenceRunId")

    skipped: bool
    """
    The step was skipped because an earlier step did not complete. Its status is
    CANCELLED and it placed no call.
    """

    step: int


class DataSimulationJobInvalidation(BaseModel):
    """
    Present when the simulation was invalidated: its result does not count. `reason`
    says why. It keeps its transcript and recording, but nothing scores it and it is
    left out of every run total.
    """

    invalidated_at: str = FieldInfo(alias="invalidatedAt")
    """When the simulation was invalidated."""

    reason: Literal[
        "SCRIPT_DIVERGED",
        "REQUIRED_STEP_NOT_REACHED",
        "REQUIRED_STAGE_INCOMPLETE",
        "CALLER_NEVER_TOOK_OVER",
        "AGENT_NEVER_SPOKE",
        "ROARK_ISSUE",
    ]
    """
    Why the simulation was invalidated. `SCRIPT_DIVERGED`: a strict flow went off
    script at a step whose off-script policy is HANG_UP_INVALIDATE.
    `REQUIRED_STAGE_INCOMPLETE`: the call ended before it got through a stage its
    flow requires. `AGENT_NEVER_SPOKE`: your agent answered and never said a word
    (it hung up within seconds, or the line stayed silent until the simulated caller
    gave up), so there was nothing to grade. It also covers a simulation nobody
    spoke on because both sides waited for the other: `detail` then says so.
    `ROARK_ISSUE`: something on Roark’s side (our simulated caller, its speech
    recognition or our platform) affected the call. Not counted against your agent.
    Not charged on current billing plans. `CALLER_NEVER_TOOK_OVER`: the flow’s
    opening persona never handed the phone to the persona under test, an issue on
    Roark’s side. Not charged on current billing plans.
    """

    detail: Optional[str] = None
    """One sentence: where the script was left and what your agent did instead."""


class DataSimulationJobPersona(BaseModel):
    id: str
    """Unique identifier of the persona"""

    accent: Literal[
        "US",
        "US_X_SOUTH",
        "GB",
        "ES",
        "DE",
        "IN",
        "FR",
        "NL",
        "SA",
        "GR",
        "AU",
        "IT",
        "ID",
        "TH",
        "JP",
        "NZ",
        "PH",
        "SG",
        "MY",
        "HK",
        "TR",
        "PT",
        "IL",
        "VN",
    ]
    """
    Accent of the persona, defined using ISO 3166-1 alpha-2 country codes with
    optional variants
    """

    age: Literal["CHILD", "TEENAGER", "ADULT", "ELDERLY"]
    """
    How old the caller sounds and behaves. Only ages the persona's accent has a
    voice for are accepted; defaults to ADULT, which every accent supports.
    """

    background_noise: Literal[
        "NONE",
        "AIRPORT",
        "CHILDREN_PLAYING",
        "CITY",
        "COFFEE_SHOP",
        "CONSTRUCTION",
        "CRYING_BABY",
        "DRIVING",
        "LIBRARY",
        "OFFICE",
        "THUNDERSTORM",
        "TRAIN",
    ] = FieldInfo(alias="backgroundNoise")
    """Background noise setting"""

    base_emotion: Literal[
        "NEUTRAL", "CHEERFUL", "CONFUSED", "FRUSTRATED", "SKEPTICAL", "RUSHED", "DISTRACTED", "ANGRY", "ANXIOUS", "SAD"
    ] = FieldInfo(alias="baseEmotion")
    """Base emotional state of the persona"""

    confirmation_style: Literal["EXPLICIT", "VAGUE"] = FieldInfo(alias="confirmationStyle")
    """How the persona confirms information"""

    created_at: str = FieldInfo(alias="createdAt")
    """Creation timestamp"""

    gender: Literal["MALE", "FEMALE"]
    """Gender of the persona"""

    has_disfluencies: bool = FieldInfo(alias="hasDisfluencies")
    """
    Whether the persona uses filler words like "um" and "uh"
    """

    idle_message_max_spoken_count: int = FieldInfo(alias="idleMessageMaxSpokenCount")
    """Maximum number of idle messages the persona will send before giving up"""

    idle_message_reset_count_on_user_speech_enabled: bool = FieldInfo(alias="idleMessageResetCountOnUserSpeechEnabled")
    """Whether the idle message counter resets when the agent speaks"""

    idle_messages: Optional[List[str]] = FieldInfo(alias="idleMessages")
    """
    Messages the persona will say when the agent goes silent during a call. null =
    "Automatic": language-appropriate defaults are used at call time.
    """

    idle_timeout_seconds: int = FieldInfo(alias="idleTimeoutSeconds")
    """Seconds of silence before the persona sends an idle message"""

    intent_clarity: Literal["CLEAR", "INDIRECT", "VAGUE"] = FieldInfo(alias="intentClarity")
    """How clearly the persona expresses their intentions"""

    interruption: Literal["OFF", "BACKCHANNEL", "OCCASIONAL", "HEAVY"]
    """
    How much the persona talks over the agent while it is still speaking. OFF waits
    its turn. BACKCHANNEL makes listening noises ("mm-hm") over the agent without
    taking the floor, which tests whether the agent wrongly stops for them.
    OCCASIONAL also cuts in where a caller like this plausibly would, and HEAVY does
    so readily, though never on every turn. The moments are chosen from what the
    agent is saying, such as reading back a number or starting a long explanation,
    not on a timer. A customer flow can also say exactly when to cut in, which
    applies at any level.
    """

    language: Literal[
        "EN",
        "ES",
        "DE",
        "HI",
        "FR",
        "NL",
        "AR",
        "EL",
        "IT",
        "ID",
        "TH",
        "JA",
        "TL",
        "MS",
        "ZH",
        "TR",
        "PT",
        "HE",
        "GU",
        "MR",
        "TA",
        "TE",
        "VI",
    ]
    """Primary language ISO 639-1 code for the persona"""

    memory_reliability: Literal["HIGH", "LOW"] = FieldInfo(alias="memoryReliability")
    """How reliable the persona's memory is"""

    name: str
    """The name the agent will identify as during conversations"""

    properties: Dict[str, object]
    """Additional custom properties about the persona"""

    response_timing: Literal["RELAXED", "NORMAL", "QUICK", "BARGE_IN"] = FieldInfo(alias="responseTiming")
    """
    Deprecated and inert: it no longer affects the call. It set how long the persona
    waited once the agent stopped talking, and measured across production
    simulations it moved the reply gap by less than the noise floor, because model
    and speech latency dominate it. Every persona now uses one voice-activity
    profile. Use `interruption` for a caller who talks over the agent. Still
    accepted and stored so existing clients keep working. BARGE_IN is stored as
    `responseTiming: QUICK` with `interruption: OCCASIONAL`.
    """

    speech_clarity: Literal["CLEAR", "VAGUE", "RAMBLING"] = FieldInfo(alias="speechClarity")
    """Speech clarity of the persona"""

    speech_pace: Literal["SUPER_SLOW", "SLOW", "NORMAL", "FAST", "SUPER_FAST"] = FieldInfo(alias="speechPace")
    """Speech pace of the persona"""

    understood_languages: List[
        Literal[
            "EN",
            "ES",
            "DE",
            "HI",
            "FR",
            "NL",
            "AR",
            "EL",
            "IT",
            "ID",
            "TH",
            "JA",
            "TL",
            "MS",
            "ZH",
            "TR",
            "PT",
            "HE",
            "GU",
            "MR",
            "TA",
            "TE",
            "VI",
        ]
    ] = FieldInfo(alias="understoodLanguages")
    """
    Languages the persona can understand. Multilingual combinations are limited by
    multilingual speech recognition support.
    """

    updated_at: str = FieldInfo(alias="updatedAt")
    """Last update timestamp"""

    backstory_prompt: Optional[str] = FieldInfo(alias="backstoryPrompt", default=None)
    """Background story and behavioral patterns for the persona"""

    description: Optional[str] = None
    """Human-readable description of the persona"""

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)
    """
    Label shown in place of the name across the dashboard (e.g. a short descriptor
    like "Irate Escalator"). The persona still identifies as `name` on calls. Omit
    or set null to display the name itself.
    """

    phone_number: Optional[str] = FieldInfo(alias="phoneNumber", default=None)
    """
    The E.164 number every call with this persona uses, when Roark has pinned one
    for your project. Present only when set; read-only.
    """

    secondary_language: Optional[Literal["EN"]] = FieldInfo(alias="secondaryLanguage", default=None)
    """Secondary language ISO 639-1 code for code-switching (e.g., Hinglish, Spanglish)"""


class DataSimulationJobScenario(BaseModel):
    """Scenario used in a simulation"""

    id: str
    """Scenario ID"""

    description: Optional[str] = None
    """Scenario description"""


class DataSimulationJob(BaseModel):
    agent_endpoint: DataSimulationJobAgentEndpoint = FieldInfo(alias="agentEndpoint")
    """Agent endpoint used in a simulation"""

    attempt_number: int = FieldInfo(alias="attemptNumber")
    """
    This simulation’s place among its test case’s attempts: 1 for the first, 2 for
    the first retry. Above 1 only when an earlier attempt was retried: your agent
    never spoke on it, or it was invalidated for an issue on Roark’s side.
    """

    background_noise: DataSimulationJobBackgroundNoise = FieldInfo(alias="backgroundNoise")
    """
    The background noise the call actually ran with. `persona.backgroundNoise` is
    only what the persona was set to; a flow’s environment overrides it, and on a
    background-noise sweep every arm’s persona says NONE while the arms differ here.
    Filter by arm on this field.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """When the simulation job was created"""

    flow_sequence: Optional[DataSimulationJobFlowSequence] = FieldInfo(alias="flowSequence")
    """Where this job sits in a flow sequence. Null for a job outside one."""

    invalidation: Optional[DataSimulationJobInvalidation]
    """
    Present when the simulation was invalidated, so its result does not count
    (`reason` says why); null otherwise.
    """

    persona: DataSimulationJobPersona

    processing_status: Literal[
        "PENDING",
        "RESERVING_CAPACITY",
        "CONNECTING",
        "WAITING_FOR_OUTBOUND_CALL",
        "SIMULATING",
        "ENDING",
        "ANALYZING",
        "WAITING_FOR_LIVE_CONVERSATION",
        "EVALUATING",
        "COLLECTING_METRICS",
        "COMPLETED",
    ] = FieldInfo(alias="processingStatus")
    """Processing status. PENDING until the job starts connecting."""

    retry_of_simulation_job_id: Optional[str] = FieldInfo(alias="retryOfSimulationJobId")
    """
    The simulation this one retries: one your agent never spoke on, or one
    invalidated for an issue on Roark’s side. Null on a test case’s first attempt.
    """

    scenario: DataSimulationJobScenario
    """Scenario used in a simulation"""

    scheduled_at: Optional[str] = FieldInfo(alias="scheduledAt")
    """When a `RETRY_SCHEDULED` retry dials, ISO 8601. Null on a first attempt."""

    simulation_job_id: str = FieldInfo(alias="simulationJobId")
    """Simulation job ID"""

    status: Literal[
        "PENDING",
        "QUEUED",
        "PROCESSING",
        "COMPLETED",
        "FAILED",
        "TIMED_OUT",
        "CANCELLED",
        "CANCELLING",
        "RETRY_SCHEDULED",
    ]
    """
    Job status. `RETRY_SCHEDULED` is the retry of an invalidated simulation, waiting
    to dial (for the plan’s `noResponseRetryBackoffSeconds` when your agent never
    spoke on the simulation it retries).
    """

    call_id: Optional[str] = FieldInfo(alias="callId", default=None)
    """
    ID of the call created for this simulation job. Null if the call has not been
    created yet.
    """

    completed_at: Optional[str] = FieldInfo(alias="completedAt", default=None)
    """When the simulation job completed"""

    roark_phone_number: Optional[str] = FieldInfo(alias="roarkPhoneNumber", default=None)
    """
    Phone number provisioned by Roark for this simulation job in E.164 format. Null
    if the simulation job is queued and has not been assigned a phone number yet.
    """

    started_at: Optional[str] = FieldInfo(alias="startedAt", default=None)
    """When the simulation job started"""


class DataDialRate(BaseModel):
    """A paced run: the dial rate it was started with, and the rate it achieved."""

    achieved_calls_per_second: Optional[float] = FieldInfo(alias="achievedCallsPerSecond")
    """
    Simulations started per second after the ramp, from the first start past it to
    the last. Below the target when concurrency or phone capacity held the run back.
    `null` until two have started.
    """

    ramp_up_seconds: Optional[int] = FieldInfo(alias="rampUpSeconds")
    """
    The ramp up to that rate, in seconds. `null` when the run started at the full
    rate.
    """

    target_calls_per_second: float = FieldInfo(alias="targetCallsPerSecond")
    """The `callsPerSecond` the plan asked for when this run started."""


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


class DataVerdictCheckCustomerFlow(BaseModel):
    """A flow one of the run's metrics is attached to."""

    id: str
    """The flow."""

    name: Optional[str]
    """The flow as the run ran it. Null when no simulation of the run ran the flow."""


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

    customer_flows: Optional[List[DataVerdictCheckCustomerFlow]] = FieldInfo(alias="customerFlows")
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
    """Simulation run plan job with all associated simulation jobs"""

    agent_versions: List[DataAgentVersion] = FieldInfo(alias="agentVersions")
    """
    The version of each Roark-hosted agent the run tested, one entry per agent.
    Empty for agents hosted elsewhere, which Roark does not version.
    """

    attempt_summary: DataAttemptSummary = FieldInfo(alias="attemptSummary")
    """
    The run’s simulations against its test cases. Differs from a plain job count
    only when the run retried invalidated simulations.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """When the job was created"""

    flow_sequence_runs: List[DataFlowSequenceRun] = FieldInfo(alias="flowSequenceRuns")
    """
    One entry per customer going through a flow sequence in this run. Empty for a
    run without sequences.
    """

    flow_sequence_summary: DataFlowSequenceSummary = FieldInfo(alias="flowSequenceSummary")
    """
    The run's flow sequence runs by status. `stopped` above zero means steps were
    skipped, which the `verdict` reports only when the plan has checks.
    """

    pending_retries: List[DataPendingRetry] = FieldInfo(alias="pendingRetries")
    """
    Retries waiting out their backoff, soonest first. While this is not empty the
    run is waiting, not stuck: it settles only once every test case has a final
    attempt. Empty when nothing is scheduled.
    """

    simulation_jobs: List[DataSimulationJob] = FieldInfo(alias="simulationJobs")
    """
    List of simulation jobs (calls) in this run plan job, every attempt included: an
    attempt a retry replaced stays listed.
    """

    simulation_run_plan_id: str = FieldInfo(alias="simulationRunPlanId")
    """ID of the simulation run plan"""

    simulation_run_plan_job_id: str = FieldInfo(alias="simulationRunPlanJobId")
    """ID of the simulation run plan job"""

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
    """Job status"""

    dial_rate: Optional[DataDialRate] = FieldInfo(alias="dialRate", default=None)
    """
    The dial rate this run was paced at, and the rate it achieved. `null` for a run
    started without one.
    """

    ended_at: Optional[str] = FieldInfo(alias="endedAt", default=None)
    """When the job ended"""

    started_at: Optional[str] = FieldInfo(alias="startedAt", default=None)
    """When the job started"""

    sweep_attribution: Optional[DataSweepAttribution] = FieldInfo(alias="sweepAttribution", default=None)
    """
    For a run that swept a property: which check failures the property caused, which
    were not specific to it, and which values had too few simulations to compare.
    Null for a run that swept nothing, and until the run has ended.
    """

    verdict: Optional[DataVerdict] = None
    """
    Pass/fail verdict for this run. Null when the plan carried no pass/fail metric
    to judge, so an absent verdict means "nothing to judge", never a pass.
    """


class SimulationRunPlanJobGetByIDResponse(BaseModel):
    data: Data
    """Simulation run plan job with all associated simulation jobs"""

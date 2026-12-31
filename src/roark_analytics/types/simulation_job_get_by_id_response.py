# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "SimulationJobGetByIDResponse",
    "Data",
    "DataAgentEndpoint",
    "DataBackgroundNoise",
    "DataEnrichment",
    "DataFlowSequence",
    "DataInvalidation",
    "DataPersona",
    "DataRunPlan",
    "DataScenario",
]


class DataAgentEndpoint(BaseModel):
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


class DataBackgroundNoise(BaseModel):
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


class DataEnrichment(BaseModel):
    """
    What happened to this run's live-conversation enrichment, and what scoring fell
    back to when none arrived.
    """

    outcome: Literal["NOT_REQUESTED", "WAITING", "MERGED", "TIMED_OUT", "SKIPPED", "UNKNOWN"]
    """
    How the wait for the live conversation resolved. `WAITING` means the run is
    holding open for it right now. `MERGED` means it arrived and live-sourced
    metrics were scored against it. `TIMED_OUT` and `SKIPPED` both mean it never
    arrived, so scoring fell back to the simulated side: read
    `metricsScoredOnSimulationInstead` and `metricsNotCollected` for what that cost.
    `UNKNOWN` is a run that finished before Roark started recording this.
    """

    requested: bool
    """
    Whether the run plan asked for the customer's live conversation to be merged
    into this run.
    """

    metrics_not_collected: Optional[int] = FieldInfo(alias="metricsNotCollected", default=None)
    """
    Metrics that only support the live side and so were not scored at all. Null on
    runs that predate this recording.
    """

    metrics_scored_on_simulation_instead: Optional[int] = FieldInfo(
        alias="metricsScoredOnSimulationInstead", default=None
    )
    """
    Metrics that asked for the live side and were scored against the simulated side
    because no live conversation arrived. Null on runs that predate this recording.
    """

    wait_ended_at: Optional[str] = FieldInfo(alias="waitEndedAt", default=None)
    """
    When the wait ended, however it ended. Null if it never waited or is still
    waiting.
    """

    wait_started_at: Optional[str] = FieldInfo(alias="waitStartedAt", default=None)
    """
    When the run began holding open for the live conversation. Null if it never
    waited.
    """


class DataFlowSequence(BaseModel):
    """Where this job sits in a flow sequence. Null for a job outside one."""

    flow_sequence_run_id: str = FieldInfo(alias="flowSequenceRunId")

    skipped: bool
    """
    The step was skipped because an earlier step did not complete. Its status is
    CANCELLED and it placed no call.
    """

    step: int


class DataInvalidation(BaseModel):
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


class DataPersona(BaseModel):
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


class DataRunPlan(BaseModel):
    id: str
    """Run plan ID"""

    name: str
    """Run plan name"""

    variables: Dict[str, str]
    """
    Run-plan-level variables resolved for this job, keyed by variable name. Values
    are stringified by their declared type.
    """


class DataScenario(BaseModel):
    """Scenario used in a simulation"""

    id: str
    """Scenario ID"""

    description: Optional[str] = None
    """Scenario description"""


class Data(BaseModel):
    """Simulation job with related entities"""

    agent_endpoint: DataAgentEndpoint = FieldInfo(alias="agentEndpoint")
    """Agent endpoint used in a simulation"""

    attempt_number: int = FieldInfo(alias="attemptNumber")
    """
    This simulation’s place among its test case’s attempts: 1 for the first, 2 for
    the first retry. Above 1 only when an earlier attempt was retried: your agent
    never spoke on it, or it was invalidated for an issue on Roark’s side.
    """

    background_noise: DataBackgroundNoise = FieldInfo(alias="backgroundNoise")
    """
    The background noise the call actually ran with. `persona.backgroundNoise` is
    only what the persona was set to; a flow’s environment overrides it, and on a
    background-noise sweep every arm’s persona says NONE while the arms differ here.
    Filter by arm on this field.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """When the job was created"""

    enrichment: DataEnrichment
    """
    What happened to this run's live-conversation enrichment, and what scoring fell
    back to when none arrived.
    """

    failure_message: Optional[str] = FieldInfo(alias="failureMessage")
    """
    Why a FAILED job failed, in a sentence, when there is one: what to change when
    the test was refused before it started because a tool cannot be mocked, or what
    your endpoint answered when it refused to set up the call. Null for every other
    failure and for a job that did not fail.
    """

    failure_owner: Optional[Literal["ROARK", "AGENT"]] = FieldInfo(alias="failureOwner")
    """
    Who a FAILED or TIMED_OUT job failed because of. Null when the job did not fail,
    and on a FAILED job when the test was refused before it started: a tool of your
    agent is set to be mocked in tests and cannot be. `AGENT`: your agent under test
    did not answer, was busy, declined, hung up or went silent, or your endpoint
    that sets up the call (the outbound dial request, or the one that creates a
    LiveKit room) refused. This is a real result. `ROARK`: the simulation itself
    failed on the Roark platform (pipeline, capacity or analysis). It says nothing
    about your agent, and the run report leaves these jobs out of every count.
    """

    flow_sequence: Optional[DataFlowSequence] = FieldInfo(alias="flowSequence")
    """Where this job sits in a flow sequence. Null for a job outside one."""

    invalidation: Optional[DataInvalidation]
    """Null while the result counts. See SimulationJobInvalidation."""

    persona: DataPersona

    processing_status: str = FieldInfo(alias="processingStatus")
    """Processing status"""

    queue_position: Optional[int] = FieldInfo(alias="queuePosition")
    """
    This simulation's 1-based place in its run's queue, in the order the queue
    releases simulations. Null unless the status is QUEUED.
    """

    retry_of_simulation_job_id: Optional[str] = FieldInfo(alias="retryOfSimulationJobId")
    """
    The simulation this one retries: one your agent never spoke on, or one
    invalidated for an issue on Roark’s side. Null on a test case’s first attempt.
    """

    run_plan: DataRunPlan = FieldInfo(alias="runPlan")

    scenario: DataScenario
    """Scenario used in a simulation"""

    scheduled_at: Optional[str] = FieldInfo(alias="scheduledAt")
    """When a `RETRY_SCHEDULED` retry dials, ISO 8601. Null on a first attempt."""

    simulation_job_id: str = FieldInfo(alias="simulationJobId")
    """Simulation job ID"""

    status: str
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
    """When the job completed"""

    roark_phone_number: Optional[str] = FieldInfo(alias="roarkPhoneNumber", default=None)
    """
    Phone number provisioned by Roark for this simulation job in E.164 format. Null
    if the simulation job is queued and has not been assigned a phone number yet.
    """

    started_at: Optional[str] = FieldInfo(alias="startedAt", default=None)
    """When the job started"""


class SimulationJobGetByIDResponse(BaseModel):
    data: Data
    """Simulation job with related entities"""

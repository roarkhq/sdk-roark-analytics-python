# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "AgentCreateResponse",
    "Data",
    "DataAutoimprove",
    "DataLiveVersion",
    "DataSetup",
    "DataSetupMetric",
    "DataSetupTest",
]


class DataAutoimprove(BaseModel):
    """What Roarky may change on the agent, and how far it takes a fix by itself."""

    autopilot: Literal["FIX_AND_GO_LIVE", "PREPARE", "OFF"]
    """
    What Roarky does by itself when it finds a serious issue with the agent.
    FIX_AND_GO_LIVE: Roarky starts fixes on serious issues by itself and puts a
    small prompt change live, tested first unless autopilotGoLive says otherwise;
    PREPARE: Roarky starts, writes and tests fixes by itself, and each waits for
    someone to apply it; OFF: no fix starts by itself, and starting one yourself
    still works. Only small prompt changes to an agent built on Roark, and not
    managed in config, ever go live by themselves. Read: what applies to the agent,
    its own setting or else its project's default.
    """

    autopilot_go_live: Optional[Literal["TEST_THEN_DEPLOY", "DEPLOY_THEN_TEST", "DEPLOY_SKIP_TESTS"]] = FieldInfo(
        alias="autopilotGoLive"
    )
    """
    How a fix that Roarky starts by itself on the agent goes live, while autopilot
    is FIX_AND_GO_LIVE. TEST_THEN_DEPLOY: the fix is tested, and goes live by itself
    when it passes; DEPLOY_THEN_TEST: the fix goes live as soon as it is written and
    is tested on the live agent, and Roarky rolls it back if the test fails;
    DEPLOY_SKIP_TESTS: the fix goes live as soon as it is written, with no test of
    its own and no test conversations used. It covers small prompt changes; any
    other fix is tested and waits for someone to apply it. With any other autopilot
    the choice is kept and changes nothing. `goLive` is the same choice for the
    fixes a person starts. Null while nobody has chosen: the fix is tested first, as
    with TEST_THEN_DEPLOY.
    """

    go_live: Optional[Literal["TEST_THEN_DEPLOY", "DEPLOY_THEN_TEST", "DEPLOY_SKIP_TESTS"]] = FieldInfo(alias="goLive")
    """
    How a fix that a person starts on the agent goes live. TEST_THEN_DEPLOY: the fix
    is tested, and goes live by itself when it passes; DEPLOY_THEN_TEST: the fix
    goes live as soon as it is written and is tested on the live agent, and Roarky
    rolls it back if the test fails; DEPLOY_SKIP_TESTS: the fix goes live as soon as
    it is written, with no test of its own and no test conversations used. It covers
    small prompt changes to an agent built on Roark and not managed in config; any
    other fix waits for someone to apply it. A fix started with an API key always
    waits. Null while nobody has chosen: the fix waits for someone to apply it.
    """

    locked: List[
        Literal[
            "PROMPT",
            "CALL_SETTINGS",
            "TRANSCRIBER",
            "LLM_MODEL",
            "VOICE",
            "LANGUAGE",
            "TURN_TAKING",
            "SUB_AGENTS",
            "TOOLS",
            "OTHER",
        ]
    ]
    """
    The parts of the agent that only you change. Roarky leaves them alone when it
    improves the agent by itself, and still changes them when a person asks it to.
    Every other part Roarky may change. PROMPT: the instructions the agent and its
    sub-agents follow; CALL_SETTINGS: how a conversation starts and ends: the first
    message, end phrases and timeouts; TRANSCRIBER: the transcriber that hears the
    caller, with its key terms; LLM_MODEL: the language model, with its temperature
    and token limit; VOICE: the voice the agent speaks in, with its speed and
    stability; LANGUAGE: the language the agent listens and speaks in; TURN_TAKING:
    when the agent replies and whether callers can interrupt; SUB_AGENTS: the
    sub-agents the agent hands a conversation to, and when; TOOLS: the tools the
    agent can use during a conversation; OTHER: any other setting of an agent Roark
    connects to. Read: the agent's own setting, else the project's default. Empty
    when Roarky may change everything, the default.
    """


class DataLiveVersion(BaseModel):
    """The version the agent runs. Null for an agent Roark does not host."""

    id: str
    """The version"""

    published_at: str = FieldInfo(alias="publishedAt")
    """When it went live, in ISO 8601 format"""

    version_number: int = FieldInfo(alias="versionNumber")
    """1 for the first version published, then 2 and up"""


class DataSetupMetric(BaseModel):
    """
    The metric policy that `setUpMetrics` created. Null when it was not asked for,
    when the project already had one, or when it could not be created.
    """

    metric_policy_id: str = FieldInfo(alias="metricPolicyId")
    """
    The metric policy that runs the starter metrics on live calls. Change or delete
    it like any other.
    """


class DataSetupTest(BaseModel):
    """
    The test setup that `setUpTests` started. Null when it was not asked for, or
    could not be started: request one with `POST
    /v1/simulation/generations/resources`.
    """

    generation_id: str = FieldInfo(alias="generationId")
    """Follow it with `GET /v1/simulation/generations/resources/{generationId}`"""

    status: Literal["PENDING", "RUNNING", "NEEDS_INPUT", "COMPLETED", "FAILED", "CANCELLED"]
    """Where it stands"""


class DataSetup(BaseModel):
    """What creating the agent started."""

    metrics: Optional[DataSetupMetric]
    """
    The metric policy that `setUpMetrics` created. Null when it was not asked for,
    when the project already had one, or when it could not be created.
    """

    tests: Optional[DataSetupTest]
    """
    The test setup that `setUpTests` started. Null when it was not asked for, or
    could not be started: request one with `POST
    /v1/simulation/generations/resources`.
    """


class Data(BaseModel):
    id: str
    """Unique identifier of the agent"""

    autoimprove: DataAutoimprove
    """What Roarky may change on the agent, and how far it takes a fix by itself."""

    capabilities: Optional[
        List[
            Literal[
                "APPOINTMENT_BOOKING",
                "FAQ",
                "IDENTITY_VERIFICATION",
                "ACCOUNT_MANAGEMENT",
                "BILLING_AND_PAYMENTS",
                "ORDER_MANAGEMENT",
                "TROUBLESHOOTING",
                "CALL_ROUTING",
                "LEAD_QUALIFICATION",
                "COLLECTIONS",
                "OUTBOUND_CALLING",
            ]
        ]
    ]
    """What the agent handles. Null until it has been said."""

    created_at: str = FieldInfo(alias="createdAt")
    """Creation timestamp in ISO 8601 format"""

    custom_id: Optional[str] = FieldInfo(alias="customId")
    """Custom identifier for the agent"""

    description: Optional[str]
    """Description of the agent"""

    has_draft: bool = FieldInfo(alias="hasDraft")
    """
    Whether the agent has edits that are not published yet. Always false for an
    agent Roark does not host.
    """

    industry: Optional[
        Literal[
            "HEALTHCARE",
            "FINANCIAL_SERVICES",
            "INSURANCE",
            "DEBT_COLLECTION",
            "RETAIL",
            "TRAVEL_AND_HOSPITALITY",
            "TELECOMMUNICATIONS",
            "TECHNOLOGY",
            "PUBLIC_SECTOR",
            "UTILITIES",
            "LOGISTICS",
            "AUTOMOTIVE",
            "HOME_SERVICES",
            "RESTAURANTS",
            "EDUCATION",
            "RECRUITING_AND_STAFFING",
            "OTHER",
        ]
    ]
    """The industry the agent serves"""

    industry_description: Optional[str] = FieldInfo(alias="industryDescription")
    """
    The industry in the customer's own words, when none of the listed ones fits
    (industry OTHER)
    """

    live_version: Optional[DataLiveVersion] = FieldInfo(alias="liveVersion")
    """The version the agent runs. Null for an agent Roark does not host."""

    modalities: Optional[List[Literal["voice", "chat"]]]
    """
    Whether the live version talks by voice, in chats, or both: `voice`, `chat`.
    Null for an agent Roark does not host.
    """

    name: str
    """Name of the agent"""

    provider: Literal[
        "roark",
        "custom",
        "vapi",
        "retell",
        "elevenlabs",
        "livekit",
        "livekit-self-hosted",
        "bland",
        "kore",
        "google-ces",
        "pipecat-cloud",
        "pipecat-self-hosted",
    ]
    """
    Who runs the agent: `roark` for one Roark hosts, the platform it was synced
    from, or `custom` for one added by hand or through the API.
    """

    saved_tests_plan_id: Optional[str] = FieldInfo(alias="savedTestsPlanId")
    """
    The agent's Autoimprove suite: the run plan holding the test of each approved
    fix, at most 10 cases. Roark keeps it, so updating or deleting it returns 409
    `autoimprove_suite_locked`. Run it with POST /v1/simulation/run and this id as
    `planId`, or copy it into a plan you can change. Null until a fix on the agent
    is approved.
    """

    setup: DataSetup
    """What creating the agent started."""

    updated_at: str = FieldInfo(alias="updatedAt")
    """Last update timestamp in ISO 8601 format"""

    website_url: Optional[str] = FieldInfo(alias="websiteUrl")
    """The business's website, which simulation setup reads"""


class AgentCreateResponse(BaseModel):
    data: Data

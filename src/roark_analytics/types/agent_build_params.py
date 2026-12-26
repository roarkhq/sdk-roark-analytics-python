# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AgentBuildParams", "Llm", "Stt", "Tt"]


class Llm(TypedDict, total=False):
    """
    Optional text model the hosted agent thinks with. The one recommended for the
    agent's industry when omitted
    """

    model: Required[str]
    """The provider's model id, for example gpt-4.1"""

    provider: Required[
        Literal[
            "OPENAI",
            "AZURE",
            "ANTHROPIC",
            "GOOGLE",
            "XAI",
            "ULTRAVOX",
            "AWS",
            "ELEVENLABS",
            "GROQ",
            "META",
            "RIME",
            "PHONIC",
            "SMALLEST",
        ]
    ]
    """Text model provider, for example OPENAI"""


class Stt(TypedDict, total=False):
    """
    Optional transcriber the hosted agent hears with. The one recommended for the
    agent's industry when omitted
    """

    model: Required[str]
    """The provider's model id, for example nova-3"""

    provider: Required[
        Literal[
            "DEEPGRAM", "OPENAI_WHISPER", "SPEECHMATICS", "ASSEMBLYAI", "ELEVENLABS", "SONIOX", "SMALLEST", "AIRCAPS"
        ]
    ]
    """Speech-to-text provider, for example DEEPGRAM"""


class Tt(TypedDict, total=False):
    """
    Optional provider voice the hosted agent speaks with. When omitted along with
    `voice`, a voice on the model recommended for the agent's industry
    """

    provider: Required[
        Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]
    ]
    """Text-to-speech provider, for example ELEVENLABS"""

    voice_id: Required[Annotated[str, PropertyInfo(alias="voiceId")]]
    """The provider's id for the voice"""

    model: Optional[str]
    """
    The provider's voice model, for example eleven_flash_v2_5. When omitted, the one
    recommended for the agent's industry if it is this provider's, otherwise the
    provider's current one
    """


class AgentBuildParams(TypedDict, total=False):
    job_description: Required[Annotated[str, PropertyInfo(alias="jobDescription")]]
    """
    One-line description of what the agent should do. Roark authors the system
    prompt from this.
    """

    name: Required[str]
    """Name of the agent"""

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
    """
    What the agent handles. Recorded on the agent, so its simulation setup tests
    each.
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
    """
    The industry the agent serves. Recorded on the agent, so its simulation setup
    starts from that industry. It also picks the models recommended for whichever of
    `stt`, `llm` and `tts` you leave out.
    """

    industry_description: Annotated[Optional[str], PropertyInfo(alias="industryDescription")]
    """
    The industry in your own words, when none of the listed ones fits. Use it with
    industry OTHER.
    """

    llm: Optional[Llm]
    """
    Optional text model the hosted agent thinks with. The one recommended for the
    agent's industry when omitted
    """

    skip_test_setup: Annotated[bool, PropertyInfo(alias="skipTestSetup")]
    """
    Leave the agent without generated tests. By default Roark sets them up once the
    agent is live. Roark reads the agent's prompt, description and website and
    writes flows, checks and a run plan, usually within a few minutes. It places no
    calls to the agent, so nothing is billed per minute. To have Roark call the
    agent to explore it afterwards, request a resource generation (POST
    /v1/simulation/generations/resources) with explore enabled. Setup needs the
    'simulation:create' and 'metric:create' permissions and is left out for keys
    without them. Set it to true when you build agents in bulk.
    """

    stt: Optional[Stt]
    """
    Optional transcriber the hosted agent hears with. The one recommended for the
    agent's industry when omitted
    """

    template: Optional[Literal["HOME_ASSISTANT"]]
    """
    Build from a template. HOME_ASSISTANT: a voice assistant for a device at home,
    such as a Raspberry Pi with a wake word. The agent runs a fixed starter prompt
    with no opening line, in industry OTHER, with the device tools get_time and
    get_weather as its own tools. It replaces `industry` and `industryDescription`,
    and its prompt is not written from `jobDescription` or `websiteUrl`.
    """

    tts: Optional[Tt]
    """
    Optional provider voice the hosted agent speaks with. When omitted along with
    `voice`, a voice on the model recommended for the agent's industry
    """

    voice: Optional[str]
    """
    Optional display name of the agent's voice. The authored prompt matches its
    delivery to it.
    """

    website_url: Annotated[Optional[str], PropertyInfo(alias="websiteUrl")]
    """The business's website. The agent's prompt is written from the facts it states."""

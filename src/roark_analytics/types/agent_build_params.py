# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AgentBuildParams", "Llm", "Stt", "Tt"]


class Llm(TypedDict, total=False):
    """Optional text model the hosted agent thinks with. Roark's default when omitted"""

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
    """Optional transcriber the hosted agent hears with. Roark's default when omitted"""

    model: Required[str]
    """The provider's model id, for example nova-3"""

    provider: Required[
        Literal[
            "DEEPGRAM", "OPENAI_WHISPER", "SPEECHMATICS", "ASSEMBLYAI", "ELEVENLABS", "SONIOX", "SMALLEST", "AIRCAPS"
        ]
    ]
    """Speech-to-text provider, for example DEEPGRAM"""


class Tt(TypedDict, total=False):
    """Optional provider voice the hosted agent speaks with"""

    provider: Required[
        Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]
    ]
    """Text-to-speech provider, for example ELEVENLABS"""

    voice_id: Required[Annotated[str, PropertyInfo(alias="voiceId")]]
    """The provider's id for the voice"""

    model: Optional[str]
    """
    The provider's voice model, for example eleven_flash_v2_5. Its current one when
    omitted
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
    starts from that industry.
    """

    industry_description: Annotated[Optional[str], PropertyInfo(alias="industryDescription")]
    """
    The industry in your own words, when none of the listed ones fits. Use it with
    industry OTHER.
    """

    llm: Optional[Llm]
    """Optional text model the hosted agent thinks with. Roark's default when omitted"""

    stt: Optional[Stt]
    """Optional transcriber the hosted agent hears with. Roark's default when omitted"""

    tts: Optional[Tt]
    """Optional provider voice the hosted agent speaks with"""

    voice: Optional[str]
    """
    Optional display name of the agent's voice. The authored prompt matches its
    delivery to it.
    """

    website_url: Annotated[Optional[str], PropertyInfo(alias="websiteUrl")]
    """The business's website. The agent's prompt is written from the facts it states."""

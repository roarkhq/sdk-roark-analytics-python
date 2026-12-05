# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from typing_extensions import Literal, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["SimulationPersonaUpdateParams"]


class SimulationPersonaUpdateParams(TypedDict, total=False):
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

    background_noise: Annotated[
        Literal[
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
        ],
        PropertyInfo(alias="backgroundNoise"),
    ]
    """Background noise setting"""

    backstory_prompt: Annotated[Optional[str], PropertyInfo(alias="backstoryPrompt")]
    """Background story and behavioral patterns for the persona"""

    base_emotion: Annotated[
        Literal[
            "NEUTRAL",
            "CHEERFUL",
            "CONFUSED",
            "FRUSTRATED",
            "SKEPTICAL",
            "RUSHED",
            "DISTRACTED",
            "ANGRY",
            "ANXIOUS",
            "SAD",
        ],
        PropertyInfo(alias="baseEmotion"),
    ]
    """Base emotional state of the persona"""

    confirmation_style: Annotated[Literal["EXPLICIT", "VAGUE"], PropertyInfo(alias="confirmationStyle")]
    """How the persona confirms information"""

    description: Optional[str]
    """Human-readable description of the persona"""

    display_name: Annotated[Optional[str], PropertyInfo(alias="displayName")]
    """
    Label shown in place of the name across the dashboard (e.g. a short descriptor
    like "Irate Escalator"). The persona still identifies as `name` on calls. Omit
    or set null to display the name itself.
    """

    gender: Literal["MALE", "FEMALE"]
    """Gender of the persona"""

    has_disfluencies: Annotated[bool, PropertyInfo(alias="hasDisfluencies")]
    """
    Whether the persona uses filler words like "um" and "uh"
    """

    idle_message_max_spoken_count: Annotated[int, PropertyInfo(alias="idleMessageMaxSpokenCount")]
    """Maximum number of idle messages the persona will send before giving up"""

    idle_message_reset_count_on_user_speech_enabled: Annotated[
        bool, PropertyInfo(alias="idleMessageResetCountOnUserSpeechEnabled")
    ]
    """Whether the idle message counter resets when the agent speaks"""

    idle_messages: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="idleMessages")]
    """
    Messages the persona will say when the agent goes silent during a call. null =
    "Automatic": language-appropriate defaults are used at call time.
    """

    idle_timeout_seconds: Annotated[int, PropertyInfo(alias="idleTimeoutSeconds")]
    """Seconds of silence before the persona sends an idle message"""

    intent_clarity: Annotated[Literal["CLEAR", "INDIRECT", "VAGUE"], PropertyInfo(alias="intentClarity")]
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

    memory_reliability: Annotated[Literal["HIGH", "LOW"], PropertyInfo(alias="memoryReliability")]
    """How reliable the persona's memory is"""

    name: str
    """The name the agent will identify as during conversations"""

    properties: Dict[str, object]
    """Additional custom properties about the persona"""

    response_timing: Annotated[Literal["RELAXED", "NORMAL", "QUICK", "BARGE_IN"], PropertyInfo(alias="responseTiming")]
    """
    Deprecated and inert: it no longer affects the call. It set how long the persona
    waited once the agent stopped talking, and measured across production
    simulations it moved the reply gap by less than the noise floor, because model
    and speech latency dominate it. Every persona now uses one voice-activity
    profile. Use `interruption` for a caller who talks over the agent. Still
    accepted and stored so existing clients keep working. BARGE_IN is stored as
    `responseTiming: QUICK` with `interruption: OCCASIONAL`.
    """

    secondary_language: Annotated[Optional[Literal["EN"]], PropertyInfo(alias="secondaryLanguage")]
    """Secondary language ISO 639-1 code for code-switching (e.g., Hinglish, Spanglish)"""

    speech_clarity: Annotated[Literal["CLEAR", "VAGUE", "RAMBLING"], PropertyInfo(alias="speechClarity")]
    """Speech clarity of the persona"""

    speech_pace: Annotated[
        Literal["SUPER_SLOW", "SLOW", "NORMAL", "FAST", "SUPER_FAST"], PropertyInfo(alias="speechPace")
    ]
    """Speech pace of the persona"""

    understood_languages: Annotated[
        List[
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
        ],
        PropertyInfo(alias="understoodLanguages"),
    ]
    """
    Languages the persona can understand. Multilingual combinations are limited by
    multilingual speech recognition support.
    """

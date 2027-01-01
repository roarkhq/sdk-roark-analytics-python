# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "AgentCreateParams",
    "Endpoint",
    "Llm",
    "Setting",
    "SettingKnowledgeBase",
    "SettingSubAgent",
    "SettingSubAgentHandoff",
    "SettingSubAgentModelConfigUnionMember0",
    "SettingSubAgentModelConfigUnionMember0Llm",
    "SettingSubAgentModelConfigUnionMember0Stt",
    "SettingSubAgentModelConfigUnionMember0Tt",
    "SettingSubAgentModelConfigUnionMember1",
    "SettingSubAgentModelConfigUnionMember1SpeechToSpeech",
    "SettingSubAgentTool",
    "SettingTurnTaking",
    "SettingTurnTakingAircap",
    "SettingTurnTakingDeepgramFlux",
    "SettingTurnTakingElevenRealtime",
    "SettingTurnTakingGeminiLive",
    "SettingTurnTakingNovaSonic",
    "SettingTurnTakingOpenaiRealtimeUnionMember0",
    "SettingTurnTakingOpenaiRealtimeUnionMember1",
    "SettingTurnTakingPhonic",
    "SettingTurnTakingRimePrism",
    "SettingTurnTakingRoark",
    "SettingTurnTakingSoniox",
    "SettingTurnTakingSpeechmaticsAgent",
    "SettingTurnTakingUltravox",
    "Stt",
    "Tt",
]


class Endpoint(TypedDict, total=False):
    """The phone number or connection Roark calls to test the agent"""

    direction: Required[Literal["INCOMING", "OUTGOING", "INCOMING_AND_OUTGOING"]]
    """Call direction: INCOMING, OUTGOING, or INCOMING_AND_OUTGOING"""

    environment: str
    """Environment name (default: production)"""

    outbound_dial_http_request_definition_id: Annotated[
        Optional[str], PropertyInfo(alias="outboundDialHttpRequestDefinitionId")
    ]
    """
    ID of the HTTP request definition for outbound dialing (required when
    outboundDialType is HTTP_REQUEST)
    """

    outbound_dial_type: Annotated[Literal["NONE", "HTTP_REQUEST"], PropertyInfo(alias="outboundDialType")]
    """Outbound dial type: NONE or HTTP_REQUEST (default: NONE)"""

    value: Optional[str]
    """
    Phone number in E.164 format (e.g., +12345678900). Optional when direction is
    OUTGOING, for an agent that calls from numbers you do not know up front.
    """


class Llm(TypedDict, total=False):
    """
    With `provider: roark` only. The text model the agent thinks with. The one
    recommended for the agent's industry when omitted. `GET /v1/agent/options` lists
    them.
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


class SettingKnowledgeBase(TypedDict, total=False):
    knowledge_base_id: Required[Annotated[str, PropertyInfo(alias="knowledgeBaseId")]]
    """A knowledge base of the project."""

    pinned_content_hash: Annotated[Optional[str], PropertyInfo(alias="pinnedContentHash")]
    """
    Omit to follow the latest copy until the next publish. Send back the
    pinnedContentHash you read to keep that copy.
    """


class SettingSubAgentHandoff(TypedDict, total=False):
    description: Required[str]

    history: Required[Literal["SHARED", "NONE"]]

    note: Required[Optional[str]]

    once: Required[bool]

    to: Required[Union[Literal["main"], str]]


class SettingSubAgentModelConfigUnionMember0Llm(TypedDict, total=False):
    model: Required[str]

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

    max_tokens: Annotated[Optional[int], PropertyInfo(alias="maxTokens")]

    temperature: Optional[float]


class SettingSubAgentModelConfigUnionMember0Stt(TypedDict, total=False):
    model: Required[str]

    provider: Required[
        Literal[
            "DEEPGRAM", "OPENAI_WHISPER", "SPEECHMATICS", "ASSEMBLYAI", "ELEVENLABS", "SONIOX", "SMALLEST", "AIRCAPS"
        ]
    ]

    endpointing_ms: Annotated[Optional[int], PropertyInfo(alias="endpointingMs")]

    keyterms: SequenceNotStr[str]

    smart_format: Annotated[Optional[bool], PropertyInfo(alias="smartFormat")]

    turn_detection: Annotated[Optional[Literal["pipeline", "provider"]], PropertyInfo(alias="turnDetection")]


class SettingSubAgentModelConfigUnionMember0Tt(TypedDict, total=False):
    model: Required[str]

    provider: Required[
        Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]
    ]

    voice_id: Required[Annotated[str, PropertyInfo(alias="voiceId")]]

    similarity_boost: Annotated[Optional[float], PropertyInfo(alias="similarityBoost")]

    speed: Optional[float]

    stability: Optional[float]


class SettingSubAgentModelConfigUnionMember0(TypedDict, total=False):
    llm: Required[Iterable[SettingSubAgentModelConfigUnionMember0Llm]]

    stt: Required[Iterable[SettingSubAgentModelConfigUnionMember0Stt]]

    tts: Required[Iterable[SettingSubAgentModelConfigUnionMember0Tt]]

    type: Required[Literal["CASCADE"]]


class SettingSubAgentModelConfigUnionMember1SpeechToSpeech(TypedDict, total=False):
    model: Required[str]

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

    backend_model: Annotated[Optional[str], PropertyInfo(alias="backendModel")]

    backend_reasoning_effort: Annotated[
        Optional[Literal["low", "medium", "high"]], PropertyInfo(alias="backendReasoningEffort")
    ]

    max_output_tokens: Annotated[Optional[int], PropertyInfo(alias="maxOutputTokens")]

    temperature: Optional[float]

    voice: Optional[str]


class SettingSubAgentModelConfigUnionMember1(TypedDict, total=False):
    speech_to_speech: Required[
        Annotated[SettingSubAgentModelConfigUnionMember1SpeechToSpeech, PropertyInfo(alias="speechToSpeech")]
    ]

    type: Required[Literal["SPEECH_TO_SPEECH"]]


class SettingSubAgentTool(TypedDict, total=False):
    pinned_version: Required[Annotated[Optional[int], PropertyInfo(alias="pinnedVersion")]]

    tool_definition_id: Required[Annotated[str, PropertyInfo(alias="toolDefinitionId")]]


class SettingSubAgent(TypedDict, total=False):
    handoffs: Required[Iterable[SettingSubAgentHandoff]]

    is_initial: Required[Annotated[bool, PropertyInfo(alias="isInitial")]]

    key: Required[Union[Literal["main"], str]]

    model_configs: Required[
        Annotated[
            List[Union[SettingSubAgentModelConfigUnionMember0, SettingSubAgentModelConfigUnionMember1]],
            PropertyInfo(alias="modelConfigs"),
        ]
    ]

    name: Required[Optional[str]]

    system_prompt: Required[Annotated[Optional[str], PropertyInfo(alias="systemPrompt")]]

    tools: Required[Iterable[SettingSubAgentTool]]


class SettingTurnTakingAircap(TypedDict, total=False):
    end_certainty: Annotated[float, PropertyInfo(alias="endCertainty")]

    max_silence_secs: Annotated[float, PropertyInfo(alias="maxSilenceSecs")]

    speech_eagerness: Annotated[Literal["high", "medium", "low"], PropertyInfo(alias="speechEagerness")]

    speech_level: Annotated[float, PropertyInfo(alias="speechLevel")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class SettingTurnTakingDeepgramFlux(TypedDict, total=False):
    end_certainty: Annotated[float, PropertyInfo(alias="endCertainty")]

    max_silence_secs: Annotated[float, PropertyInfo(alias="maxSilenceSecs")]


class SettingTurnTakingElevenRealtime(TypedDict, total=False):
    detector: Literal["roark", "model"]


class SettingTurnTakingGeminiLive(TypedDict, total=False):
    detector: Literal["roark", "model"]

    pre_speech_secs: Annotated[float, PropertyInfo(alias="preSpeechSecs")]

    speech_eagerness: Annotated[Literal["high", "low"], PropertyInfo(alias="speechEagerness")]

    speech_pickup: Annotated[Literal["easily", "clear"], PropertyInfo(alias="speechPickup")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class SettingTurnTakingNovaSonic(TypedDict, total=False):
    detector: Literal["roark", "model"]

    speech_eagerness: Annotated[Literal["high", "medium", "low"], PropertyInfo(alias="speechEagerness")]


class SettingTurnTakingOpenaiRealtimeUnionMember0(TypedDict, total=False):
    detector: Literal["roark", "model"]

    noise_filter: Annotated[Literal["none", "near", "far"], PropertyInfo(alias="noiseFilter")]

    noise_filter_strength: Annotated[float, PropertyInfo(alias="noiseFilterStrength")]

    pre_speech_secs: Annotated[float, PropertyInfo(alias="preSpeechSecs")]

    speech_level: Annotated[float, PropertyInfo(alias="speechLevel")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]

    type: Literal["pauses"]


class SettingTurnTakingOpenaiRealtimeUnionMember1(TypedDict, total=False):
    type: Required[Literal["meaning"]]

    detector: Literal["roark", "model"]

    noise_filter: Annotated[Literal["none", "near", "far"], PropertyInfo(alias="noiseFilter")]

    noise_filter_strength: Annotated[float, PropertyInfo(alias="noiseFilterStrength")]

    speech_eagerness: Annotated[Literal["high", "medium", "low"], PropertyInfo(alias="speechEagerness")]


class SettingTurnTakingPhonic(TypedDict, total=False):
    detector: Literal["roark", "model"]

    interrupt_min_words: Annotated[int, PropertyInfo(alias="interruptMinWords")]

    speech_eagerness: Annotated[
        Literal["high", "medium", "relaxed", "measured", "low", "lowest"], PropertyInfo(alias="speechEagerness")
    ]


class SettingTurnTakingRimePrism(TypedDict, total=False):
    detector: Literal["roark", "model"]

    interrupt_min_words: Annotated[int, PropertyInfo(alias="interruptMinWords")]

    interrupt_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="interruptPhrases")]

    max_silence_secs: Annotated[float, PropertyInfo(alias="maxSilenceSecs")]

    never_interrupt_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="neverInterruptPhrases")]

    reply_opener: Annotated[Literal["none", "auto"], PropertyInfo(alias="replyOpener")]

    speech_eagerness: Annotated[Literal["auto", "high", "medium", "low"], PropertyInfo(alias="speechEagerness")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class SettingTurnTakingRoark(TypedDict, total=False):
    interrupt_min_speech_secs: Annotated[float, PropertyInfo(alias="interruptMinSpeechSecs")]

    interrupt_min_words: Annotated[int, PropertyInfo(alias="interruptMinWords")]

    interrupt_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="interruptPhrases")]


class SettingTurnTakingSoniox(TypedDict, total=False):
    end_readiness: Annotated[float, PropertyInfo(alias="endReadiness")]

    end_sooner: Annotated[Literal["none", "little", "more", "most"], PropertyInfo(alias="endSooner")]

    max_silence_secs: Annotated[float, PropertyInfo(alias="maxSilenceSecs")]


class SettingTurnTakingSpeechmaticsAgent(TypedDict, total=False):
    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class SettingTurnTakingUltravox(TypedDict, total=False):
    detector: Literal["roark", "model"]

    interrupt_min_speech_secs: Annotated[float, PropertyInfo(alias="interruptMinSpeechSecs")]

    speech_level: Annotated[float, PropertyInfo(alias="speechLevel")]

    start_secs: Annotated[float, PropertyInfo(alias="startSecs")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class SettingTurnTaking(TypedDict, total=False):
    """
    Settings of whoever decides when the caller has finished, one entry per
    detector. The entry of the one in use applies; the others are kept and used when
    the agent switches to them. A setting left out is not sent, and the model's own
    default applies. `roark.interruptMinSpeechSecs`: Roark's detector: Speech needed
    to interrupt. How long the caller must talk over the agent. 0.2 to 3 seconds.
    Left out, it is 0.2, or off when "Words needed to interrupt" is set.
    `roark.interruptMinWords`: Roark's detector: Words needed to interrupt. How many
    words the caller must say over the agent. 1 to 10 words. Left out, it is 1, or
    off when "Speech needed to interrupt" is set. `roark.interruptPhrases`: Roark's
    detector: Words that always interrupt. One of these stops the agent, however
    short. Up to 100 phrases of 40 characters each. Left out, there are none.
    `openaiLive.speechEagerness`: GPT Live: Response timing. How soon the agent
    starts to reply when the caller pauses. "high" is Quick: Replies sooner during a
    pause. Suits short answers, such as yes or no. "medium" is Balanced: Replies
    when the caller sounds done. "low" is Patient: Gives callers more time to
    finish, such as an order number read in groups. Left out, it is "medium".
    `openaiRealtime.type`: GPT Realtime: How it decides. `pauses` is "By pauses",
    `meaning` is "By meaning". Left out, it is "pauses". Settings of another way
    than the one chosen are refused, so take them out when changing it.
    `openaiRealtime.stopSecs`: GPT Realtime: Pause before replying. Only accepted
    when `openaiRealtime.type` is "pauses" or left out. The quiet that must pass
    before the agent may reply. 0.2 to 2 seconds. Left out, it is 0.5.
    `openaiRealtime.speechLevel`: GPT Realtime: Sound level that counts as speech.
    Only accepted when `openaiRealtime.type` is "pauses" or left out. From 0 to 1.
    Raise it where there is background noise. 0 to 1. Left out, it is 0.5.
    `openaiRealtime.preSpeechSecs`: GPT Realtime: Sound kept before speech starts.
    Only accepted when `openaiRealtime.type` is "pauses" or left out. Keeps the
    caller's first syllable from being clipped. 0 to 1 second. Left out, it is 0.3.
    `openaiRealtime.speechEagerness`: GPT Realtime: Response timing. Only accepted
    when `openaiRealtime.type` is "meaning". How soon the agent starts to reply when
    the caller pauses. "high" is Quick: Replies sooner during a pause. Suits short
    answers, such as yes or no. "medium" is Balanced: Replies when the caller sounds
    done. "low" is Patient: Gives callers more time to finish, such as an order
    number read in groups. Left out, it is "medium". `openaiRealtime.noiseFilter`:
    GPT Realtime: Noise filter. Cleans the caller's audio before the model hears it.
    Can leave out a caller who is more than about 1 meter from the microphone.
    "none" is Off: The model hears the caller as they are. "near" is Close
    microphone: Made by OpenAI for a headset, or a phone held to the ear. "far" is
    Far microphone: Made by OpenAI for a laptop or a meeting room. Left out, it is
    "none". `openaiRealtime.noiseFilterStrength`: GPT Realtime: Noise filter
    strength. From 0 to 1. Higher takes out more noise. 0 to 1. Left out, it is 1.
    `geminiLive.speechEagerness`: Gemini Live: Response timing. How soon the agent
    starts to reply when the caller pauses. "high" is Quick: Replies sooner during a
    pause. Suits short answers, such as yes or no. "low" is Patient: Gives callers
    more time to finish, such as an order number read in groups. Left out, it is
    "high". `geminiLive.stopSecs`: Gemini Live: Pause before replying. The quiet
    that must pass before the agent may reply. 0.1 to 3 seconds. Left out, it is
    0.8. `geminiLive.speechPickup`: Gemini Live: Picking up speech. What counts as
    the caller starting to speak. "easily" is Easily: Hears quiet speech, and more
    background sound. "clear" is Clear speech only: Ignores more background sound,
    and may miss quiet speech. Left out, it is "easily". `geminiLive.preSpeechSecs`:
    Gemini Live: Sound kept before speech starts. Keeps the caller's first syllable
    from being clipped. 0 to 1 second. Left out, it is the model's own default.
    `novaSonic.speechEagerness`: Nova Sonic: Response timing. How soon the agent
    starts to reply when the caller pauses. "high" is Quick: Replies sooner during a
    pause. Suits short answers, such as yes or no. "medium" is Balanced: Replies
    when the caller sounds done. "low" is Patient: Gives callers more time to
    finish, such as an order number read in groups. Left out, it is the model's own
    default. `ultravox.stopSecs`: Ultravox: Pause before replying. The quiet that
    must pass before the agent may reply. 0.096 to 3.2 seconds. Left out, it is
    0.384. `ultravox.startSecs`: Ultravox: Speech to start a turn. How long someone
    talks before it counts, so a cough or a noise does not. 0 to 0.96 seconds. Left
    out, it is 0. `ultravox.interruptMinSpeechSecs`: Ultravox: Speech needed to
    interrupt. How long the caller must talk over the agent. 0 to 1.92 seconds. Left
    out, it is 0.09. `ultravox.speechLevel`: Ultravox: Sound level that counts as
    speech. From 0 to 1. Raise it where there is background noise. 0.1 to 1. Left
    out, it is 0.2. `rimePrism.speechEagerness`: Rime Prism: Response timing. How
    soon the agent starts to reply when the caller pauses. "auto" is Auto: Balanced,
    and waits longer with a caller who keeps going after a pause. "high" is Quick:
    Replies sooner during a pause. Suits short answers, such as yes or no. "medium"
    is Balanced: Replies when the caller sounds done. "low" is Patient: Gives
    callers more time to finish, such as an order number read in groups. Left out,
    it is "auto". `rimePrism.stopSecs`: Rime Prism: Pause before replying. The quiet
    that must pass before the agent may reply. 0 to 5 seconds. Left out, it is the
    model's own default. `rimePrism.maxSilenceSecs`: Rime Prism: Longest pause. How
    long the agent waits when the caller sounds unfinished. 1 to 10 seconds. Left
    out, it is 5. `rimePrism.interruptMinWords`: Rime Prism: Words needed to
    interrupt. How many words the caller must say over the agent. 1 to 10 words.
    Left out, it is 1. `rimePrism.interruptPhrases`: Rime Prism: Words that always
    interrupt. One of these stops the agent, however short. Up to 100 phrases of 40
    characters each. Left out, there are none. `rimePrism.neverInterruptPhrases`:
    Rime Prism: Words that never interrupt. The agent talks through these. Up to 100
    phrases of 40 characters each. Left out, there are none.
    `rimePrism.replyOpener`: Rime Prism: After an interruption. How the reply opens
    once the caller has stopped the agent. "none" is Straight away: Goes straight to
    the reply. "auto" is A short word: Opens with a word such as "Okay" or "Hmm".
    Left out, it is "none". `phonic.speechEagerness`: Phonic: Response timing. How
    soon the agent starts to reply when the caller pauses. "high" is Quick: Replies
    sooner during a pause. Suits short answers, such as yes or no. "medium" is
    Balanced: Replies when the caller sounds done. "relaxed" is Relaxed: Waits a
    little longer than Balanced. "measured" is Measured: Waits longer than Relaxed,
    and less than Patient. "low" is Patient: Gives callers more time to finish, such
    as an order number read in groups. "lowest" is Very patient: Waits the longest.
    Left out, it is "medium". `phonic.interruptMinWords`: Phonic: Words needed to
    interrupt. How many words the caller must say over the agent. 1 to 10 words.
    Left out, it is 1. `deepgramFlux.endCertainty`: Flux: Certainty before replying.
    How sure the model must be that the caller has finished. Higher waits longer.
    0.5 to 0.95. Left out, it is 0.7. `deepgramFlux.maxSilenceSecs`: Flux: Longest
    pause. How long the agent waits when the caller sounds unfinished. 0.5 to 10
    seconds. Left out, it is 5. `speechmaticsAgent.stopSecs`: Linden 1: Pause before
    replying. The quiet that must pass before the agent may reply. 0.2 to 3 seconds.
    Left out, it is 0.2. `soniox.endReadiness`: Soniox v6: Readiness to end a turn.
    Above 0 replies sooner. Below 0 waits longer for callers who pause. -1 to 1.
    Left out, it is 0. `soniox.maxSilenceSecs`: Soniox v6: Longest pause. How long
    the agent waits when the caller sounds unfinished. 0.5 to 3 seconds. Left out,
    it is 2. `soniox.endSooner`: Soniox v6: End the turn sooner. Saves time on the
    last words, so more of them may be misheard. It works against a readiness below
    0. "none" is No: Takes the usual time over the last words. "little" is A little:
    Replies a little sooner. A few more words may be misheard. "more" is More:
    Replies sooner. More words may be misheard. "most" is Most: Replies as soon as
    it can. The most words may be misheard. Left out, it is "none".
    `aircaps.speechEagerness`: AirCaps Live-1: Response timing. How soon the agent
    starts to reply when the caller pauses. "high" is Quick: Replies sooner during a
    pause. Suits short answers, such as yes or no. "medium" is Balanced: Replies
    when the caller sounds done. "low" is Patient: Gives callers more time to
    finish, such as an order number read in groups. Left out, it is "medium".
    `aircaps.endCertainty`: AirCaps Live-1: Certainty before replying. How sure the
    model must be that the caller has finished. Higher waits longer. 0.2 to 0.9.
    Left out, it is the model's own default. `aircaps.stopSecs`: AirCaps Live-1:
    Pause before replying. The quiet that must pass before the agent may reply. 0 to
    1 second. Left out, it is the model's own default. `aircaps.maxSilenceSecs`:
    AirCaps Live-1: Longest pause. How long the agent waits when the caller sounds
    unfinished. 0.5 to 5 seconds. Left out, it is 2.56. `aircaps.speechLevel`:
    AirCaps Live-1: Sound level that counts as speech. From 0 to 1. Raise it where
    there is background noise. 0.3 to 0.9. Left out, it is the model's own default.
    Replaces every entry; null clears them all.
    """

    aircaps: SettingTurnTakingAircap

    deepgram_flux: Annotated[SettingTurnTakingDeepgramFlux, PropertyInfo(alias="deepgramFlux")]

    eleven_realtime: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="elevenRealtime")]

    gemini_live: Annotated[SettingTurnTakingGeminiLive, PropertyInfo(alias="geminiLive")]

    grok_voice: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="grokVoice")]

    nova_sonic: Annotated[SettingTurnTakingNovaSonic, PropertyInfo(alias="novaSonic")]

    openai_live: Annotated[SettingTurnTakingNovaSonic, PropertyInfo(alias="openaiLive")]

    openai_realtime: Annotated[
        Union[SettingTurnTakingOpenaiRealtimeUnionMember0, SettingTurnTakingOpenaiRealtimeUnionMember1],
        PropertyInfo(alias="openaiRealtime"),
    ]

    phonic: SettingTurnTakingPhonic

    rime_prism: Annotated[SettingTurnTakingRimePrism, PropertyInfo(alias="rimePrism")]

    roark: SettingTurnTakingRoark

    smallest_hydra: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="smallestHydra")]

    smallest_pulse: Annotated[Dict[str, object], PropertyInfo(alias="smallestPulse")]

    soniox: SettingTurnTakingSoniox

    speechmatics_agent: Annotated[SettingTurnTakingSpeechmaticsAgent, PropertyInfo(alias="speechmaticsAgent")]

    ultravox: SettingTurnTakingUltravox


class Setting(TypedDict, total=False):
    """
    With `provider: roark` only. Every other setting of the agent's first version,
    such as sub-agents, handoffs, fallback models, turn taking and limits. A setting
    sent both here and in its own field above is refused. When `subAgents` is sent
    it must include `main`, and whatever `main` leaves empty comes from the fields
    above.
    """

    background_noise: Annotated[
        Optional[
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
            ]
        ],
        PropertyInfo(alias="backgroundNoise"),
    ]

    background_noise_url: Annotated[Optional[str], PropertyInfo(alias="backgroundNoiseUrl")]

    background_noise_volume: Annotated[Optional[float], PropertyInfo(alias="backgroundNoiseVolume")]

    call_max_duration_seconds: Annotated[Optional[int], PropertyInfo(alias="callMaxDurationSeconds")]

    call_silence_timeout_seconds: Annotated[Optional[int], PropertyInfo(alias="callSilenceTimeoutSeconds")]

    chat_inactivity_timeout_seconds: Annotated[Optional[int], PropertyInfo(alias="chatInactivityTimeoutSeconds")]

    chat_max_duration_seconds: Annotated[Optional[int], PropertyInfo(alias="chatMaxDurationSeconds")]

    device_tool_source: Annotated[Optional[Literal["AGENT", "DEVICE"]], PropertyInfo(alias="deviceToolSource")]

    end_call_goodbye_message: Annotated[Optional[str], PropertyInfo(alias="endCallGoodbyeMessage")]

    end_call_goodbye_mode: Annotated[
        Optional[Literal["MODEL_DECIDES", "SPEAK_TEXT", "SAY_NOTHING"]], PropertyInfo(alias="endCallGoodbyeMode")
    ]

    end_detection_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="endDetectionPhrases")]

    end_detection_reasons: Annotated[SequenceNotStr[str], PropertyInfo(alias="endDetectionReasons")]

    first_message: Annotated[Optional[str], PropertyInfo(alias="firstMessage")]

    first_message_audio_url: Annotated[Optional[str], PropertyInfo(alias="firstMessageAudioUrl")]

    first_message_mode: Annotated[
        Optional[Literal["SPEAK_TEXT", "PLAY_AUDIO", "WAIT_FOR_CALLER"]], PropertyInfo(alias="firstMessageMode")
    ]

    idle_max_count: Annotated[Optional[int], PropertyInfo(alias="idleMaxCount")]

    idle_messages: Annotated[SequenceNotStr[str], PropertyInfo(alias="idleMessages")]

    idle_timeout_seconds: Annotated[Optional[int], PropertyInfo(alias="idleTimeoutSeconds")]

    interruption_mode: Annotated[Optional[Literal["ALLOW", "BLOCK"]], PropertyInfo(alias="interruptionMode")]

    knowledge_bases: Annotated[Iterable[SettingKnowledgeBase], PropertyInfo(alias="knowledgeBases")]
    """Replaces every knowledge base, at most 20."""

    language: Optional[str]

    modalities: List[Literal["voice", "chat", "call"]]

    sub_agents: Annotated[Iterable[SettingSubAgent], PropertyInfo(alias="subAgents")]

    turn_taking: Annotated[Optional[SettingTurnTaking], PropertyInfo(alias="turnTaking")]
    """
    Settings of whoever decides when the caller has finished, one entry per
    detector. The entry of the one in use applies; the others are kept and used when
    the agent switches to them. A setting left out is not sent, and the model's own
    default applies. `roark.interruptMinSpeechSecs`: Roark's detector: Speech needed
    to interrupt. How long the caller must talk over the agent. 0.2 to 3 seconds.
    Left out, it is 0.2, or off when "Words needed to interrupt" is set.
    `roark.interruptMinWords`: Roark's detector: Words needed to interrupt. How many
    words the caller must say over the agent. 1 to 10 words. Left out, it is 1, or
    off when "Speech needed to interrupt" is set. `roark.interruptPhrases`: Roark's
    detector: Words that always interrupt. One of these stops the agent, however
    short. Up to 100 phrases of 40 characters each. Left out, there are none.
    `openaiLive.speechEagerness`: GPT Live: Response timing. How soon the agent
    starts to reply when the caller pauses. "high" is Quick: Replies sooner during a
    pause. Suits short answers, such as yes or no. "medium" is Balanced: Replies
    when the caller sounds done. "low" is Patient: Gives callers more time to
    finish, such as an order number read in groups. Left out, it is "medium".
    `openaiRealtime.type`: GPT Realtime: How it decides. `pauses` is "By pauses",
    `meaning` is "By meaning". Left out, it is "pauses". Settings of another way
    than the one chosen are refused, so take them out when changing it.
    `openaiRealtime.stopSecs`: GPT Realtime: Pause before replying. Only accepted
    when `openaiRealtime.type` is "pauses" or left out. The quiet that must pass
    before the agent may reply. 0.2 to 2 seconds. Left out, it is 0.5.
    `openaiRealtime.speechLevel`: GPT Realtime: Sound level that counts as speech.
    Only accepted when `openaiRealtime.type` is "pauses" or left out. From 0 to 1.
    Raise it where there is background noise. 0 to 1. Left out, it is 0.5.
    `openaiRealtime.preSpeechSecs`: GPT Realtime: Sound kept before speech starts.
    Only accepted when `openaiRealtime.type` is "pauses" or left out. Keeps the
    caller's first syllable from being clipped. 0 to 1 second. Left out, it is 0.3.
    `openaiRealtime.speechEagerness`: GPT Realtime: Response timing. Only accepted
    when `openaiRealtime.type` is "meaning". How soon the agent starts to reply when
    the caller pauses. "high" is Quick: Replies sooner during a pause. Suits short
    answers, such as yes or no. "medium" is Balanced: Replies when the caller sounds
    done. "low" is Patient: Gives callers more time to finish, such as an order
    number read in groups. Left out, it is "medium". `openaiRealtime.noiseFilter`:
    GPT Realtime: Noise filter. Cleans the caller's audio before the model hears it.
    Can leave out a caller who is more than about 1 meter from the microphone.
    "none" is Off: The model hears the caller as they are. "near" is Close
    microphone: Made by OpenAI for a headset, or a phone held to the ear. "far" is
    Far microphone: Made by OpenAI for a laptop or a meeting room. Left out, it is
    "none". `openaiRealtime.noiseFilterStrength`: GPT Realtime: Noise filter
    strength. From 0 to 1. Higher takes out more noise. 0 to 1. Left out, it is 1.
    `geminiLive.speechEagerness`: Gemini Live: Response timing. How soon the agent
    starts to reply when the caller pauses. "high" is Quick: Replies sooner during a
    pause. Suits short answers, such as yes or no. "low" is Patient: Gives callers
    more time to finish, such as an order number read in groups. Left out, it is
    "high". `geminiLive.stopSecs`: Gemini Live: Pause before replying. The quiet
    that must pass before the agent may reply. 0.1 to 3 seconds. Left out, it is
    0.8. `geminiLive.speechPickup`: Gemini Live: Picking up speech. What counts as
    the caller starting to speak. "easily" is Easily: Hears quiet speech, and more
    background sound. "clear" is Clear speech only: Ignores more background sound,
    and may miss quiet speech. Left out, it is "easily". `geminiLive.preSpeechSecs`:
    Gemini Live: Sound kept before speech starts. Keeps the caller's first syllable
    from being clipped. 0 to 1 second. Left out, it is the model's own default.
    `novaSonic.speechEagerness`: Nova Sonic: Response timing. How soon the agent
    starts to reply when the caller pauses. "high" is Quick: Replies sooner during a
    pause. Suits short answers, such as yes or no. "medium" is Balanced: Replies
    when the caller sounds done. "low" is Patient: Gives callers more time to
    finish, such as an order number read in groups. Left out, it is the model's own
    default. `ultravox.stopSecs`: Ultravox: Pause before replying. The quiet that
    must pass before the agent may reply. 0.096 to 3.2 seconds. Left out, it is
    0.384. `ultravox.startSecs`: Ultravox: Speech to start a turn. How long someone
    talks before it counts, so a cough or a noise does not. 0 to 0.96 seconds. Left
    out, it is 0. `ultravox.interruptMinSpeechSecs`: Ultravox: Speech needed to
    interrupt. How long the caller must talk over the agent. 0 to 1.92 seconds. Left
    out, it is 0.09. `ultravox.speechLevel`: Ultravox: Sound level that counts as
    speech. From 0 to 1. Raise it where there is background noise. 0.1 to 1. Left
    out, it is 0.2. `rimePrism.speechEagerness`: Rime Prism: Response timing. How
    soon the agent starts to reply when the caller pauses. "auto" is Auto: Balanced,
    and waits longer with a caller who keeps going after a pause. "high" is Quick:
    Replies sooner during a pause. Suits short answers, such as yes or no. "medium"
    is Balanced: Replies when the caller sounds done. "low" is Patient: Gives
    callers more time to finish, such as an order number read in groups. Left out,
    it is "auto". `rimePrism.stopSecs`: Rime Prism: Pause before replying. The quiet
    that must pass before the agent may reply. 0 to 5 seconds. Left out, it is the
    model's own default. `rimePrism.maxSilenceSecs`: Rime Prism: Longest pause. How
    long the agent waits when the caller sounds unfinished. 1 to 10 seconds. Left
    out, it is 5. `rimePrism.interruptMinWords`: Rime Prism: Words needed to
    interrupt. How many words the caller must say over the agent. 1 to 10 words.
    Left out, it is 1. `rimePrism.interruptPhrases`: Rime Prism: Words that always
    interrupt. One of these stops the agent, however short. Up to 100 phrases of 40
    characters each. Left out, there are none. `rimePrism.neverInterruptPhrases`:
    Rime Prism: Words that never interrupt. The agent talks through these. Up to 100
    phrases of 40 characters each. Left out, there are none.
    `rimePrism.replyOpener`: Rime Prism: After an interruption. How the reply opens
    once the caller has stopped the agent. "none" is Straight away: Goes straight to
    the reply. "auto" is A short word: Opens with a word such as "Okay" or "Hmm".
    Left out, it is "none". `phonic.speechEagerness`: Phonic: Response timing. How
    soon the agent starts to reply when the caller pauses. "high" is Quick: Replies
    sooner during a pause. Suits short answers, such as yes or no. "medium" is
    Balanced: Replies when the caller sounds done. "relaxed" is Relaxed: Waits a
    little longer than Balanced. "measured" is Measured: Waits longer than Relaxed,
    and less than Patient. "low" is Patient: Gives callers more time to finish, such
    as an order number read in groups. "lowest" is Very patient: Waits the longest.
    Left out, it is "medium". `phonic.interruptMinWords`: Phonic: Words needed to
    interrupt. How many words the caller must say over the agent. 1 to 10 words.
    Left out, it is 1. `deepgramFlux.endCertainty`: Flux: Certainty before replying.
    How sure the model must be that the caller has finished. Higher waits longer.
    0.5 to 0.95. Left out, it is 0.7. `deepgramFlux.maxSilenceSecs`: Flux: Longest
    pause. How long the agent waits when the caller sounds unfinished. 0.5 to 10
    seconds. Left out, it is 5. `speechmaticsAgent.stopSecs`: Linden 1: Pause before
    replying. The quiet that must pass before the agent may reply. 0.2 to 3 seconds.
    Left out, it is 0.2. `soniox.endReadiness`: Soniox v6: Readiness to end a turn.
    Above 0 replies sooner. Below 0 waits longer for callers who pause. -1 to 1.
    Left out, it is 0. `soniox.maxSilenceSecs`: Soniox v6: Longest pause. How long
    the agent waits when the caller sounds unfinished. 0.5 to 3 seconds. Left out,
    it is 2. `soniox.endSooner`: Soniox v6: End the turn sooner. Saves time on the
    last words, so more of them may be misheard. It works against a readiness below
    0. "none" is No: Takes the usual time over the last words. "little" is A little:
    Replies a little sooner. A few more words may be misheard. "more" is More:
    Replies sooner. More words may be misheard. "most" is Most: Replies as soon as
    it can. The most words may be misheard. Left out, it is "none".
    `aircaps.speechEagerness`: AirCaps Live-1: Response timing. How soon the agent
    starts to reply when the caller pauses. "high" is Quick: Replies sooner during a
    pause. Suits short answers, such as yes or no. "medium" is Balanced: Replies
    when the caller sounds done. "low" is Patient: Gives callers more time to
    finish, such as an order number read in groups. Left out, it is "medium".
    `aircaps.endCertainty`: AirCaps Live-1: Certainty before replying. How sure the
    model must be that the caller has finished. Higher waits longer. 0.2 to 0.9.
    Left out, it is the model's own default. `aircaps.stopSecs`: AirCaps Live-1:
    Pause before replying. The quiet that must pass before the agent may reply. 0 to
    1 second. Left out, it is the model's own default. `aircaps.maxSilenceSecs`:
    AirCaps Live-1: Longest pause. How long the agent waits when the caller sounds
    unfinished. 0.5 to 5 seconds. Left out, it is 2.56. `aircaps.speechLevel`:
    AirCaps Live-1: Sound level that counts as speech. From 0 to 1. Raise it where
    there is background noise. 0.3 to 0.9. Left out, it is the model's own default.
    Replaces every entry; null clears them all.
    """

    vad_max_silence_secs: Annotated[Optional[float], PropertyInfo(alias="vadMaxSilenceSecs")]

    vad_start_secs: Annotated[Optional[float], PropertyInfo(alias="vadStartSecs")]

    vad_stop_secs: Annotated[Optional[float], PropertyInfo(alias="vadStopSecs")]

    voice_isolation_mode: Annotated[Optional[Literal["OFF", "ON"]], PropertyInfo(alias="voiceIsolationMode")]

    voice_isolation_provider: Annotated[Optional[Literal["NEARFIELD"]], PropertyInfo(alias="voiceIsolationProvider")]

    while_tool_runs_after_seconds: Annotated[Optional[int], PropertyInfo(alias="whileToolRunsAfterSeconds")]

    while_tool_runs_message: Annotated[Optional[str], PropertyInfo(alias="whileToolRunsMessage")]

    while_tool_runs_mode: Annotated[
        Optional[Literal["MODEL_DECIDES", "SAY_NOTHING", "SPEAK_TEXT"]], PropertyInfo(alias="whileToolRunsMode")
    ]


class Stt(TypedDict, total=False):
    """
    With `provider: roark` only. The transcriber the agent hears with. The one
    recommended for the agent's industry when omitted. `GET /v1/agent/options` lists
    them.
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
    With `provider: roark` only. The voice the agent speaks with. When omitted along
    with `voice`, a voice on the model recommended for the agent's industry. `GET
    /v1/agent/options` lists the voices.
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


class AgentCreateParams(TypedDict, total=False):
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
    """What the agent handles. Simulation setup tests each one."""

    custom_id: Annotated[Optional[str], PropertyInfo(alias="customId")]
    """Custom identifier for the agent. Must be unique in the project."""

    description: Optional[str]
    """Description of the agent"""

    endpoint: Optional[Endpoint]
    """
    The phone number Roark calls to test the agent. Not for `provider: roark`: Roark
    already reaches that agent.
    """

    greeting: Optional[str]
    """With `provider: roark` only. The line the agent opens a conversation with."""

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
    The industry the agent serves. With `provider: roark` it also picks the models
    recommended for whichever of `stt`, `llm` and `tts` you leave out.
    """

    industry_description: Annotated[Optional[str], PropertyInfo(alias="industryDescription")]
    """
    The industry in your own words, when none of the listed ones fits. Use it with
    industry OTHER.
    """

    job_description: Annotated[Optional[str], PropertyInfo(alias="jobDescription")]
    """
    With `provider: roark` only. What the agent should do, in plain sentences. When
    you send no `prompt`, Roark writes the prompt and the greeting from it, which
    can take up to a minute. It is also the agent's description unless you send one.
    """

    knowledge_bases: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="knowledgeBases")]
    """
    With `provider: roark` only. The ids of the project's knowledge bases the agent
    answers from.
    """

    language: Optional[str]
    """
    With `provider: roark` only. The language the agent speaks, as ISO 639-1, for
    example en.
    """

    llm: Optional[Llm]
    """
    With `provider: roark` only. The text model the agent thinks with. The one
    recommended for the agent's industry when omitted. `GET /v1/agent/options` lists
    them.
    """

    modalities: Optional[List[Literal["voice", "chat", "call"]]]
    """
    With `provider: roark` only. Whether the agent talks by voice, in chats, or
    both: `voice`, `chat`. Left out, both, or voice alone when its `llm` cannot run
    a chat (chats run on OPENAI and ANTHROPIC models) or its `template` starts with
    voice.
    """

    prompt: Optional[str]
    """
    The agent's system prompt. With `provider: roark` it is the prompt the agent
    runs, word for word without the blank space around it, at most 100,000
    characters. Otherwise Roark keeps it for reference.
    """

    provider: Literal["roark", "custom"]
    """
    Who runs the agent. `roark`: Roark does, and its first version is live once it
    is created. `custom`, or left out: you do, and Roark tests and monitors it. To
    add agents from a voice platform you already use, connect that platform instead.
    """

    set_up_metrics: Annotated[bool, PropertyInfo(alias="setUpMetrics")]
    """
    With `provider: roark` only. Turn on Roark's starter metrics for the agent's
    live calls. Off by default, and billed for each call they run on. It creates a
    metric policy you can change or delete, for this agent, or for every agent when
    this is the project's first. A project gets one: when it already had it, nothing
    is added. It needs the 'metric:create' permission and is refused with 403
    without it.
    """

    set_up_tests: Annotated[bool, PropertyInfo(alias="setUpTests")]
    """
    Set up the agent's tests once it is created. Off by default. With `provider:
    roark` the tests run by voice, so an agent that takes only chats is refused with
    400. Roark reads the agent's prompt, description and website and writes flows,
    checks and a run plan, usually within a few minutes. It places no calls to the
    agent, so no call minutes are charged. Writing the tests uses a small amount of
    credit. To have Roark call the agent to explore it afterwards, request a
    resource generation (POST /v1/simulation/generations/resources) with explore
    enabled. It needs the 'simulation:create' and 'metric:create' permissions. For a
    key without them, a connected agent is created without its tests and `provider:
    roark` is refused with 403.
    """

    settings: Optional[Setting]
    """
    With `provider: roark` only. Every other setting of the agent's first version,
    such as sub-agents, handoffs, fallback models, turn taking and limits. A setting
    sent both here and in its own field above is refused. When `subAgents` is sent
    it must include `main`, and whatever `main` leaves empty comes from the fields
    above.
    """

    stt: Optional[Stt]
    """
    With `provider: roark` only. The transcriber the agent hears with. The one
    recommended for the agent's industry when omitted. `GET /v1/agent/options` lists
    them.
    """

    template: Optional[Literal["HOME_ASSISTANT"]]
    """
    With `provider: roark` only. Build from a template. HOME_ASSISTANT: a voice
    assistant for a device at home, such as a Raspberry Pi with a wake word. The
    agent runs a fixed starter prompt, or the `prompt` you send, with no opening
    line unless you send a `greeting`. It gets industry OTHER and the device tools
    get_time and get_weather as its own tools. It takes voice alone unless you send
    `modalities`, because device tools do not run in chats. It replaces `industry`
    and `industryDescription`, and its prompt is not written from `jobDescription`
    or `websiteUrl`.
    """

    tools: Optional[SequenceNotStr[str]]
    """With `provider: roark` only. The ids of the project's tools the agent can call."""

    tts: Optional[Tt]
    """
    With `provider: roark` only. The voice the agent speaks with. When omitted along
    with `voice`, a voice on the model recommended for the agent's industry. `GET
    /v1/agent/options` lists the voices.
    """

    voice: Optional[str]
    """
    With `provider: roark` only. The display name of the voice. A prompt Roark
    writes matches its delivery to it. Choose the voice itself with `tts`.
    """

    website_url: Annotated[Optional[str], PropertyInfo(alias="websiteUrl")]
    """
    The business's website. Simulation setup reads it, and so does Roark when it
    writes the agent's prompt.
    """

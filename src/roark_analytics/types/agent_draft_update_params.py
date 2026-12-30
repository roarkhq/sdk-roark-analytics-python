# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "AgentDraftUpdateParams",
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
    "SettingTurnTakingElevenRealtime",
    "SettingTurnTakingOpenaiLive",
    "SettingTurnTakingRoark",
]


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


class SettingTurnTakingElevenRealtime(TypedDict, total=False):
    detector: Literal["roark", "model"]


class SettingTurnTakingOpenaiLive(TypedDict, total=False):
    detector: Literal["roark", "model"]

    speech_eagerness: Annotated[Literal["high", "medium", "low"], PropertyInfo(alias="speechEagerness")]


class SettingTurnTakingRoark(TypedDict, total=False):
    interrupt_min_speech_secs: Annotated[float, PropertyInfo(alias="interruptMinSpeechSecs")]

    interrupt_min_words: Annotated[int, PropertyInfo(alias="interruptMinWords")]

    interrupt_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="interruptPhrases")]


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
    Replaces every entry; null clears them all.
    """

    aircaps: Dict[str, object]

    deepgram_flux: Annotated[Dict[str, object], PropertyInfo(alias="deepgramFlux")]

    eleven_realtime: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="elevenRealtime")]

    gemini_live: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="geminiLive")]

    grok_voice: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="grokVoice")]

    nova_sonic: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="novaSonic")]

    openai_live: Annotated[SettingTurnTakingOpenaiLive, PropertyInfo(alias="openaiLive")]

    openai_realtime: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="openaiRealtime")]

    phonic: SettingTurnTakingElevenRealtime

    rime_prism: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="rimePrism")]

    roark: SettingTurnTakingRoark

    smallest_hydra: Annotated[SettingTurnTakingElevenRealtime, PropertyInfo(alias="smallestHydra")]

    smallest_pulse: Annotated[Dict[str, object], PropertyInfo(alias="smallestPulse")]

    soniox: Dict[str, object]

    speechmatics_agent: Annotated[Dict[str, object], PropertyInfo(alias="speechmaticsAgent")]

    ultravox: SettingTurnTakingElevenRealtime


class Setting(TypedDict, total=False):
    """
    The settings to change. Omitted settings stay as they are; null clears one to
    the runtime default. subAgents replaces every speaker, model configs included,
    and must include `main`; in a model config, omitted fields use the runtime
    default. A speaker's actions go in its `systemPrompt` as tokens:
    `#{press_keys:1w2#}` presses keys on the keypad (`w` waits), `#{caller_keys:1}`
    is the caller pressing keys, `#{end_call}` ends the call,
    `#{tool:<toolDefinitionId>}` calls a bound tool, and `@{agent:<key>}` hands off.
    A speaker's `tools` are custom, calendar and MCP tools only: binding the
    built-in dtmf, end_call or handoff tool stops the draft from publishing.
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
    Replaces every entry; null clears them all.
    """

    vad_max_silence_secs: Annotated[Optional[float], PropertyInfo(alias="vadMaxSilenceSecs")]

    vad_start_secs: Annotated[Optional[float], PropertyInfo(alias="vadStartSecs")]

    vad_stop_secs: Annotated[Optional[float], PropertyInfo(alias="vadStopSecs")]

    while_tool_runs_after_seconds: Annotated[Optional[int], PropertyInfo(alias="whileToolRunsAfterSeconds")]

    while_tool_runs_message: Annotated[Optional[str], PropertyInfo(alias="whileToolRunsMessage")]

    while_tool_runs_mode: Annotated[
        Optional[Literal["MODEL_DECIDES", "SAY_NOTHING", "SPEAK_TEXT"]], PropertyInfo(alias="whileToolRunsMode")
    ]


class AgentDraftUpdateParams(TypedDict, total=False):
    settings: Required[Setting]
    """
    The settings to change. Omitted settings stay as they are; null clears one to
    the runtime default. subAgents replaces every speaker, model configs included,
    and must include `main`; in a model config, omitted fields use the runtime
    default. A speaker's actions go in its `systemPrompt` as tokens:
    `#{press_keys:1w2#}` presses keys on the keypad (`w` waits), `#{caller_keys:1}`
    is the caller pressing keys, `#{end_call}` ends the call,
    `#{tool:<toolDefinitionId>}` calls a bound tool, and `@{agent:<key>}` hands off.
    A speaker's `tools` are custom, calendar and MCP tools only: binding the
    built-in dtmf, end_call or handoff tool stops the draft from publishing.
    """

    expected_revision: Annotated[int, PropertyInfo(alias="expectedRevision")]
    """
    The draft's revision when you read it. When sent, the edit is refused if the
    draft changed since; when omitted, it applies on top of the latest edit.
    """

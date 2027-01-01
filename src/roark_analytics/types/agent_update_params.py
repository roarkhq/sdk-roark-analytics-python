# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "AgentUpdateParams",
    "AgentKnowledgeBasePin",
    "AgentToolPin",
    "Autoimprove",
    "Llm",
    "Setting",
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


class AgentKnowledgeBasePin(TypedDict, total=False):
    """A knowledge base, held at one copy of its content."""

    knowledge_base_id: Required[Annotated[str, PropertyInfo(alias="knowledgeBaseId")]]
    """The knowledge base's id."""

    pinned_content_hash: Annotated[Optional[str], PropertyInfo(alias="pinnedContentHash")]
    """
    The copy of its content the agent reads. Null or left out moves it to the
    newest.
    """


class AgentToolPin(TypedDict, total=False):
    """A tool, held at one of its versions."""

    tool_definition_id: Required[Annotated[str, PropertyInfo(alias="toolDefinitionId")]]
    """The tool's id."""

    pinned_version: Annotated[Optional[int], PropertyInfo(alias="pinnedVersion")]
    """The version of the tool the agent runs. Null or left out moves it to the latest."""


class Autoimprove(TypedDict, total=False):
    """
    What Roarky may change on the agent, and how far it takes a fix by itself. A
    field left out stays as it is.
    """

    autopilot: Optional[Literal["FIX_AND_GO_LIVE", "PREPARE", "OFF"]]
    """
    What Roarky does by itself when it finds a serious issue with the agent.
    FIX_AND_GO_LIVE: Roarky starts fixes on serious issues by itself and puts a
    small prompt change live, tested first unless autopilotGoLive says otherwise;
    PREPARE: Roarky starts, writes and tests fixes by itself, and each waits for
    someone to apply it; OFF: no fix starts by itself, and starting one yourself
    still works. Only small prompt changes to an agent built on Roark, and not
    managed by config as code, ever go live by themselves. Null goes back to the
    project's default. FIX_AND_GO_LIVE is refused with 400 `autopilot_not_offered`
    on an agent whose fixes always wait for someone to apply them.
    """

    autopilot_go_live: Annotated[
        Optional[Literal["TEST_THEN_DEPLOY", "DEPLOY_THEN_TEST", "DEPLOY_SKIP_TESTS"]],
        PropertyInfo(alias="autopilotGoLive"),
    ]
    """
    How a fix that Roarky starts by itself on the agent goes live, while autopilot
    is FIX_AND_GO_LIVE. TEST_THEN_DEPLOY: the fix is tested, and goes live by itself
    when it passes; DEPLOY_THEN_TEST: the fix goes live as soon as it is written and
    is tested on the live agent, and Roarky rolls it back if the test fails;
    DEPLOY_SKIP_TESTS: the fix goes live as soon as it is written, with no test of
    its own and no test conversations used. It covers small prompt changes; any
    other fix is tested and waits for someone to apply it. With any other autopilot
    the choice is kept and changes nothing. `goLive` is the same choice for the
    fixes a person starts. Null goes back to testing first. Any choice is refused
    with 400 `autopilot_not_offered` on an agent whose fixes always wait for someone
    to apply them.
    """

    go_live: Annotated[
        Optional[Literal["TEST_THEN_DEPLOY", "DEPLOY_THEN_TEST", "DEPLOY_SKIP_TESTS"]], PropertyInfo(alias="goLive")
    ]
    """
    How a fix that a person starts on the agent goes live. TEST_THEN_DEPLOY: the fix
    is tested, and goes live by itself when it passes; DEPLOY_THEN_TEST: the fix
    goes live as soon as it is written and is tested on the live agent, and Roarky
    rolls it back if the test fails; DEPLOY_SKIP_TESTS: the fix goes live as soon as
    it is written, with no test of its own and no test conversations used. It covers
    small prompt changes to an agent built on Roark and not managed by config as
    code; any other fix waits for someone to apply it. A fix started with an API key
    always waits. Null goes back to waiting for someone to apply it. Any choice is
    refused with 400 `autopilot_not_offered` on an agent whose fixes always wait for
    someone to apply them.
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
    message, end phrases and timeouts, and what the agent says while a tool runs;
    TRANSCRIBER: the transcriber that hears the caller, with its key terms;
    LLM_MODEL: the language model, with its temperature and token limit; VOICE: the
    voice the agent speaks in, with its speed and stability; LANGUAGE: the language
    the agent listens and speaks in; TURN_TAKING: when the agent replies and whether
    callers can interrupt; SUB_AGENTS: the sub-agents the agent hands a conversation
    to, and when; TOOLS: the tools the agent can use during a conversation; OTHER:
    any other setting of an agent Roark connects to. Replaces the agent's list: send
    every part you keep, and [] to let Roarky change everything.
    """


class Llm(TypedDict, total=False):
    """
    For an agent Roark runs only. The text model the main agent thinks with, and the
    one chats run on. Another model keeps the tuning it supports: see
    `update.modelSwitch`. Null is taken only where it is what you read.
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
    For an agent Roark runs only. Any other setting, such as sub-agents, fallback
    models, turn taking and limits. Each one you send is replaced and the others
    stay; null uses the default. `subAgents` replaces every speaker, so send all of
    them, `main` included. A setting with a field of its own above can be sent in
    either place; two different changes to it are refused.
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

    knowledge_bases: Annotated[Iterable[AgentKnowledgeBasePin], PropertyInfo(alias="knowledgeBases")]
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
    For an agent Roark runs only. The transcriber the main agent hears with. Another
    model keeps the tuning it supports: see `update.modelSwitch`. Null is taken only
    where it is what you read.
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
    For an agent Roark runs only. The voice the main agent speaks with. Another
    model keeps the tuning it supports: see `update.modelSwitch`. Null is taken only
    where it is what you read.
    """

    provider: Required[
        Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]
    ]
    """Text-to-speech provider, for example ELEVENLABS"""

    voice_id: Required[Annotated[str, PropertyInfo(alias="voiceId")]]
    """The provider's id for the voice"""

    model: Optional[str]
    """
    The provider's voice model. Left out, the agent keeps the one it has, or takes
    the current one of a new provider.
    """


class AgentUpdateParams(TypedDict, total=False):
    add_knowledge_bases: Annotated[List[Union[str, AgentKnowledgeBasePin]], PropertyInfo(alias="addKnowledgeBases")]
    """
    For an agent Roark runs only. Knowledge bases to give the agent, keeping the
    ones it has. Not together with `knowledgeBases`. An id alone keeps the version
    the agent already has of it, and starts a new one on the latest.
    """

    add_tools: Annotated[List[Union[str, AgentToolPin]], PropertyInfo(alias="addTools")]
    """
    For an agent Roark runs only. Tools to give the main agent, keeping the ones it
    has. Not together with `tools`. An id alone keeps the version the agent already
    has of it, and starts a new one on the latest.
    """

    autoimprove: Autoimprove
    """
    What Roarky may change on the agent, and how far it takes a fix by itself. A
    field left out stays as it is.
    """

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
    """Custom identifier for the agent. Must be unique in the project. Null clears it."""

    description: Optional[str]
    """Description of the agent"""

    expected_live_version_id: Annotated[Optional[str], PropertyInfo(alias="expectedLiveVersionId")]
    """
    For an agent Roark runs only. The `liveVersion.id` you read. When sent, a change
    to the settings is refused with 409 `agent_live_version_changed` if another
    version went live since. A request that changes no setting is not refused.
    """

    greeting: Optional[str]
    """
    For an agent Roark runs only. The line the agent opens a conversation with. Null
    leaves the opening to the default.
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
    """The industry the agent serves."""

    industry_description: Annotated[Optional[str], PropertyInfo(alias="industryDescription")]
    """
    The industry in your own words, when none of the listed ones fits. Use it with
    industry OTHER.
    """

    knowledge_bases: Annotated[Optional[List[Union[str, AgentKnowledgeBasePin]]], PropertyInfo(alias="knowledgeBases")]
    """
    For an agent Roark runs only. The knowledge bases the agent answers from.
    Replaces the list: send [] to remove them all. An id alone keeps the version the
    agent already has of it, and starts a new one on the latest. Null is taken only
    where it is what you read.
    """

    language: Optional[str]
    """
    For an agent Roark runs only. The language the agent speaks, as ISO 639-1, for
    example en. Null uses the default.
    """

    llm: Optional[Llm]
    """
    For an agent Roark runs only. The text model the main agent thinks with, and the
    one chats run on. Another model keeps the tuning it supports: see
    `update.modelSwitch`. Null is taken only where it is what you read.
    """

    modalities: Optional[List[Literal["voice", "chat", "call"]]]
    """
    For an agent Roark runs only. Whether the agent talks by voice, in chats, or
    both: `voice`, `chat`. Null is taken only where it is what you read.
    """

    name: str
    """Name of the agent"""

    prompt: Optional[str]
    """
    The agent's system prompt. For an agent Roark runs it is the main agent's, at
    most 100,000 characters. Otherwise Roark keeps it for reference. Null is taken
    only where it is what you read.
    """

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
    Who runs the agent. It cannot be changed: leave it out, or send it back as you
    read it.
    """

    remove_knowledge_bases: Annotated[SequenceNotStr[str], PropertyInfo(alias="removeKnowledgeBases")]
    """
    For an agent Roark runs only. The ids of knowledge bases to take from the agent.
    One it does not have is ignored. Not together with `knowledgeBases`.
    """

    remove_tools: Annotated[SequenceNotStr[str], PropertyInfo(alias="removeTools")]
    """
    For an agent Roark runs only. The ids of tools to take from the main agent. One
    it does not have is ignored. Not together with `tools`.
    """

    save_as_draft: Annotated[Optional[bool], PropertyInfo(alias="saveAsDraft")]
    """
    For an agent Roark runs only. Save the settings on the agent's draft instead of
    making them live. The name, the description and the other fields that have no
    versions are saved at once either way. A value the live version already has is
    not a change, so a draft that holds another one keeps it and `update.draft.kept`
    names it. Off by default.
    """

    settings: Optional[Setting]
    """
    For an agent Roark runs only. Any other setting, such as sub-agents, fallback
    models, turn taking and limits. Each one you send is replaced and the others
    stay; null uses the default. `subAgents` replaces every speaker, so send all of
    them, `main` included. A setting with a field of its own above can be sent in
    either place; two different changes to it are refused.
    """

    stt: Optional[Stt]
    """
    For an agent Roark runs only. The transcriber the main agent hears with. Another
    model keeps the tuning it supports: see `update.modelSwitch`. Null is taken only
    where it is what you read.
    """

    summary: Optional[str]
    """For an agent Roark runs only. What changed, kept on the new version."""

    tools: Optional[List[Union[str, AgentToolPin]]]
    """
    For an agent Roark runs only. The project's tools the main agent can call.
    Replaces the list: send [] to remove them all. An id alone keeps the version the
    agent already has of it, and starts a new one on the latest. Null is taken only
    where it is what you read.
    """

    tts: Optional[Tt]
    """
    For an agent Roark runs only. The voice the main agent speaks with. Another
    model keeps the tuning it supports: see `update.modelSwitch`. Null is taken only
    where it is what you read.
    """

    website_url: Annotated[Optional[str], PropertyInfo(alias="websiteUrl")]
    """The business's website. Simulation setup reads it."""

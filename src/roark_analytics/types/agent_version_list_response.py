# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "AgentVersionListResponse",
    "AgentCascadeModelConfig",
    "AgentCascadeModelConfigLlm",
    "AgentCascadeModelConfigStt",
    "AgentCascadeModelConfigTt",
    "AgentSpeechToSpeechModelConfig",
    "AgentSpeechToSpeechModelConfigSpeechToSpeech",
    "Data",
    "DataIssue",
    "DataKnowledgeBase",
    "DataSubAgent",
    "DataSubAgentHandoff",
    "DataSubAgentTool",
    "DataTurnTaking",
    "DataTurnTakingElevenRealtime",
    "DataTurnTakingOpenaiLive",
    "DataTurnTakingRoark",
    "Pagination",
]


class DataKnowledgeBase(BaseModel):
    """A knowledge base the agent answers from."""

    byte_size: Optional[int] = FieldInfo(alias="byteSize")
    """
    The size of the copy this version reads, in bytes. Null when there is no copy to
    read yet.
    """

    index_failed: bool = FieldInfo(alias="indexFailed")
    """
    Writing the search index of that copy failed. Saving or uploading the knowledge
    base again retries it.
    """

    indexed: bool
    """
    Whether the copy this version reads can be searched yet. The agent searches
    every knowledge base when it needs to, and a version publishes only once each
    one can be searched.
    """

    knowledge_base_id: str = FieldInfo(alias="knowledgeBaseId")
    """The knowledge base."""

    newer_copy_available: bool = FieldInfo(alias="newerCopyAvailable")
    """
    The knowledge base was edited after this version was pinned to it. Publishing
    again with pinnedContentHash omitted moves the agent to the newer copy.
    """

    pinned_content_hash: Optional[str] = FieldInfo(alias="pinnedContentHash")
    """
    The copy of its content this version reads (its contentHash then). Null on a
    draft that follows the latest copy; publishing pins it.
    """


class DataSubAgentHandoff(BaseModel):
    description: str
    """When to hand off, in the words the model is given."""

    history: Literal["SHARED", "NONE"]
    """SHARED: the new speaker hears the conversation so far. NONE: it starts fresh."""

    note: Optional[str]
    """Added to the new speaker's prompt at the handoff, such as a warm-transfer brief."""

    once: bool
    """At most once per call."""

    to: str
    """The key of the sub-agent that takes over; `main` for the main agent."""


class AgentCascadeModelConfigLlm(BaseModel):
    """A text model. Null settings use the default."""

    max_tokens: Optional[int] = FieldInfo(alias="maxTokens")

    model: str
    """Any text model id the provider accepts."""

    provider: Literal[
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

    temperature: Optional[float]
    """0 to 2."""


class AgentCascadeModelConfigStt(BaseModel):
    """A transcriber. Null settings use the default."""

    endpointing_ms: Optional[int] = FieldInfo(alias="endpointingMs")
    """How long the transcriber waits before it ends a turn."""

    keyterms: List[str]
    """Words and phrases the transcriber should listen for."""

    model: str
    """Any transcriber model id the provider accepts."""

    provider: Literal[
        "DEEPGRAM", "OPENAI_WHISPER", "SPEECHMATICS", "ASSEMBLYAI", "ELEVENLABS", "SONIOX", "SMALLEST", "AIRCAPS"
    ]

    smart_format: Optional[bool] = FieldInfo(alias="smartFormat")

    turn_detection: Optional[Literal["pipeline", "provider"]] = FieldInfo(alias="turnDetection")
    """
    Who decides when the caller has finished: `pipeline` for Roark, `provider` for a
    transcriber that can. Null uses the default of the model. Changing `stt` to
    another model puts it back to null.
    """


class AgentCascadeModelConfigTt(BaseModel):
    """A voice. Null settings use the default."""

    model: str
    """Any voice model id the provider accepts."""

    provider: Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]

    similarity_boost: Optional[float] = FieldInfo(alias="similarityBoost")
    """0 to 1, ElevenLabs."""

    speed: Optional[float]
    """0.5 to 2."""

    stability: Optional[float]
    """0 to 1, ElevenLabs."""

    voice_id: str = FieldInfo(alias="voiceId")
    """Any voice id the provider accepts, including your own voices."""


class AgentCascadeModelConfig(BaseModel):
    """
    A transcriber, a text model and a voice. A component that fails during a call
    moves to its next entry; the others stay.
    """

    llm: List[AgentCascadeModelConfigLlm]
    """One to three text models, in the order a call tries them."""

    stt: List[AgentCascadeModelConfigStt]
    """One to three transcribers, in the order a call tries them."""

    tts: List[AgentCascadeModelConfigTt]
    """One to three voices, in the order a call tries them."""

    type: Literal["CASCADE"]


class AgentSpeechToSpeechModelConfigSpeechToSpeech(BaseModel):
    """
    A model that hears the caller and speaks with its own voice. Null settings use
    the default.
    """

    backend_model: Optional[str] = FieldInfo(alias="backendModel")
    """OpenAI Live models only: the text model they delegate to."""

    backend_reasoning_effort: Optional[Literal["low", "medium", "high"]] = FieldInfo(alias="backendReasoningEffort")
    """OpenAI Live models only: how hard that text model reasons."""

    max_output_tokens: Optional[int] = FieldInfo(alias="maxOutputTokens")

    model: str
    """Any speech-to-speech model id the provider accepts."""

    provider: Literal[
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

    temperature: Optional[float]
    """0 to 2."""

    voice: Optional[str]
    """The model's own voice."""


class AgentSpeechToSpeechModelConfig(BaseModel):
    """One model that hears the caller and speaks with its own voice."""

    speech_to_speech: AgentSpeechToSpeechModelConfigSpeechToSpeech = FieldInfo(alias="speechToSpeech")
    """
    A model that hears the caller and speaks with its own voice. Null settings use
    the default.
    """

    type: Literal["SPEECH_TO_SPEECH"]


class DataSubAgentTool(BaseModel):
    pinned_version: Optional[int] = FieldInfo(alias="pinnedVersion")
    """The tool version the agent runs; null runs the tool's latest declared version."""

    tool_definition_id: str = FieldInfo(alias="toolDefinitionId")


class DataSubAgent(BaseModel):
    """
    A speaker in the conversation. A sub-agent without model configs runs on the
    main agent's.
    """

    handoffs: List[DataSubAgentHandoff]

    is_initial: bool = FieldInfo(alias="isInitial")
    """The call opens as this sub-agent instead of the main agent."""

    key: str
    """`main` for the main agent; otherwise letters, digits, `_` or `-`."""

    model_configs: List[Union[AgentCascadeModelConfig, AgentSpeechToSpeechModelConfig]] = FieldInfo(
        alias="modelConfigs"
    )
    """
    Up to three, in the order a call tries them. Empty on a sub-agent: it runs on
    the main agent's. The main agent needs one.
    """

    name: Optional[str]
    """How the agent refers to this speaker."""

    system_prompt: Optional[str] = FieldInfo(alias="systemPrompt")
    """
    The speaker's prompt. Actions go in it as tokens: `#{press_keys:1w2#}` presses
    keys on the keypad (`w` waits), `#{caller_keys:1}` is the caller pressing keys,
    `#{end_call}` ends the call, `#{tool:<toolDefinitionId>}` calls a bound tool,
    and `@{agent:<key>}` hands off to a sub-agent.
    """

    tools: List[DataSubAgentTool]
    """
    The custom, calendar and MCP tools the speaker can call. Built-in tools are not
    bound here: write a `#{press_keys:...}` action in the prompt for the keypad, set
    `endDetectionReasons` to end calls, and use `handoffs` to hand off. A bound
    dtmf, end_call or handoff tool is refused.
    """


class DataTurnTakingElevenRealtime(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None


class DataTurnTakingOpenaiLive(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    speech_eagerness: Optional[Literal["high", "medium", "low"]] = FieldInfo(alias="speechEagerness", default=None)


class DataTurnTakingRoark(BaseModel):
    interrupt_min_speech_secs: Optional[float] = FieldInfo(alias="interruptMinSpeechSecs", default=None)

    interrupt_min_words: Optional[int] = FieldInfo(alias="interruptMinWords", default=None)

    interrupt_phrases: Optional[List[str]] = FieldInfo(alias="interruptPhrases", default=None)


class DataTurnTaking(BaseModel):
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
    finish, such as an order number read in groups. Left out, it is "medium". Null
    sets nothing.
    """

    aircaps: Optional[Dict[str, object]] = None

    deepgram_flux: Optional[Dict[str, object]] = FieldInfo(alias="deepgramFlux", default=None)

    eleven_realtime: Optional[DataTurnTakingElevenRealtime] = FieldInfo(alias="elevenRealtime", default=None)

    gemini_live: Optional[DataTurnTakingElevenRealtime] = FieldInfo(alias="geminiLive", default=None)

    grok_voice: Optional[DataTurnTakingElevenRealtime] = FieldInfo(alias="grokVoice", default=None)

    nova_sonic: Optional[DataTurnTakingElevenRealtime] = FieldInfo(alias="novaSonic", default=None)

    openai_live: Optional[DataTurnTakingOpenaiLive] = FieldInfo(alias="openaiLive", default=None)

    openai_realtime: Optional[DataTurnTakingElevenRealtime] = FieldInfo(alias="openaiRealtime", default=None)

    phonic: Optional[DataTurnTakingElevenRealtime] = None

    rime_prism: Optional[DataTurnTakingElevenRealtime] = FieldInfo(alias="rimePrism", default=None)

    roark: Optional[DataTurnTakingRoark] = None

    smallest_hydra: Optional[DataTurnTakingElevenRealtime] = FieldInfo(alias="smallestHydra", default=None)

    smallest_pulse: Optional[Dict[str, object]] = FieldInfo(alias="smallestPulse", default=None)

    soniox: Optional[Dict[str, object]] = None

    speechmatics_agent: Optional[Dict[str, object]] = FieldInfo(alias="speechmaticsAgent", default=None)

    ultravox: Optional[DataTurnTakingElevenRealtime] = None


class DataIssue(BaseModel):
    """Something that stops a version from running."""

    field: str
    """The setting the issue is about."""

    message: str


class Data(BaseModel):
    """
    One version of a Roark-hosted agent's configuration. Null settings use the
    runtime default.
    """

    id: str

    agent_id: str = FieldInfo(alias="agentId")

    background_noise: Optional[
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
    ] = FieldInfo(alias="backgroundNoise")
    """A background preset."""

    background_noise_url: Optional[str] = FieldInfo(alias="backgroundNoiseUrl")
    """A custom background recording, instead of a preset."""

    background_noise_volume: Optional[float] = FieldInfo(alias="backgroundNoiseVolume")
    """0 to 1."""

    base_version_id: Optional[str] = FieldInfo(alias="baseVersionId")
    """The published version a draft started from."""

    call_max_duration_seconds: Optional[int] = FieldInfo(alias="callMaxDurationSeconds")

    call_silence_timeout_seconds: Optional[int] = FieldInfo(alias="callSilenceTimeoutSeconds")

    chat_inactivity_timeout_seconds: Optional[int] = FieldInfo(alias="chatInactivityTimeoutSeconds")

    chat_max_duration_seconds: Optional[int] = FieldInfo(alias="chatMaxDurationSeconds")

    created_at: str = FieldInfo(alias="createdAt")
    """ISO 8601."""

    created_by_id: Optional[str] = FieldInfo(alias="createdById")

    created_by_type: Literal["USER", "API", "CONFIG", "AUTOIMPROVE", "INTEGRATION", "SYSTEM"] = FieldInfo(
        alias="createdByType"
    )

    device_tool_source: Optional[Literal["AGENT", "DEVICE"]] = FieldInfo(alias="deviceToolSource")
    """
    Where a device conversation's device tools come from. `AGENT` (or null): the
    agent's own. `DEVICE`: the device sends its own as `tools` when it starts or
    connects the conversation, and they are used in place of the agent's.
    """

    end_call_goodbye_message: Optional[str] = FieldInfo(alias="endCallGoodbyeMessage")

    end_detection_phrases: List[str] = FieldInfo(alias="endDetectionPhrases")
    """
    Phrases that end the call when the caller says them, matched anywhere in what
    they say.
    """

    end_detection_reasons: List[str] = FieldInfo(alias="endDetectionReasons")
    """When the agent may decide to end the call itself."""

    first_message: Optional[str] = FieldInfo(alias="firstMessage")
    """What the agent says first, with firstMessageMode SPEAK_TEXT."""

    first_message_audio_url: Optional[str] = FieldInfo(alias="firstMessageAudioUrl")
    """The audio a call opens with, with firstMessageMode PLAY_AUDIO."""

    first_message_mode: Optional[Literal["SPEAK_TEXT", "PLAY_AUDIO", "WAIT_FOR_CALLER"]] = FieldInfo(
        alias="firstMessageMode"
    )

    idle_max_count: Optional[int] = FieldInfo(alias="idleMaxCount")

    idle_messages: List[str] = FieldInfo(alias="idleMessages")

    idle_timeout_seconds: Optional[int] = FieldInfo(alias="idleTimeoutSeconds")

    interruption_mode: Optional[Literal["ALLOW", "BLOCK"]] = FieldInfo(alias="interruptionMode")

    knowledge_bases: List[DataKnowledgeBase] = FieldInfo(alias="knowledgeBases")
    """The knowledge bases the agent answers from, in the order they were added."""

    language: Optional[str]
    """ISO 639-1, e.g. en."""

    modalities: List[Literal["voice", "chat"]]
    """
    Whether the agent talks by voice, in chats, or both: `voice`, `chat`. A new
    agent takes both, or voice alone when its model cannot run a chat or its
    template starts with voice.
    """

    published_at: Optional[str] = FieldInfo(alias="publishedAt")
    """ISO 8601."""

    published_by_id: Optional[str] = FieldInfo(alias="publishedById")

    published_by_type: Optional[Literal["USER", "API", "CONFIG", "AUTOIMPROVE", "INTEGRATION", "SYSTEM"]] = FieldInfo(
        alias="publishedByType"
    )

    revision: int
    """
    Increases with every edit to a draft. Send it back as expectedRevision when you
    publish.
    """

    rolled_back_from_version_id: Optional[str] = FieldInfo(alias="rolledBackFromVersionId")
    """Set when this version rolls the agent back to an older one."""

    status: Literal["DRAFT", "PUBLISHED", "DISCARDED"]
    """DRAFT while being edited, PUBLISHED once it has been live."""

    sub_agents: List[DataSubAgent] = FieldInfo(alias="subAgents")
    """The main agent (key `main`) first, then the sub-agents it can hand the call to."""

    summary: Optional[str]
    """What changed, written on publish."""

    turn_taking: Optional[DataTurnTaking] = FieldInfo(alias="turnTaking")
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
    finish, such as an order number read in groups. Left out, it is "medium". Null
    sets nothing.
    """

    turn_taking_in_use: Optional[
        Literal[
            "roark",
            "openaiLive",
            "openaiRealtime",
            "geminiLive",
            "grokVoice",
            "novaSonic",
            "ultravox",
            "elevenRealtime",
            "rimePrism",
            "phonic",
            "smallestHydra",
            "deepgramFlux",
            "speechmaticsAgent",
            "soniox",
            "smallestPulse",
            "aircaps",
        ]
    ] = FieldInfo(alias="turnTakingInUse")
    """
    Who decides when the caller has finished: `roark`, by the vad settings and its
    entry of `turnTaking`, else the model the agent runs on, by its entry of
    `turnTaking`. Read-only. Null while the agent has no model or takes only chats.
    """

    updated_at: str = FieldInfo(alias="updatedAt")
    """ISO 8601."""

    vad_max_silence_secs: Optional[float] = FieldInfo(alias="vadMaxSilenceSecs")
    """
    The longest silence the agent waits through when the caller sounds unfinished,
    never shorter than vadStopSecs. Null uses vadStopSecs when that is set, else the
    default.
    """

    vad_start_secs: Optional[float] = FieldInfo(alias="vadStartSecs")
    """Seconds of speech before it counts as the caller talking. Null uses the default."""

    vad_stop_secs: Optional[float] = FieldInfo(alias="vadStopSecs")
    """
    Seconds of silence before the agent checks whether the caller has finished. Null
    uses the default.
    """

    version_number: Optional[int] = FieldInfo(alias="versionNumber")
    """v1, v2, ... assigned on publish; null on a draft."""

    while_tool_runs_after_seconds: Optional[int] = FieldInfo(alias="whileToolRunsAfterSeconds")
    """How many seconds a tool runs before whileToolRunsMessage is said, 1 to 30."""

    while_tool_runs_message: Optional[str] = FieldInfo(alias="whileToolRunsMessage")
    """
    The line the agent says with whileToolRunsMode SPEAK_TEXT. A tool with a line of
    its own says that instead.
    """

    while_tool_runs_mode: Optional[Literal["MODEL_DECIDES", "SAY_NOTHING", "SPEAK_TEXT"]] = FieldInfo(
        alias="whileToolRunsMode"
    )
    """
    What the agent says on a call while a tool runs. `MODEL_DECIDES`: whatever its
    model says by itself. `SAY_NOTHING`: the model is kept quiet; some models can
    still say a few words of their own. `SPEAK_TEXT`: `whileToolRunsMessage` once a
    tool has run for `whileToolRunsAfterSeconds`, both then required. A choice the
    model of the agent does not have is refused. Null: the model decides on phone
    and web calls, and says nothing on a device where the model can be kept quiet.
    """

    issues: Optional[List[DataIssue]] = None
    """
    Why this version cannot run; empty when it can be published. Returned when
    reading one version.
    """


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class AgentVersionListResponse(BaseModel):
    data: List[Data]

    pagination: Pagination

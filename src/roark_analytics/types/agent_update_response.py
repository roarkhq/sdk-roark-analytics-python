# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "AgentUpdateResponse",
    "AgentCascadeModelConfig",
    "AgentCascadeModelConfigLlm",
    "AgentCascadeModelConfigStt",
    "AgentCascadeModelConfigTt",
    "AgentSpeechToSpeechModelConfig",
    "AgentSpeechToSpeechModelConfigSpeechToSpeech",
    "Data",
    "DataAutoimprove",
    "DataConfigSource",
    "DataDraft",
    "DataKnowledgeBase",
    "DataLiveVersion",
    "DataLlm",
    "DataSetting",
    "DataSettingKnowledgeBase",
    "DataSettingSubAgent",
    "DataSettingSubAgentHandoff",
    "DataSettingSubAgentTool",
    "DataSettingTurnTaking",
    "DataSettingTurnTakingAircap",
    "DataSettingTurnTakingDeepgramFlux",
    "DataSettingTurnTakingElevenRealtime",
    "DataSettingTurnTakingGeminiLive",
    "DataSettingTurnTakingNovaSonic",
    "DataSettingTurnTakingOpenaiRealtimeUnionMember0",
    "DataSettingTurnTakingOpenaiRealtimeUnionMember1",
    "DataSettingTurnTakingPhonic",
    "DataSettingTurnTakingRimePrism",
    "DataSettingTurnTakingRoark",
    "DataSettingTurnTakingSoniox",
    "DataSettingTurnTakingSpeechmaticsAgent",
    "DataSettingTurnTakingUltravox",
    "DataStt",
    "DataTt",
    "DataUpdate",
    "DataUpdateDraft",
    "DataUpdateModelSwitch",
    "DataUpdateModelSwitchSetting",
    "DataUpdateModelSwitchSettingKeep",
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
    managed by config as code, ever go live by themselves. Read: what applies to the
    agent, its own setting or else its project's default.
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
    small prompt changes to an agent built on Roark and not managed by config as
    code; any other fix waits for someone to apply it. A fix started with an API key
    always waits. Null while nobody has chosen: the fix waits for someone to apply
    it.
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
    any other setting of an agent Roark connects to. Read: the agent's own setting,
    else the project's default. Empty when Roarky may change everything, the
    default.
    """


class DataLiveVersion(BaseModel):
    """The version the agent runs. Null for an agent Roark does not host."""

    id: str
    """The version"""

    published_at: str = FieldInfo(alias="publishedAt")
    """When it went live, in ISO 8601 format"""

    version_number: int = FieldInfo(alias="versionNumber")
    """1 for the first version published, then 2 and up"""


class DataUpdateDraft(BaseModel):
    """
    What happened to the agent's draft. Null when it has none, or it was not
    involved.
    """

    kept: List[str]
    """
    Only with `saveAsDraft`: the settings you sent with the value that is already
    live, where the draft holds another. The draft kept its own. To change it, edit
    the draft.
    """

    outcome: Literal["SAVED", "CARRIED_FORWARD", "NEEDS_REVIEW", "UNCHANGED"]
    """
    SAVED: this update is on it. CARRIED_FORWARD: it now builds on the new version
    and keeps its own changes. NEEDS_REVIEW: the draft and the live version hold
    different changes to the settings in `review`, so it was left as it was and is
    behind the live version. UNCHANGED: nothing was saved on it, because it kept its
    own value of everything in `kept`.
    """

    review: List[str]
    """
    The settings that the draft and the live version both changed, to different
    values: the same list as `draft.needsReview`. It covers every version that went
    live since the draft was started, so when the draft was already behind it can
    name a setting this update did not send.
    """


class DataUpdateModelSwitchSettingKeep(BaseModel):
    path: str
    """Where it goes in an update"""

    value: Union[str, float, bool, List[str], None]
    """Null when the new model has a scale of its own: choose the value."""


class DataUpdateModelSwitchSetting(BaseModel):
    after: Optional[str]
    """The value in use now. Null when there is none."""

    before: Optional[str]
    """The value before. Null when there was none."""

    group: Literal["STAYS", "CHANGES", "NOT_ON"]
    """
    STAYS: works the same. CHANGES: the new model has the setting, and runs with
    something else, see `after`. NOT_ON: the new model does not have the setting.
    """

    keep: List[DataUpdateModelSwitchSettingKeep]
    """What to send to keep the setting. Empty when there is nothing to send."""

    model: Optional[str]
    """The new model this is about. Null when it is about none."""

    outcome: Literal["KEPT", "MOVED_TO_LIMIT", "DONE_BY_OTHER", "APPLIES_AGAIN", "NOT_USED", "DROPPED"]
    """
    KEPT: the same value. MOVED_TO_LIMIT: the nearest value the new model takes.
    DONE_BY_OTHER: done another way now, see `after`. APPLIES_AGAIN: a value saved
    earlier is in use again. NOT_USED: saved, with no effect. DROPPED: removed.
    """

    replaces: Optional[str]
    """The value saved for the new model before, when this one replaced it."""

    setting: str
    """The name of the setting"""


class DataUpdateModelSwitch(BaseModel):
    model: str
    """
    The new model, or all of them, joined with " + "
    """

    settings: List[DataUpdateModelSwitchSetting]


class DataUpdate(BaseModel):
    """What the update did."""

    changed: List[str]
    """
    The name of everything that changed. A setting without a field of its own is
    `settings.<name>`, and a sub-agent is `settings.subAgents.<key>`.
    """

    draft: Optional[DataUpdateDraft]
    """
    What happened to the agent's draft. Null when it has none, or it was not
    involved.
    """

    model_switch: Optional[DataUpdateModelSwitch] = FieldInfo(alias="modelSwitch")
    """What changing the model did to the other settings. Null when no model changed."""

    outcome: Literal["PUBLISHED", "SAVED_AS_DRAFT", "UPDATED", "UNCHANGED"]
    """
    PUBLISHED: a new version is live. SAVED_AS_DRAFT: the settings are on the draft
    and nothing went live. UPDATED: only fields without versions changed, such as
    the name. UNCHANGED: the agent already had every value sent.
    """


class DataConfigSource(BaseModel):
    """
    Where the config of an agent managed by config as code lives, as the CLI that
    applied it said. Read only: the next apply sets it.
    """

    applied_at: str = FieldInfo(alias="appliedAt")
    """When the config of the agent was last applied, in ISO 8601 format"""

    branch: Optional[str]

    commit_sha: Optional[str] = FieldInfo(alias="commitSha")
    """
    The commit that was applied. Null when the files had changes that were not
    committed
    """

    file: Optional[str]
    """The config file of the agent, from the top of the repository"""

    origin: Optional[Literal["GITHUB_ACTIONS", "GIT"]]
    """Whether the CLI read this from a GitHub Actions run or from git in the folder"""

    pull_requests: Optional[str] = FieldInfo(alias="pullRequests")
    """
    Whether Roark opens a GitHub pull request with each new fix of the agent: ON, or
    what stands in the way (NOT_OPEN, NO_SOURCE, NO_BRANCH, NOT_GITHUB,
    CONFIG_FORMAT_NOT_SUPPORTED, NOT_CONNECTED, NO_ACCESS, SUSPENDED, ARCHIVED,
    PUBLIC_REPOSITORY). NOT_OPEN: pull requests are not switched on for the
    organization. NO_SOURCE and NO_BRANCH: no apply said where it ran.
    PUBLIC_REPOSITORY: public, and not allowed for this repository. May get new
    values. Null when the organization cannot connect GitHub.
    """

    repository: Optional[str]
    """The repository the config was applied from. Null when no apply named it"""

    repository_host: Optional[str] = FieldInfo(alias="repositoryHost")
    """The host of the repository. Null when no apply named it"""

    root: Optional[str]
    """
    The folder the paths in the config are read from, from the top of the
    repository: the config folder, or for a TypeScript config the folder the apply
    ran in. Empty when it is the top itself, and null when no apply named it
    """

    source_at: Optional[str] = FieldInfo(alias="sourceAt")
    """
    When an apply last said where it ran, in ISO 8601 format. Earlier than
    `appliedAt` when the later ones did not say
    """

    value_files: Dict[str, str] = FieldInfo(alias="valueFiles")
    """The files its values are loaded from, by the field that loads each"""


class DataDraft(BaseModel):
    """Where the agent's unpublished draft stands."""

    base_version_id: Optional[str] = FieldInfo(alias="baseVersionId")
    """The published version the draft builds on."""

    behind_live: bool = FieldInfo(alias="behindLive")
    """
    Another version went live since, and the draft was not moved onto it because
    both changed the same settings. It cannot be published until it is brought up to
    date, which is done in the Roark app. Over the API, discard it with `DELETE
    /v1/agent/{agentId}/draft` and send the settings you want to keep again with
    `PUT /v1/agent/{agentId}` and `saveAsDraft: true`: the new draft starts from the
    live version. On an agent managed by config as code, change them in your config
    and apply instead.
    """

    needs_review: List[str] = FieldInfo(alias="needsReview")
    """
    The settings that the draft and the live version both changed, to different
    values. The draft still holds its own. Empty unless `behindLive`.
    """

    revision: int
    """
    Increases with every edit. Send it back as `expectedRevision` when you publish
    the draft.
    """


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


class DataLlm(BaseModel):
    """
    The text model the agent thinks with. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run, or when it runs on a
    speech-to-speech model.
    """

    model: str
    """The provider's model id, for example gpt-4.1"""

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
    """Text model provider, for example OPENAI"""


class DataSettingKnowledgeBase(BaseModel):
    knowledge_base_id: str = FieldInfo(alias="knowledgeBaseId")

    pinned_content_hash: Optional[str] = FieldInfo(alias="pinnedContentHash")


class DataSettingSubAgentHandoff(BaseModel):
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


class DataSettingSubAgentTool(BaseModel):
    pinned_version: Optional[int] = FieldInfo(alias="pinnedVersion")
    """The tool version the agent runs; null runs the tool's latest declared version."""

    tool_definition_id: str = FieldInfo(alias="toolDefinitionId")


class DataSettingSubAgent(BaseModel):
    """
    A speaker in the conversation. A sub-agent without model configs runs on the
    main agent's.
    """

    handoffs: List[DataSettingSubAgentHandoff]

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

    tools: List[DataSettingSubAgentTool]
    """
    The custom, calendar and MCP tools the speaker can call. Built-in tools are not
    bound here: write a `#{press_keys:...}` action in the prompt for the keypad, set
    `endDetectionReasons` to end calls, and use `handoffs` to hand off. A bound
    dtmf, end_call or handoff tool is refused.
    """


class DataSettingTurnTakingAircap(BaseModel):
    end_certainty: Optional[float] = FieldInfo(alias="endCertainty", default=None)

    max_silence_secs: Optional[float] = FieldInfo(alias="maxSilenceSecs", default=None)

    speech_eagerness: Optional[Literal["high", "medium", "low"]] = FieldInfo(alias="speechEagerness", default=None)

    speech_level: Optional[float] = FieldInfo(alias="speechLevel", default=None)

    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)


class DataSettingTurnTakingDeepgramFlux(BaseModel):
    end_certainty: Optional[float] = FieldInfo(alias="endCertainty", default=None)

    max_silence_secs: Optional[float] = FieldInfo(alias="maxSilenceSecs", default=None)


class DataSettingTurnTakingElevenRealtime(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None


class DataSettingTurnTakingGeminiLive(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    pre_speech_secs: Optional[float] = FieldInfo(alias="preSpeechSecs", default=None)

    speech_eagerness: Optional[Literal["high", "low"]] = FieldInfo(alias="speechEagerness", default=None)

    speech_pickup: Optional[Literal["easily", "clear"]] = FieldInfo(alias="speechPickup", default=None)

    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)


class DataSettingTurnTakingNovaSonic(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    speech_eagerness: Optional[Literal["high", "medium", "low"]] = FieldInfo(alias="speechEagerness", default=None)


class DataSettingTurnTakingOpenaiRealtimeUnionMember0(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    noise_filter: Optional[Literal["none", "near", "far"]] = FieldInfo(alias="noiseFilter", default=None)

    noise_filter_strength: Optional[float] = FieldInfo(alias="noiseFilterStrength", default=None)

    pre_speech_secs: Optional[float] = FieldInfo(alias="preSpeechSecs", default=None)

    speech_level: Optional[float] = FieldInfo(alias="speechLevel", default=None)

    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)

    type: Optional[Literal["pauses"]] = None


class DataSettingTurnTakingOpenaiRealtimeUnionMember1(BaseModel):
    type: Literal["meaning"]

    detector: Optional[Literal["roark", "model"]] = None

    noise_filter: Optional[Literal["none", "near", "far"]] = FieldInfo(alias="noiseFilter", default=None)

    noise_filter_strength: Optional[float] = FieldInfo(alias="noiseFilterStrength", default=None)

    speech_eagerness: Optional[Literal["high", "medium", "low"]] = FieldInfo(alias="speechEagerness", default=None)


class DataSettingTurnTakingPhonic(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    interrupt_min_words: Optional[int] = FieldInfo(alias="interruptMinWords", default=None)

    speech_eagerness: Optional[Literal["high", "medium", "relaxed", "measured", "low", "lowest"]] = FieldInfo(
        alias="speechEagerness", default=None
    )


class DataSettingTurnTakingRimePrism(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    interrupt_min_words: Optional[int] = FieldInfo(alias="interruptMinWords", default=None)

    interrupt_phrases: Optional[List[str]] = FieldInfo(alias="interruptPhrases", default=None)

    max_silence_secs: Optional[float] = FieldInfo(alias="maxSilenceSecs", default=None)

    never_interrupt_phrases: Optional[List[str]] = FieldInfo(alias="neverInterruptPhrases", default=None)

    reply_opener: Optional[Literal["none", "auto"]] = FieldInfo(alias="replyOpener", default=None)

    speech_eagerness: Optional[Literal["auto", "high", "medium", "low"]] = FieldInfo(
        alias="speechEagerness", default=None
    )

    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)


class DataSettingTurnTakingRoark(BaseModel):
    interrupt_min_speech_secs: Optional[float] = FieldInfo(alias="interruptMinSpeechSecs", default=None)

    interrupt_min_words: Optional[int] = FieldInfo(alias="interruptMinWords", default=None)

    interrupt_phrases: Optional[List[str]] = FieldInfo(alias="interruptPhrases", default=None)


class DataSettingTurnTakingSoniox(BaseModel):
    end_readiness: Optional[float] = FieldInfo(alias="endReadiness", default=None)

    end_sooner: Optional[Literal["none", "little", "more", "most"]] = FieldInfo(alias="endSooner", default=None)

    max_silence_secs: Optional[float] = FieldInfo(alias="maxSilenceSecs", default=None)


class DataSettingTurnTakingSpeechmaticsAgent(BaseModel):
    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)


class DataSettingTurnTakingUltravox(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    interrupt_min_speech_secs: Optional[float] = FieldInfo(alias="interruptMinSpeechSecs", default=None)

    speech_level: Optional[float] = FieldInfo(alias="speechLevel", default=None)

    start_secs: Optional[float] = FieldInfo(alias="startSecs", default=None)

    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)


class DataSettingTurnTaking(BaseModel):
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
    Null sets nothing.
    """

    aircaps: Optional[DataSettingTurnTakingAircap] = None

    deepgram_flux: Optional[DataSettingTurnTakingDeepgramFlux] = FieldInfo(alias="deepgramFlux", default=None)

    eleven_realtime: Optional[DataSettingTurnTakingElevenRealtime] = FieldInfo(alias="elevenRealtime", default=None)

    gemini_live: Optional[DataSettingTurnTakingGeminiLive] = FieldInfo(alias="geminiLive", default=None)

    grok_voice: Optional[DataSettingTurnTakingElevenRealtime] = FieldInfo(alias="grokVoice", default=None)

    nova_sonic: Optional[DataSettingTurnTakingNovaSonic] = FieldInfo(alias="novaSonic", default=None)

    openai_live: Optional[DataSettingTurnTakingNovaSonic] = FieldInfo(alias="openaiLive", default=None)

    openai_realtime: Optional[
        Union[DataSettingTurnTakingOpenaiRealtimeUnionMember0, DataSettingTurnTakingOpenaiRealtimeUnionMember1]
    ] = FieldInfo(alias="openaiRealtime", default=None)

    phonic: Optional[DataSettingTurnTakingPhonic] = None

    rime_prism: Optional[DataSettingTurnTakingRimePrism] = FieldInfo(alias="rimePrism", default=None)

    roark: Optional[DataSettingTurnTakingRoark] = None

    smallest_hydra: Optional[DataSettingTurnTakingElevenRealtime] = FieldInfo(alias="smallestHydra", default=None)

    smallest_pulse: Optional[Dict[str, object]] = FieldInfo(alias="smallestPulse", default=None)

    soniox: Optional[DataSettingTurnTakingSoniox] = None

    speechmatics_agent: Optional[DataSettingTurnTakingSpeechmaticsAgent] = FieldInfo(
        alias="speechmaticsAgent", default=None
    )

    ultravox: Optional[DataSettingTurnTakingUltravox] = None


class DataSetting(BaseModel):
    """Every setting of the version the agent runs."""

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

    call_max_duration_seconds: Optional[int] = FieldInfo(alias="callMaxDurationSeconds")

    call_silence_timeout_seconds: Optional[int] = FieldInfo(alias="callSilenceTimeoutSeconds")

    chat_inactivity_timeout_seconds: Optional[int] = FieldInfo(alias="chatInactivityTimeoutSeconds")

    chat_max_duration_seconds: Optional[int] = FieldInfo(alias="chatMaxDurationSeconds")

    device_tool_source: Optional[Literal["AGENT", "DEVICE"]] = FieldInfo(alias="deviceToolSource")
    """
    Where a device conversation's device tools come from. `AGENT` (or null): the
    agent's own. `DEVICE`: the device sends its own as `tools` when it starts or
    connects the conversation, and they are used in place of the agent's.
    """

    end_call_goodbye_message: Optional[str] = FieldInfo(alias="endCallGoodbyeMessage")
    """
    The goodbye the agent says with endCallGoodbyeMode SPEAK_TEXT, and, with no mode
    set, when it ends the call. In a chat it is the last message, unless
    endCallGoodbyeMode is MODEL_DECIDES or SAY_NOTHING.
    """

    end_call_goodbye_mode: Optional[Literal["MODEL_DECIDES", "SPEAK_TEXT", "SAY_NOTHING"]] = FieldInfo(
        alias="endCallGoodbyeMode"
    )
    """
    What the agent says as a call ends, both when it ends the call and when nobody
    speaks, the same on phone, web and device calls. `MODEL_DECIDES`: a goodbye in
    its own words. `SPEAK_TEXT`: `endCallGoodbyeMessage`, then required.
    `SAY_NOTHING`: no goodbye; when the agent ends the call itself, some models can
    still say a few words first. Null: `endCallGoodbyeMessage` is said only when the
    agent ends the call, and every other goodbye is in its own words.
    """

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

    knowledge_bases: List[DataSettingKnowledgeBase] = FieldInfo(alias="knowledgeBases")
    """The knowledge bases the agent answers from, and the copy of each it reads."""

    language: Optional[str]
    """ISO 639-1, e.g. en."""

    modalities: List[Literal["voice", "chat"]]
    """
    Whether the agent talks by voice, in chats, or both: `voice`, `chat`. A new
    agent takes both, or voice alone when its model cannot run a chat or its
    template starts with voice.
    """

    sub_agents: List[DataSettingSubAgent] = FieldInfo(alias="subAgents")
    """The main agent (key `main`) first, then the sub-agents it can hand the call to."""

    turn_taking: Optional[DataSettingTurnTaking] = FieldInfo(alias="turnTaking")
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
    Null sets nothing.
    """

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

    voice_isolation_mode: Optional[Literal["OFF", "ON"]] = FieldInfo(alias="voiceIsolationMode")
    """
    Reduces background voices and noise on calls. `ON` adds a short delay to each
    answer (0.08 s with `NEARFIELD`). Someone who speaks while the caller is silent
    may still be heard. Null: Roark's default, `OFF` today. Refused on a model that
    isolates the voice itself (Ultravox) and beside a model's own noise filter
    (`turnTaking.openaiRealtime.noiseFilter`).
    """

    voice_isolation_provider: Optional[Literal["NEARFIELD"]] = FieldInfo(alias="voiceIsolationProvider")
    """
    What isolates the voice, used while `voiceIsolationMode` is `ON`. Null: nobody
    chose, so Roark does, today `NEARFIELD`. `GET /v1/agent/options` lists them. The
    call says which one ran.
    """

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
    model of the agent does not have is refused. Null: the same as `MODEL_DECIDES`.
    """


class DataStt(BaseModel):
    """
    The transcriber the agent hears with. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run, or when it runs on a
    speech-to-speech model.
    """

    model: str
    """The provider's model id, for example nova-3"""

    provider: Literal[
        "DEEPGRAM", "OPENAI_WHISPER", "SPEECHMATICS", "ASSEMBLYAI", "ELEVENLABS", "SONIOX", "SMALLEST", "AIRCAPS"
    ]
    """Speech-to-text provider, for example DEEPGRAM"""


class DataTt(BaseModel):
    """
    The voice the agent speaks with. Returned when reading, creating or updating one
    agent. Null for an agent Roark does not run, or when it runs on a
    speech-to-speech model.
    """

    model: str

    provider: Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]
    """Text-to-speech provider, for example ELEVENLABS"""

    voice_id: str = FieldInfo(alias="voiceId")
    """The provider's id for the voice"""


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
    The agent's Autoimprove suite: the run plan with the tests Roark keeps from
    approved fixes, at most 10 cases. Not every fix's test is kept: one the suite
    could not reach the agent for, judge at no extra cost or decide on with one call
    is left out. Roark keeps it, so updating or deleting it returns 409
    `autoimprove_suite_locked`. Run it with POST /v1/simulation/run and this id as
    `planId`, or copy it into a plan you can change. Null until the test of a fix is
    kept.
    """

    update: DataUpdate
    """What the update did."""

    updated_at: str = FieldInfo(alias="updatedAt")
    """Last update timestamp in ISO 8601 format"""

    website_url: Optional[str] = FieldInfo(alias="websiteUrl")
    """The business's website, which simulation setup reads"""

    config_source: Optional[DataConfigSource] = FieldInfo(alias="configSource", default=None)
    """
    The repository and the files the agent was applied from. Only on one agent, not
    in lists. Null for an agent that is not managed by config as code.
    """

    draft: Optional[DataDraft] = None
    """
    The edits that are not published yet. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run, or without a draft.
    """

    greeting: Optional[str] = None
    """
    The line the agent opens a conversation with. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run, or when it opens
    another way (see `settings.firstMessageMode`).
    """

    knowledge_bases: Optional[List[DataKnowledgeBase]] = FieldInfo(alias="knowledgeBases", default=None)
    """
    The knowledge bases the agent answers from. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run.
    """

    language: Optional[str] = None
    """
    The language the agent speaks, as ISO 639-1. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run, or when none is set.
    """

    llm: Optional[DataLlm] = None
    """
    The text model the agent thinks with. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run, or when it runs on a
    speech-to-speech model.
    """

    prompt: Optional[str] = None
    """
    The prompt the agent runs. Returned when reading, creating or updating one
    agent. Null for an agent Roark does not run.
    """

    settings: Optional[DataSetting] = None
    """
    Every setting of the live version, the ones above included. Send it back as
    `settings` on an update to change any of it. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run.
    """

    stt: Optional[DataStt] = None
    """
    The transcriber the agent hears with. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run, or when it runs on a
    speech-to-speech model.
    """

    tools: Optional[List[DataSettingSubAgentTool]] = None
    """
    The project's tools the main agent can call. Returned when reading, creating or
    updating one agent. Null for an agent Roark does not run.
    """

    tts: Optional[DataTt] = None
    """
    The voice the agent speaks with. Returned when reading, creating or updating one
    agent. Null for an agent Roark does not run, or when it runs on a
    speech-to-speech model.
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
    ] = FieldInfo(alias="turnTakingInUse", default=None)
    """
    Who decides when the caller has finished: `roark`, by the vad settings and its
    entry of `turnTaking`, else the model the agent runs on, by its entry of
    `turnTaking`. Read-only. Null while the agent has no model or takes only chats.
    """


class AgentUpdateResponse(BaseModel):
    data: Data

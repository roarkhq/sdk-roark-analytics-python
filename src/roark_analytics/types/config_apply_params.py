# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .config_flow_step_param import ConfigFlowStepParam

__all__ = [
    "ConfigApplyParams",
    "APICheckMetricConfig",
    "APICheckMetricConfigHTTPRequest",
    "AgentConfig",
    "AgentConfigAutoimprove",
    "AgentConfigDeviceTool",
    "AgentConfigDeviceToolTool",
    "AgentConfigDeviceToolToolAnswer",
    "AgentConfigDeviceToolToolParameter",
    "AgentConfigEndpoint",
    "AgentConfigLlm",
    "AgentConfigSetting",
    "AgentConfigSettingSubAgent",
    "AgentConfigSettingSubAgentHandoff",
    "AgentConfigSettingSubAgentModelConfigUnionMember0",
    "AgentConfigSettingSubAgentModelConfigUnionMember0Llm",
    "AgentConfigSettingSubAgentModelConfigUnionMember0Stt",
    "AgentConfigSettingSubAgentModelConfigUnionMember0Tt",
    "AgentConfigSettingSubAgentModelConfigUnionMember1",
    "AgentConfigSettingSubAgentModelConfigUnionMember1SpeechToSpeech",
    "AgentConfigSettingTurnTaking",
    "AgentConfigSettingTurnTakingAircap",
    "AgentConfigSettingTurnTakingDeepgramFlux",
    "AgentConfigSettingTurnTakingElevenRealtime",
    "AgentConfigSettingTurnTakingGeminiLive",
    "AgentConfigSettingTurnTakingNovaSonic",
    "AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember0",
    "AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember1",
    "AgentConfigSettingTurnTakingPhonic",
    "AgentConfigSettingTurnTakingRimePrism",
    "AgentConfigSettingTurnTakingRoark",
    "AgentConfigSettingTurnTakingSoniox",
    "AgentConfigSettingTurnTakingSpeechmaticsAgent",
    "AgentConfigSettingTurnTakingUltravox",
    "AgentConfigStt",
    "AgentConfigTt",
    "AlertConfig",
    "AlertConfigAction",
    "AlertEventTrigger",
    "AlertSimulationTrigger",
    "AlertThresholdTrigger",
    "CollectorConfig",
    "CollectorConfigFilter",
    "CollectorConfigFilterConditionUnionMember0",
    "CollectorConfigFilterConditionUnionMember1",
    "CollectorMetricConfig",
    "CollectorMetricConfigPronunciation",
    "DashboardConfig",
    "DashboardConfigFilter",
    "DashboardConfigTimeRangeUnionMember0",
    "DashboardConfigTimeRangeUnionMember1",
    "DashboardConfigTimeRangeUnionMember2",
    "DashboardConfigTimeRangeUnionMember3",
    "DashboardConfigWidget",
    "DashboardConfigWidgetComparisonGroup",
    "DashboardConfigWidgetMeasure",
    "DashboardConfigWidgetMeasureBreakdown",
    "HTTPRequestDefinitionConfig",
    "ImprovFlowConfig",
    "ImprovFlowConfigEdgeCase",
    "ImprovFlowConfigEdgeCaseMockAnswer",
    "ImprovFlowConfigHappyPath",
    "KnowledgeBaseConfig",
    "LiveReportConfig",
    "LiveReportConfigFilter",
    "LiveReportConfigTarget",
    "MetricConfig",
    "MetricConfigOption",
    "MetricConfigScaleLabel",
    "PersonaConfig",
    "ProjectConfig",
    "ProjectConfigMember",
    "PronunciationListConfig",
    "PronunciationListConfigEntryUnionMember1",
    "PronunciationListConfigEntryUnionMember1Pronunciation",
    "QaSimulationPlanConfig",
    "QaSimulationPlanConfigQuestion",
    "ScriptedFlowConfig",
    "ScriptedFlowConfigOffScript",
    "SimulationGroupConfig",
    "SimulationGroupConfigNotify",
    "SimulationPlanConfig",
    "SimulationPlanConfigAgentEndpoint",
    "SimulationPlanConfigFlow",
    "SimulationPlanConfigFlowSequence",
    "SimulationPlanConfigFlowSequenceCustomer",
    "SimulationPlanConfigFlowSequenceStep",
    "SimulationPlanConfigNotify",
    "SimulationPlanConfigNotifySlack",
    "SimulationPlanConfigScheduleUnionMember0",
    "SimulationPlanConfigScheduleUnionMember1",
    "SimulationPlanConfigScheduleUnionMember2",
    "SimulationPlanConfigScheduleUnionMember3",
    "SimulationPlanConfigScheduleUnionMember4",
    "SimulationPlanConfigScheduleUnionMember5",
    "SimulationPlanMetricConfig",
    "Source",
    "SourceAgent",
    "SourceAgentValueFile",
    "ThresholdMetricConfig",
    "ToolConfig",
    "ToolConfigHandlerUnionMember0",
    "ToolConfigHandlerUnionMember1",
    "ToolConfigHandlerUnionMember1AppointmentType",
    "ToolConfigHandlerUnionMember2",
    "ToolConfigHandlerUnionMember2BriefingUnionMember0",
    "ToolConfigHandlerUnionMember2BriefingUnionMember1",
    "ToolConfigHandlerUnionMember2Lookup",
    "ToolConfigMessage",
    "ToolDeviceHandler",
]


class AgentConfigAutoimprove(TypedDict, total=False):
    autopilot: Literal["PREPARE", "OFF"]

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


class AgentConfigDeviceToolToolAnswer(TypedDict, total=False):
    """
    One mock answer of a tool. `argumentMatch` lists the arguments it is for, by
    name, and without it the answer is for every call. `outcome` is what the tool
    does: `ANSWERS` (the default) gives `response`, `FAILS` says that it failed,
    with `message`, `NO_ANSWER` says nothing until its time is up, and
    `NOT_CONNECTED` cannot be reached. `responses` are given one after the other,
    then `response`. `response` and `responses` go only with `ANSWERS`, and
    `message` only with `FAILS`.
    """

    argument_match: Annotated[Dict[str, Union[str, float, bool, None]], PropertyInfo(alias="argumentMatch")]

    message: str

    outcome: Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"]

    response: object

    responses: List[object]


class AgentConfigDeviceToolToolParameter(TypedDict, total=False):
    type: Required[Literal["object"]]

    defs: Annotated[Dict[str, Dict[str, object]], PropertyInfo(alias="$defs")]

    definitions: Dict[str, Dict[str, object]]

    properties: Dict[str, Dict[str, object]]

    required: SequenceNotStr[str]


class AgentConfigDeviceToolTool(TypedDict, total=False):
    """
    One tool the device brings, as the device sends it, and with `answers` what it
    answers in tests. No test reaches a real device. Left out, `answers` stay as
    they are.
    """

    description: Required[str]

    name: Required[str]

    answers: Iterable[AgentConfigDeviceToolToolAnswer]

    changes_data: Annotated[bool, PropertyInfo(alias="changesData")]

    parameters: AgentConfigDeviceToolToolParameter

    timeout_ms: Annotated[int, PropertyInfo(alias="timeoutMs")]


class AgentConfigDeviceTool(TypedDict, total=False):
    """
    What the device the agent runs on brings to a call: its tools, and what it says
    about where it is. Tests use it when the agent's `deviceToolSource` is `DEVICE`,
    and always mock its tools.
    """

    tools: Required[Iterable[AgentConfigDeviceToolTool]]
    """The tools of the device, at most 64, and 64 KB as JSON without their answers."""

    name: str
    """A name for the device, shown where a test used it."""

    place: str
    """What a device would tell the agent about where it is, at most 8192 bytes."""

    timezone: str
    """
    The IANA timezone of the place. The agent is told the current time there when a
    test starts.
    """


class AgentConfigEndpoint(TypedDict, total=False):
    direction: Literal["INCOMING", "OUTGOING", "INCOMING_AND_OUTGOING"]

    environment: str

    outbound_dial_http_request_definition: Annotated[str, PropertyInfo(alias="outboundDialHttpRequestDefinition")]

    outbound_dial_type: Annotated[Literal["NONE", "HTTP_REQUEST"], PropertyInfo(alias="outboundDialType")]

    type: Literal["PHONE", "WEBSOCKET"]

    value: str


class AgentConfigLlm(TypedDict, total=False):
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


class AgentConfigSettingSubAgentHandoff(TypedDict, total=False):
    description: Required[str]

    to: Required[str]

    history: Literal["SHARED", "NONE"]

    note: Optional[str]

    once: bool


class AgentConfigSettingSubAgentModelConfigUnionMember0Llm(TypedDict, total=False):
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


class AgentConfigSettingSubAgentModelConfigUnionMember0Stt(TypedDict, total=False):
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


class AgentConfigSettingSubAgentModelConfigUnionMember0Tt(TypedDict, total=False):
    model: Required[str]

    provider: Required[
        Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]
    ]

    voice_id: Required[Annotated[str, PropertyInfo(alias="voiceId")]]

    similarity_boost: Annotated[Optional[float], PropertyInfo(alias="similarityBoost")]

    speed: Optional[float]

    stability: Optional[float]


class AgentConfigSettingSubAgentModelConfigUnionMember0(TypedDict, total=False):
    llm: Required[Iterable[AgentConfigSettingSubAgentModelConfigUnionMember0Llm]]

    stt: Required[Iterable[AgentConfigSettingSubAgentModelConfigUnionMember0Stt]]

    tts: Required[Iterable[AgentConfigSettingSubAgentModelConfigUnionMember0Tt]]

    type: Required[Literal["CASCADE"]]


class AgentConfigSettingSubAgentModelConfigUnionMember1SpeechToSpeech(TypedDict, total=False):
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


class AgentConfigSettingSubAgentModelConfigUnionMember1(TypedDict, total=False):
    speech_to_speech: Required[
        Annotated[AgentConfigSettingSubAgentModelConfigUnionMember1SpeechToSpeech, PropertyInfo(alias="speechToSpeech")]
    ]

    type: Required[Literal["SPEECH_TO_SPEECH"]]


class AgentConfigSettingSubAgent(TypedDict, total=False):
    key: Required[str]

    handoffs: Iterable[AgentConfigSettingSubAgentHandoff]

    is_initial: Annotated[bool, PropertyInfo(alias="isInitial")]

    model_configs: Annotated[
        List[
            Union[AgentConfigSettingSubAgentModelConfigUnionMember0, AgentConfigSettingSubAgentModelConfigUnionMember1]
        ],
        PropertyInfo(alias="modelConfigs"),
    ]

    name: Optional[str]

    system_prompt: Annotated[Optional[str], PropertyInfo(alias="systemPrompt")]

    tools: SequenceNotStr[str]


class AgentConfigSettingTurnTakingAircap(TypedDict, total=False):
    end_certainty: Annotated[float, PropertyInfo(alias="endCertainty")]

    max_silence_secs: Annotated[float, PropertyInfo(alias="maxSilenceSecs")]

    speech_eagerness: Annotated[Literal["high", "medium", "low"], PropertyInfo(alias="speechEagerness")]

    speech_level: Annotated[float, PropertyInfo(alias="speechLevel")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class AgentConfigSettingTurnTakingDeepgramFlux(TypedDict, total=False):
    end_certainty: Annotated[float, PropertyInfo(alias="endCertainty")]

    max_silence_secs: Annotated[float, PropertyInfo(alias="maxSilenceSecs")]


class AgentConfigSettingTurnTakingElevenRealtime(TypedDict, total=False):
    detector: Literal["roark", "model"]


class AgentConfigSettingTurnTakingGeminiLive(TypedDict, total=False):
    detector: Literal["roark", "model"]

    pre_speech_secs: Annotated[float, PropertyInfo(alias="preSpeechSecs")]

    speech_eagerness: Annotated[Literal["high", "low"], PropertyInfo(alias="speechEagerness")]

    speech_pickup: Annotated[Literal["easily", "clear"], PropertyInfo(alias="speechPickup")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class AgentConfigSettingTurnTakingNovaSonic(TypedDict, total=False):
    detector: Literal["roark", "model"]

    speech_eagerness: Annotated[Literal["high", "medium", "low"], PropertyInfo(alias="speechEagerness")]


class AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember0(TypedDict, total=False):
    detector: Literal["roark", "model"]

    noise_filter: Annotated[Literal["none", "near", "far"], PropertyInfo(alias="noiseFilter")]

    noise_filter_strength: Annotated[float, PropertyInfo(alias="noiseFilterStrength")]

    pre_speech_secs: Annotated[float, PropertyInfo(alias="preSpeechSecs")]

    speech_level: Annotated[float, PropertyInfo(alias="speechLevel")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]

    type: Literal["pauses"]


class AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember1(TypedDict, total=False):
    type: Required[Literal["meaning"]]

    detector: Literal["roark", "model"]

    noise_filter: Annotated[Literal["none", "near", "far"], PropertyInfo(alias="noiseFilter")]

    noise_filter_strength: Annotated[float, PropertyInfo(alias="noiseFilterStrength")]

    speech_eagerness: Annotated[Literal["high", "medium", "low"], PropertyInfo(alias="speechEagerness")]


class AgentConfigSettingTurnTakingPhonic(TypedDict, total=False):
    detector: Literal["roark", "model"]

    interrupt_min_words: Annotated[int, PropertyInfo(alias="interruptMinWords")]

    speech_eagerness: Annotated[
        Literal["high", "medium", "relaxed", "measured", "low", "lowest"], PropertyInfo(alias="speechEagerness")
    ]


class AgentConfigSettingTurnTakingRimePrism(TypedDict, total=False):
    detector: Literal["roark", "model"]

    interrupt_min_words: Annotated[int, PropertyInfo(alias="interruptMinWords")]

    interrupt_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="interruptPhrases")]

    max_silence_secs: Annotated[float, PropertyInfo(alias="maxSilenceSecs")]

    never_interrupt_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="neverInterruptPhrases")]

    reply_opener: Annotated[Literal["none", "auto"], PropertyInfo(alias="replyOpener")]

    speech_eagerness: Annotated[Literal["auto", "high", "medium", "low"], PropertyInfo(alias="speechEagerness")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class AgentConfigSettingTurnTakingRoark(TypedDict, total=False):
    interrupt_min_speech_secs: Annotated[float, PropertyInfo(alias="interruptMinSpeechSecs")]

    interrupt_min_words: Annotated[int, PropertyInfo(alias="interruptMinWords")]

    interrupt_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="interruptPhrases")]


class AgentConfigSettingTurnTakingSoniox(TypedDict, total=False):
    end_readiness: Annotated[float, PropertyInfo(alias="endReadiness")]

    end_sooner: Annotated[Literal["none", "little", "more", "most"], PropertyInfo(alias="endSooner")]

    max_silence_secs: Annotated[float, PropertyInfo(alias="maxSilenceSecs")]


class AgentConfigSettingTurnTakingSpeechmaticsAgent(TypedDict, total=False):
    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class AgentConfigSettingTurnTakingUltravox(TypedDict, total=False):
    detector: Literal["roark", "model"]

    interrupt_min_speech_secs: Annotated[float, PropertyInfo(alias="interruptMinSpeechSecs")]

    speech_level: Annotated[float, PropertyInfo(alias="speechLevel")]

    start_secs: Annotated[float, PropertyInfo(alias="startSecs")]

    stop_secs: Annotated[float, PropertyInfo(alias="stopSecs")]


class AgentConfigSettingTurnTaking(TypedDict, total=False):
    aircaps: AgentConfigSettingTurnTakingAircap

    deepgram_flux: Annotated[AgentConfigSettingTurnTakingDeepgramFlux, PropertyInfo(alias="deepgramFlux")]

    eleven_realtime: Annotated[AgentConfigSettingTurnTakingElevenRealtime, PropertyInfo(alias="elevenRealtime")]

    gemini_live: Annotated[AgentConfigSettingTurnTakingGeminiLive, PropertyInfo(alias="geminiLive")]

    grok_voice: Annotated[AgentConfigSettingTurnTakingElevenRealtime, PropertyInfo(alias="grokVoice")]

    nova_sonic: Annotated[AgentConfigSettingTurnTakingNovaSonic, PropertyInfo(alias="novaSonic")]

    openai_live: Annotated[AgentConfigSettingTurnTakingNovaSonic, PropertyInfo(alias="openaiLive")]

    openai_realtime: Annotated[
        Union[
            AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember0,
            AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember1,
        ],
        PropertyInfo(alias="openaiRealtime"),
    ]

    phonic: AgentConfigSettingTurnTakingPhonic

    rime_prism: Annotated[AgentConfigSettingTurnTakingRimePrism, PropertyInfo(alias="rimePrism")]

    roark: AgentConfigSettingTurnTakingRoark

    smallest_hydra: Annotated[AgentConfigSettingTurnTakingElevenRealtime, PropertyInfo(alias="smallestHydra")]

    smallest_pulse: Annotated[Dict[str, object], PropertyInfo(alias="smallestPulse")]

    soniox: AgentConfigSettingTurnTakingSoniox

    speechmatics_agent: Annotated[
        AgentConfigSettingTurnTakingSpeechmaticsAgent, PropertyInfo(alias="speechmaticsAgent")
    ]

    ultravox: AgentConfigSettingTurnTakingUltravox


class AgentConfigSetting(TypedDict, total=False):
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

    knowledge_bases: Annotated[SequenceNotStr[str], PropertyInfo(alias="knowledgeBases")]

    language: Optional[str]

    modalities: List[Literal["voice", "chat", "call"]]

    sub_agents: Annotated[Iterable[AgentConfigSettingSubAgent], PropertyInfo(alias="subAgents")]

    turn_taking: Annotated[Optional[AgentConfigSettingTurnTaking], PropertyInfo(alias="turnTaking")]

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


class AgentConfigStt(TypedDict, total=False):
    model: Required[str]

    provider: Required[
        Literal[
            "DEEPGRAM", "OPENAI_WHISPER", "SPEECHMATICS", "ASSEMBLYAI", "ELEVENLABS", "SONIOX", "SMALLEST", "AIRCAPS"
        ]
    ]


class AgentConfigTt(TypedDict, total=False):
    provider: Required[
        Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]
    ]

    voice_id: Required[Annotated[str, PropertyInfo(alias="voiceId")]]

    model: str


class AgentConfig(TypedDict, total=False):
    kind: Required[Literal["agent"]]

    name: Required[str]

    autoimprove: AgentConfigAutoimprove

    custom_id: Annotated[Optional[str], PropertyInfo(alias="customId")]

    description: Optional[str]

    device_tools: Annotated[Optional[AgentConfigDeviceTool], PropertyInfo(alias="deviceTools")]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    endpoints: Iterable[AgentConfigEndpoint]

    greeting: str

    job_description: Annotated[str, PropertyInfo(alias="jobDescription")]

    knowledge_bases: Annotated[SequenceNotStr[str], PropertyInfo(alias="knowledgeBases")]

    language: str

    llm: AgentConfigLlm

    modalities: List[Literal["voice", "chat", "call"]]

    prompt: Optional[str]

    provider: Literal[
        "roark",
        "custom",
        "vapi",
        "retell",
        "elevenlabs",
        "livekit",
        "livekit-self-hosted",
        "leaping",
        "bland",
        "api",
        "kore",
        "google-ces",
        "pipecat-cloud",
        "pipecat-self-hosted",
    ]

    set_up_metrics: Annotated[bool, PropertyInfo(alias="setUpMetrics")]

    set_up_tests: Annotated[bool, PropertyInfo(alias="setUpTests")]

    settings: AgentConfigSetting

    stt: AgentConfigStt

    tools: SequenceNotStr[str]

    tts: AgentConfigTt

    voice: str


class HTTPRequestDefinitionConfig(TypedDict, total=False):
    kind: Required[Literal["httpRequestDefinition"]]

    name: Required[str]

    url: Required[str]

    body: str

    description: Optional[str]

    headers: Dict[str, str]

    max_attempts: Annotated[int, PropertyInfo(alias="maxAttempts")]

    method: Literal["POST", "PUT", "PATCH", "GET"]

    timeout_ms: Annotated[int, PropertyInfo(alias="timeoutMs")]


class PersonaConfig(TypedDict, total=False):
    accent: Required[
        Literal[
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
    ]

    gender: Required[Literal["MALE", "FEMALE"]]

    kind: Required[Literal["persona"]]

    language: Required[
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
    ]

    name: Required[str]

    age: Literal["CHILD", "TEENAGER", "ADULT", "ELDERLY"]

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

    backstory_prompt: Annotated[Optional[str], PropertyInfo(alias="backstoryPrompt")]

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

    confirmation_style: Annotated[Literal["EXPLICIT", "VAGUE"], PropertyInfo(alias="confirmationStyle")]

    description: Optional[str]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    has_disfluencies: Annotated[bool, PropertyInfo(alias="hasDisfluencies")]

    idle_message_max_spoken_count: Annotated[int, PropertyInfo(alias="idleMessageMaxSpokenCount")]

    idle_message_reset_count_on_user_speech_enabled: Annotated[
        bool, PropertyInfo(alias="idleMessageResetCountOnUserSpeechEnabled")
    ]

    idle_messages: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="idleMessages")]

    idle_timeout_seconds: Annotated[int, PropertyInfo(alias="idleTimeoutSeconds")]

    intent_clarity: Annotated[Literal["CLEAR", "INDIRECT", "VAGUE"], PropertyInfo(alias="intentClarity")]

    interruption: Literal["OFF", "BACKCHANNEL", "OCCASIONAL", "HEAVY"]

    memory_reliability: Annotated[Literal["HIGH", "LOW"], PropertyInfo(alias="memoryReliability")]

    properties: Dict[str, object]

    response_timing: Annotated[Literal["RELAXED", "NORMAL", "QUICK", "BARGE_IN"], PropertyInfo(alias="responseTiming")]

    secondary_language: Annotated[Literal["EN"], PropertyInfo(alias="secondaryLanguage")]

    speech_clarity: Annotated[Literal["CLEAR", "VAGUE", "RAMBLING"], PropertyInfo(alias="speechClarity")]

    speech_pace: Annotated[
        Literal["SUPER_SLOW", "SLOW", "NORMAL", "FAST", "SUPER_FAST"], PropertyInfo(alias="speechPace")
    ]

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


class ImprovFlowConfigHappyPath(TypedDict, total=False):
    environment: Required[str]

    persona: Required[str]

    expectations: SequenceNotStr[str]

    hold_instructions: Annotated[str, PropertyInfo(alias="holdInstructions")]

    hold_max_seconds: Annotated[int, PropertyInfo(alias="holdMaxSeconds")]

    hold_mode: Annotated[Literal["DEFAULT", "CUSTOM", "NEVER"], PropertyInfo(alias="holdMode")]

    opening_line: Annotated[str, PropertyInfo(alias="openingLine")]

    prompt: str

    title: str


class ImprovFlowConfigEdgeCaseMockAnswer(TypedDict, total=False):
    """
    One mock answer of a tool in one flow or edge case, naming its `toolName`.
    `argumentMatch` lists the arguments it is for, by name, and without it the
    answer is for every call. `outcome` is what the tool does: `ANSWERS` (the
    default) gives `response`, `FAILS` says that it failed, with `message`,
    `NO_ANSWER` says nothing until its time is up, and `NOT_CONNECTED` cannot be
    reached. `responses` are given one after the other, then `response`. `response`
    and `responses` go only with `ANSWERS`, and `message` only with `FAILS`.
    """

    tool_name: Required[Annotated[str, PropertyInfo(alias="toolName")]]

    argument_match: Annotated[Dict[str, Union[str, float, bool, None]], PropertyInfo(alias="argumentMatch")]

    message: str

    outcome: Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"]

    response: object

    responses: List[object]


class ImprovFlowConfigEdgeCase(TypedDict, total=False):
    name: Required[str]

    environment: str

    expectations: SequenceNotStr[str]

    hold_instructions: Annotated[str, PropertyInfo(alias="holdInstructions")]

    hold_max_seconds: Annotated[int, PropertyInfo(alias="holdMaxSeconds")]

    hold_mode: Annotated[Literal["DEFAULT", "CUSTOM", "NEVER"], PropertyInfo(alias="holdMode")]

    include_flow_expectations: Annotated[bool, PropertyInfo(alias="includeFlowExpectations")]

    mock_answers: Annotated[Iterable[ImprovFlowConfigEdgeCaseMockAnswer], PropertyInfo(alias="mockAnswers")]

    opening_line: Annotated[str, PropertyInfo(alias="openingLine")]

    persona: str

    prompt: str

    title: str


class ImprovFlowConfig(TypedDict, total=False):
    agents: Required[SequenceNotStr[str]]

    happy_path: Required[Annotated[ImprovFlowConfigHappyPath, PropertyInfo(alias="happyPath")]]

    kind: Required[Literal["flow"]]

    name: Required[str]

    type: Required[Literal["improv"]]

    description: Optional[str]

    edge_cases: Annotated[Iterable[ImprovFlowConfigEdgeCase], PropertyInfo(alias="edgeCases")]

    expectations: SequenceNotStr[str]

    folder: str

    mock_answers: Annotated[Iterable[ImprovFlowConfigEdgeCaseMockAnswer], PropertyInfo(alias="mockAnswers")]

    title: str


class ScriptedFlowConfigOffScript(TypedDict, total=False):
    max_attempts: Annotated[int, PropertyInfo(alias="maxAttempts")]

    reaction: Literal["STAY_SILENT", "REPEAT", "RESPOND", "SAY"]

    say_line: Annotated[str, PropertyInfo(alias="sayLine")]

    then: Literal["HANG_UP", "MOVE_ON", "ADAPT", "HANG_UP_INVALIDATE"]

    wait_seconds: Annotated[int, PropertyInfo(alias="waitSeconds")]


class ScriptedFlowConfig(TypedDict, total=False):
    graph: Required[List[ConfigFlowStepParam]]

    kind: Required[Literal["flow"]]

    name: Required[str]

    type: Required[Literal["scripted"]]

    adherence: Literal["LOOSE", "STRICT"]

    agents: SequenceNotStr[str]

    branching_mode: Annotated[Literal["DETERMINISTIC", "ADAPTIVE"], PropertyInfo(alias="branchingMode")]

    description: Optional[str]

    environment: str

    expectations: SequenceNotStr[str]

    folder: str

    mock_answers: Annotated[Iterable[ImprovFlowConfigEdgeCaseMockAnswer], PropertyInfo(alias="mockAnswers")]

    off_script: Annotated[ScriptedFlowConfigOffScript, PropertyInfo(alias="offScript")]

    persona: str

    title: str


class CollectorMetricConfigPronunciation(TypedDict, total=False):
    list: Required[str]

    strictness: Literal["STRICT", "NORMAL", "LENIENT"]


class CollectorMetricConfig(TypedDict, total=False):
    metric: Required[str]

    excluded_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludedPhrases")]

    pronunciation: CollectorMetricConfigPronunciation

    screening_brief: Annotated[str, PropertyInfo(alias="screeningBrief")]

    verified_properties: Annotated[SequenceNotStr[str], PropertyInfo(alias="verifiedProperties")]

    voicemail_script: Annotated[str, PropertyInfo(alias="voicemailScript")]


class CollectorConfigFilterConditionUnionMember0(TypedDict, total=False):
    key: Required[str]

    type: Required[
        Literal["AGENT", "CALL_SOURCE", "CALL_PROPERTY", "INTEGRATION", "CALL_DIRECTION", "CALL_ENDED_STATUS"]
    ]

    operator: Literal[
        "EQUALS",
        "NOT_EQUALS",
        "CONTAINS",
        "STARTS_WITH",
        "GREATER_THAN",
        "LESS_THAN",
        "GREATER_THAN_OR_EQUALS",
        "LESS_THAN_OR_EQUALS",
    ]

    value: str


class CollectorConfigFilterConditionUnionMember1(TypedDict, total=False):
    operator: Required[Literal["GREATER_THAN", "LESS_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN_OR_EQUALS"]]

    type: Required[Literal["CALL_DURATION"]]

    value: Required[str]


class CollectorConfigFilter(TypedDict, total=False):
    conditions: Required[
        List[Union[CollectorConfigFilterConditionUnionMember0, CollectorConfigFilterConditionUnionMember1]]
    ]


class CollectorConfig(TypedDict, total=False):
    kind: Required[Literal["collector"]]

    metrics: Required[List[Union[str, CollectorMetricConfig]]]

    modality: Required[Literal["voice", "chat", "call"]]

    name: Required[str]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    filters: Iterable[CollectorConfigFilter]

    status: Literal["ACTIVE", "INACTIVE"]


class MetricConfigOption(TypedDict, total=False):
    display_order: Required[Annotated[int, PropertyInfo(alias="displayOrder")]]

    label: Required[str]

    description: str


class MetricConfigScaleLabel(TypedDict, total=False):
    display_order: Required[Annotated[int, PropertyInfo(alias="displayOrder")]]

    label: Required[str]

    range_max: Required[Annotated[float, PropertyInfo(alias="rangeMax")]]

    range_min: Required[Annotated[float, PropertyInfo(alias="rangeMin")]]

    color_hex: Annotated[str, PropertyInfo(alias="colorHex")]

    description: str


class MetricConfig(TypedDict, total=False):
    kind: Required[Literal["metric"]]

    name: Required[str]

    prompt: Required[str]

    type: Required[Literal["BOOLEAN", "SCALE", "NUMERIC", "TEXT", "CLASSIFICATION"]]

    applicability_condition: Annotated[str, PropertyInfo(alias="applicabilityCondition")]

    calculation_type: Annotated[Literal["LLM_JUDGE"], PropertyInfo(alias="calculationType")]

    contexts: List[Literal["CALL", "SEGMENT", "TURN"]]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    false_label: Annotated[str, PropertyInfo(alias="falseLabel")]

    grades_short_calls: Annotated[bool, PropertyInfo(alias="gradesShortCalls")]

    max_selections: Annotated[int, PropertyInfo(alias="maxSelections")]

    options: Iterable[MetricConfigOption]

    participant_role: Annotated[Literal["AGENT", "CUSTOMER"], PropertyInfo(alias="participantRole")]

    scale_labels: Annotated[Iterable[MetricConfigScaleLabel], PropertyInfo(alias="scaleLabels")]

    scale_max: Annotated[int, PropertyInfo(alias="scaleMax")]

    scale_min: Annotated[int, PropertyInfo(alias="scaleMin")]

    scope: Literal["GLOBAL", "PER_PARTICIPANT"]

    true_label: Annotated[str, PropertyInfo(alias="trueLabel")]


class APICheckMetricConfigHTTPRequest(TypedDict, total=False):
    url: Required[str]

    body: str

    headers: Dict[str, str]

    max_attempts: Annotated[int, PropertyInfo(alias="maxAttempts")]

    method: Literal["GET", "POST"]

    timeout_ms: Annotated[int, PropertyInfo(alias="timeoutMs")]


class APICheckMetricConfig(TypedDict, total=False):
    calculation_type: Required[Annotated[Literal["HTTP_REQUEST"], PropertyInfo(alias="calculationType")]]

    http_request: Required[Annotated[APICheckMetricConfigHTTPRequest, PropertyInfo(alias="httpRequest")]]

    kind: Required[Literal["metric"]]

    name: Required[str]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    false_label: Annotated[str, PropertyInfo(alias="falseLabel")]

    grades_short_calls: Annotated[bool, PropertyInfo(alias="gradesShortCalls")]

    true_label: Annotated[str, PropertyInfo(alias="trueLabel")]


class ThresholdMetricConfig(TypedDict, total=False):
    calculation_type: Required[Annotated[Literal["THRESHOLD"], PropertyInfo(alias="calculationType")]]

    kind: Required[Literal["metric"]]

    name: Required[str]

    operator: Required[
        Literal["GREATER_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN", "LESS_THAN_OR_EQUALS", "EQUALS", "NOT_EQUALS"]
    ]

    source_metric: Required[Annotated[str, PropertyInfo(alias="sourceMetric")]]

    value: Required[Union[str, float, bool]]

    aggregation_mode: Annotated[
        Literal["EACH", "COUNT", "AVERAGE", "MIN", "MAX", "MEDIAN", "P95", "P99", "SUM"],
        PropertyInfo(alias="aggregationMode"),
    ]

    count_threshold: Annotated[int, PropertyInfo(alias="countThreshold")]

    false_label: Annotated[str, PropertyInfo(alias="falseLabel")]

    opens_issues: Annotated[bool, PropertyInfo(alias="opensIssues")]

    source_participant_role: Annotated[Literal["AGENT", "CUSTOMER"], PropertyInfo(alias="sourceParticipantRole")]

    source_variant: Annotated[str, PropertyInfo(alias="sourceVariant")]

    true_label: Annotated[str, PropertyInfo(alias="trueLabel")]


class SimulationPlanConfigAgentEndpoint(TypedDict, total=False):
    agent: Required[str]

    direction: Literal["INCOMING", "OUTGOING", "INCOMING_AND_OUTGOING"]

    environment: str

    value: str


class SimulationPlanMetricConfig(TypedDict, total=False):
    metric: Required[str]

    min_pass_rate: Annotated[float, PropertyInfo(alias="minPassRate")]

    pronunciation: CollectorMetricConfigPronunciation


class SimulationPlanConfigFlowSequenceStep(TypedDict, total=False):
    edge_case: Annotated[str, PropertyInfo(alias="edgeCase")]

    flow: str

    system: str

    variables: Dict[str, str]


class SimulationPlanConfigFlowSequenceCustomer(TypedDict, total=False):
    persona: Required[str]

    label: str

    variables: Dict[str, str]


class SimulationPlanConfigFlowSequence(TypedDict, total=False):
    name: Required[str]

    steps: Required[Iterable[SimulationPlanConfigFlowSequenceStep]]

    customers: Iterable[SimulationPlanConfigFlowSequenceCustomer]

    iterations: int

    on_step_failure: Annotated[Literal["stop", "continue"], PropertyInfo(alias="onStepFailure")]

    wait_between_steps_seconds: Annotated[int, PropertyInfo(alias="waitBetweenStepsSeconds")]


class SimulationPlanConfigFlow(TypedDict, total=False):
    edge_cases: Annotated[SequenceNotStr[str], PropertyInfo(alias="edgeCases")]

    environment_override: Annotated[str, PropertyInfo(alias="environmentOverride")]

    flow: str

    happy_path: Annotated[bool, PropertyInfo(alias="happyPath")]

    persona_override: Annotated[str, PropertyInfo(alias="personaOverride")]

    system: str


class SimulationPlanConfigNotifySlack(TypedDict, total=False):
    channel_id: Required[Annotated[str, PropertyInfo(alias="channelId")]]

    channel_name: Required[Annotated[str, PropertyInfo(alias="channelName")]]


class SimulationPlanConfigNotify(TypedDict, total=False):
    email: Union[bool, SequenceNotStr[str]]

    slack: Iterable[SimulationPlanConfigNotifySlack]


class SimulationPlanConfigScheduleUnionMember0(TypedDict, total=False):
    type: Required[Literal["hourly"]]

    enabled: bool

    end_date: Annotated[str, PropertyInfo(alias="endDate")]

    max_runs: Annotated[int, PropertyInfo(alias="maxRuns")]

    minute: int

    timezone: str


class SimulationPlanConfigScheduleUnionMember1(TypedDict, total=False):
    every_minutes: Required[Annotated[int, PropertyInfo(alias="everyMinutes")]]

    type: Required[Literal["interval"]]

    enabled: bool

    end_date: Annotated[str, PropertyInfo(alias="endDate")]

    max_runs: Annotated[int, PropertyInfo(alias="maxRuns")]

    timezone: str


class SimulationPlanConfigScheduleUnionMember2(TypedDict, total=False):
    time: Required[str]

    type: Required[Literal["daily"]]

    enabled: bool

    end_date: Annotated[str, PropertyInfo(alias="endDate")]

    max_runs: Annotated[int, PropertyInfo(alias="maxRuns")]

    timezone: str


class SimulationPlanConfigScheduleUnionMember3(TypedDict, total=False):
    days: Required[List[Literal["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]]]

    time: Required[str]

    type: Required[Literal["weekly"]]

    enabled: bool

    end_date: Annotated[str, PropertyInfo(alias="endDate")]

    max_runs: Annotated[int, PropertyInfo(alias="maxRuns")]

    timezone: str


class SimulationPlanConfigScheduleUnionMember4(TypedDict, total=False):
    day_of_month: Required[Annotated[int, PropertyInfo(alias="dayOfMonth")]]

    time: Required[str]

    type: Required[Literal["monthly"]]

    enabled: bool

    end_date: Annotated[str, PropertyInfo(alias="endDate")]

    max_runs: Annotated[int, PropertyInfo(alias="maxRuns")]

    timezone: str


class SimulationPlanConfigScheduleUnionMember5(TypedDict, total=False):
    at: Required[str]

    type: Required[Literal["once"]]

    enabled: bool

    timezone: str


class SimulationPlanConfig(TypedDict, total=False):
    agent_endpoints: Required[
        Annotated[Iterable[SimulationPlanConfigAgentEndpoint], PropertyInfo(alias="agentEndpoints")]
    ]

    direction: Required[Literal["INBOUND", "OUTBOUND"]]

    kind: Required[Literal["simulationPlan"]]

    max_duration_seconds: Required[Annotated[int, PropertyInfo(alias="maxDurationSeconds")]]

    metrics: Required[List[Union[str, SimulationPlanMetricConfig]]]

    name: Required[str]

    calls_per_second: Annotated[Optional[float], PropertyInfo(alias="callsPerSecond")]

    description: Optional[str]

    end_call_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="endCallPhrases")]

    end_call_reasons: Annotated[SequenceNotStr[str], PropertyInfo(alias="endCallReasons")]

    enrich_with_live_conversation: Annotated[bool, PropertyInfo(alias="enrichWithLiveConversation")]

    execution_mode: Annotated[
        Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"], PropertyInfo(alias="executionMode")
    ]

    flow_sequences: Annotated[Iterable[SimulationPlanConfigFlowSequence], PropertyInfo(alias="flowSequences")]

    flows: Iterable[SimulationPlanConfigFlow]

    include_automatic_metrics: Annotated[bool, PropertyInfo(alias="includeAutomaticMetrics")]

    include_flow_metrics: Annotated[bool, PropertyInfo(alias="includeFlowMetrics")]

    iterations: int

    max_concurrent_jobs: Annotated[int, PropertyInfo(alias="maxConcurrentJobs")]

    max_invalidated_retries: Annotated[int, PropertyInfo(alias="maxInvalidatedRetries")]

    max_no_response_retries: Annotated[int, PropertyInfo(alias="maxNoResponseRetries")]

    no_response_retry_backoff_seconds: Annotated[int, PropertyInfo(alias="noResponseRetryBackoffSeconds")]

    notify: SimulationPlanConfigNotify

    ramp_up_seconds: Annotated[Optional[int], PropertyInfo(alias="rampUpSeconds")]

    schedule: Union[
        SimulationPlanConfigScheduleUnionMember0,
        SimulationPlanConfigScheduleUnionMember1,
        SimulationPlanConfigScheduleUnionMember2,
        SimulationPlanConfigScheduleUnionMember3,
        SimulationPlanConfigScheduleUnionMember4,
        SimulationPlanConfigScheduleUnionMember5,
    ]

    silence_timeout_seconds: Annotated[int, PropertyInfo(alias="silenceTimeoutSeconds")]

    template: Literal["manual"]


class QaSimulationPlanConfigQuestion(TypedDict, total=False):
    ask: Required[str]

    expect: str

    name: str


class QaSimulationPlanConfig(TypedDict, total=False):
    agent_endpoints: Required[
        Annotated[Iterable[SimulationPlanConfigAgentEndpoint], PropertyInfo(alias="agentEndpoints")]
    ]

    direction: Required[Literal["INBOUND", "OUTBOUND"]]

    environment: Required[str]

    kind: Required[Literal["simulationPlan"]]

    max_duration_seconds: Required[Annotated[int, PropertyInfo(alias="maxDurationSeconds")]]

    name: Required[str]

    persona: Required[str]

    questions: Required[Iterable[QaSimulationPlanConfigQuestion]]

    template: Required[Literal["question-answer-check"]]

    calls_per_second: Annotated[Optional[float], PropertyInfo(alias="callsPerSecond")]

    description: Optional[str]

    end_call_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="endCallPhrases")]

    end_call_reasons: Annotated[SequenceNotStr[str], PropertyInfo(alias="endCallReasons")]

    enrich_with_live_conversation: Annotated[bool, PropertyInfo(alias="enrichWithLiveConversation")]

    execution_mode: Annotated[
        Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"], PropertyInfo(alias="executionMode")
    ]

    grade_with_knowledge_base: Annotated[bool, PropertyInfo(alias="gradeWithKnowledgeBase")]

    include_automatic_metrics: Annotated[bool, PropertyInfo(alias="includeAutomaticMetrics")]

    include_flow_metrics: Annotated[bool, PropertyInfo(alias="includeFlowMetrics")]

    iterations: int

    max_concurrent_jobs: Annotated[int, PropertyInfo(alias="maxConcurrentJobs")]

    max_invalidated_retries: Annotated[int, PropertyInfo(alias="maxInvalidatedRetries")]

    max_no_response_retries: Annotated[int, PropertyInfo(alias="maxNoResponseRetries")]

    metrics: SequenceNotStr[str]

    no_response_retry_backoff_seconds: Annotated[int, PropertyInfo(alias="noResponseRetryBackoffSeconds")]

    notify: SimulationPlanConfigNotify

    ramp_up_seconds: Annotated[Optional[int], PropertyInfo(alias="rampUpSeconds")]

    schedule: Union[
        SimulationPlanConfigScheduleUnionMember0,
        SimulationPlanConfigScheduleUnionMember1,
        SimulationPlanConfigScheduleUnionMember2,
        SimulationPlanConfigScheduleUnionMember3,
        SimulationPlanConfigScheduleUnionMember4,
        SimulationPlanConfigScheduleUnionMember5,
    ]

    silence_timeout_seconds: Annotated[int, PropertyInfo(alias="silenceTimeoutSeconds")]


class SimulationGroupConfigNotify(TypedDict, total=False):
    email: Union[bool, SequenceNotStr[str]]

    slack: Iterable[SimulationPlanConfigNotifySlack]


class SimulationGroupConfig(TypedDict, total=False):
    kind: Required[Literal["simulationGroup"]]

    name: Required[str]

    plans: Required[SequenceNotStr[str]]

    description: Optional[str]

    notify: SimulationGroupConfigNotify

    schedule: Union[
        SimulationPlanConfigScheduleUnionMember0,
        SimulationPlanConfigScheduleUnionMember1,
        SimulationPlanConfigScheduleUnionMember2,
        SimulationPlanConfigScheduleUnionMember3,
        SimulationPlanConfigScheduleUnionMember4,
        SimulationPlanConfigScheduleUnionMember5,
    ]


class AlertThresholdTrigger(TypedDict, total=False):
    metric: Required[str]

    type: Required[Literal["threshold"]]

    aggregation: Literal["COUNT", "RATE_PER_MINUTE", "MEAN", "SUM"]

    consecutive_open: Annotated[int, PropertyInfo(alias="consecutiveOpen")]

    consecutive_resolve: Annotated[int, PropertyInfo(alias="consecutiveResolve")]

    evaluation: Literal["WINDOW", "EACH_CALL"]

    filters: Iterable[CollectorConfigFilter]

    grouping: Literal["NONE", "BY_AGENT"]

    metric_variant: Annotated[str, PropertyInfo(alias="metricVariant")]

    min_sample_size: Annotated[int, PropertyInfo(alias="minSampleSize")]

    operator: Literal["GT", "GTE", "LT", "LTE"]

    resolve_when: Annotated[Literal["CHECKS_PASS", "NO_FAILURES_FOR"], PropertyInfo(alias="resolveWhen")]

    scope: Literal["ALL", "LIVE", "SIMULATED"]

    threshold_value: Annotated[float, PropertyInfo(alias="thresholdValue")]

    window_minutes: Annotated[int, PropertyInfo(alias="windowMinutes")]


class AlertEventTrigger(TypedDict, total=False):
    events: Required[
        List[
            Literal[
                "CALL_ANALYSIS_COMPLETED",
                "CALL_ANALYSIS_FAILED",
                "CALL_ANALYSIS_CANCELLED",
                "SIMULATION_RUN_PLAN_JOB_STARTED",
                "SIMULATION_RUN_PLAN_JOB_COMPLETED",
                "SIMULATION_RUN_PLAN_JOB_FAILED",
                "SIMULATION_RUN_PLAN_JOB_CANCELLED",
                "SIMULATION_JOB_STARTED",
                "SIMULATION_JOB_COMPLETED",
                "SIMULATION_JOB_FAILED",
                "SIMULATION_JOB_CANCELLED",
                "METRIC_COLLECTION_JOB_COMPLETED",
                "METRIC_COLLECTION_JOB_FAILED",
                "CHAT_ANALYSIS_COMPLETED",
                "CHAT_ANALYSIS_FAILED",
                "ISSUE_OPENED",
                "ISSUE_RESOLVED",
                "SIMULATION_RESOURCE_GENERATION_COMPLETED",
                "SIMULATION_RESOURCE_GENERATION_FAILED",
            ]
        ]
    ]

    type: Required[Literal["event"]]


class AlertSimulationTrigger(TypedDict, total=False):
    conditions: Required[List[Literal["SUCCESS", "FAILURE", "THRESHOLD_FAILED"]]]

    type: Required[Literal["simulation"]]

    delivery_format: Annotated[Literal["MESSAGE", "PDF"], PropertyInfo(alias="deliveryFormat")]

    plan: str


class AlertConfigAction(TypedDict, total=False):
    slack: Iterable[SimulationPlanConfigNotifySlack]

    webhooks: SequenceNotStr[str]


class AlertConfig(TypedDict, total=False):
    kind: Required[Literal["alert"]]

    name: Required[str]

    trigger: Required[Union[AlertThresholdTrigger, AlertEventTrigger, AlertSimulationTrigger]]

    actions: AlertConfigAction

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    enabled: bool


class ToolConfigHandlerUnionMember0(TypedDict, total=False):
    type: Required[Literal["http"]]

    url: Required[str]

    body: str

    headers: Dict[str, str]

    method: Literal["GET", "POST", "PUT", "PATCH", "DELETE"]

    timeout_ms: Annotated[int, PropertyInfo(alias="timeoutMs")]


class ToolConfigHandlerUnionMember1AppointmentType(TypedDict, total=False):
    name: Required[str]

    calendar_target: Annotated[Optional[str], PropertyInfo(alias="calendarTarget")]

    duration_minutes: Annotated[Optional[int], PropertyInfo(alias="durationMinutes")]

    event_type_id: Annotated[Optional[int], PropertyInfo(alias="eventTypeId")]

    event_type_uri: Annotated[Optional[str], PropertyInfo(alias="eventTypeUri")]

    go_high_level_calendar: Annotated[Optional[str], PropertyInfo(alias="goHighLevelCalendar")]

    when_to_use: Annotated[Optional[str], PropertyInfo(alias="whenToUse")]


class ToolConfigHandlerUnionMember1(TypedDict, total=False):
    appointment_types: Required[
        Annotated[Iterable[ToolConfigHandlerUnionMember1AppointmentType], PropertyInfo(alias="appointmentTypes")]
    ]

    calendar_connection: Required[Annotated[str, PropertyInfo(alias="calendarConnection")]]

    operation: Required[
        Literal["CHECK_AVAILABILITY", "BOOK", "LOOKUP_BOOKING", "RESCHEDULE", "CANCEL", "LIST_BOOKINGS"]
    ]

    type: Required[Literal["calendar"]]

    simulate: Optional[bool]


class ToolConfigHandlerUnionMember2BriefingUnionMember0(TypedDict, total=False):
    text: Required[str]

    type: Required[Literal["text"]]


class ToolConfigHandlerUnionMember2BriefingUnionMember1(TypedDict, total=False):
    type: Required[Literal["summary"]]


class ToolConfigHandlerUnionMember2Lookup(TypedDict, total=False):
    url: Required[str]

    body: str

    headers: Dict[str, str]

    method: Literal["GET", "POST", "PUT", "PATCH", "DELETE"]

    timeout_ms: Annotated[int, PropertyInfo(alias="timeoutMs")]


class ToolConfigHandlerUnionMember2(TypedDict, total=False):
    type: Required[Literal["transfer"]]

    briefing: Union[
        ToolConfigHandlerUnionMember2BriefingUnionMember0, ToolConfigHandlerUnionMember2BriefingUnionMember1
    ]

    extension: str

    headers: Dict[str, str]

    lookup: ToolConfigHandlerUnionMember2Lookup

    to: str


class ToolDeviceHandler(TypedDict, total=False):
    type: Required[Literal["device"]]

    timeout_ms: Annotated[int, PropertyInfo(alias="timeoutMs")]


class ToolConfigMessage(TypedDict, total=False):
    before: str

    failure: str

    slow: str


class ToolConfig(TypedDict, total=False):
    kind: Required[Literal["tool"]]

    name: Required[str]

    agent: str

    changes_data: Annotated[bool, PropertyInfo(alias="changesData")]

    description: Optional[str]

    expected_result: Annotated[Optional[str], PropertyInfo(alias="expectedResult")]

    handler: Union[
        ToolConfigHandlerUnionMember0, ToolConfigHandlerUnionMember1, ToolConfigHandlerUnionMember2, ToolDeviceHandler
    ]

    in_tests: Annotated[Optional[Literal["REAL", "MOCK"]], PropertyInfo(alias="inTests")]
    """
    What the tool does in tests: `REAL` really calls it, `MOCK` never does and gives
    its mock answers, or "Done." without one that fits. `null` takes the choice
    back. A new tool that changes data starts as `MOCK` when this is left out.
    """

    invocation_criteria: Annotated[Optional[str], PropertyInfo(alias="invocationCriteria")]

    messages: ToolConfigMessage

    mock_answers: Annotated[Iterable[AgentConfigDeviceToolToolAnswer], PropertyInfo(alias="mockAnswers")]

    parameters: Dict[str, Literal["string", "number", "boolean"]]

    response_fields: Annotated[SequenceNotStr[str], PropertyInfo(alias="responseFields")]


class DashboardConfigFilter(TypedDict, total=False):
    type: Required[
        Literal["METRIC_PROPERTY", "CALL_PROPERTY", "AGENT_PROPERTY", "CALL_ID", "MODALITY", "DATASET", "METRIC_VALUE"]
    ]

    operator: Literal[
        "EQUALS",
        "NOT_EQUALS",
        "GREATER_THAN",
        "GREATER_THAN_OR_EQUAL_TO",
        "LESS_THAN",
        "LESS_THAN_OR_EQUAL_TO",
        "CONTAINS",
        "STARTS_WITH",
        "IS_SET",
        "IS_NOT_SET",
    ]

    property: str

    value: Union[str, float, bool]


class DashboardConfigTimeRangeUnionMember0(TypedDict, total=False):
    type: Required[Literal["LAST"]]

    unit: Required[Literal["DAYS", "WEEKS", "MONTHS"]]

    value: Required[int]


class DashboardConfigTimeRangeUnionMember1(TypedDict, total=False):
    period: Required[
        Literal["TODAY", "YESTERDAY", "THIS_WEEK", "LAST_WEEK", "THIS_MONTH", "LAST_MONTH", "THIS_YEAR", "LAST_YEAR"]
    ]

    type: Required[Literal["CALENDAR_ALIGNED"]]


class DashboardConfigTimeRangeUnionMember2(TypedDict, total=False):
    from_: Required[Annotated[str, PropertyInfo(alias="from")]]

    to: Required[str]

    type: Required[Literal["FIXED"]]


class DashboardConfigTimeRangeUnionMember3(TypedDict, total=False):
    from_: Required[Annotated[str, PropertyInfo(alias="from")]]

    type: Required[Literal["SINCE"]]


class DashboardConfigWidgetMeasureBreakdown(TypedDict, total=False):
    type: Required[Literal["METRIC_PROPERTY", "CALL_PROPERTY", "AGENT_PROPERTY", "DATASET"]]

    property: str


class DashboardConfigWidgetMeasure(TypedDict, total=False):
    aggregation: Literal["COUNT", "AVG", "MIN", "MAX", "SUM", "MEDIAN", "PERCENTILE", "PASS_RATE"]

    breakdown: DashboardConfigWidgetMeasureBreakdown

    color: Literal[
        "GREEN", "RED", "ORANGE", "PURPLE", "GREY", "BLUE", "PEACH", "TEAL", "INDIGO", "AMBER", "ROSE", "CYAN"
    ]

    distinct_by: Annotated[Literal["NONE", "CALL"], PropertyInfo(alias="distinctBy")]

    filters: Iterable[DashboardConfigFilter]

    is_baseline: Annotated[bool, PropertyInfo(alias="isBaseline")]

    metric: str

    nested_aggregation: Annotated[
        Literal["COUNT", "AVG", "MIN", "MAX", "SUM", "MEDIAN", "PERCENTILE", "PASS_RATE"],
        PropertyInfo(alias="nestedAggregation"),
    ]

    nested_aggregation_percentile: Annotated[int, PropertyInfo(alias="nestedAggregationPercentile")]

    pass_operator: Annotated[
        Literal[
            "EQUALS",
            "NOT_EQUALS",
            "GREATER_THAN",
            "GREATER_THAN_OR_EQUAL_TO",
            "LESS_THAN",
            "LESS_THAN_OR_EQUAL_TO",
            "CONTAINS",
            "STARTS_WITH",
        ],
        PropertyInfo(alias="passOperator"),
    ]

    pass_value: Annotated[Union[str, float, bool], PropertyInfo(alias="passValue")]

    percentile: int

    type: Literal["METRIC", "CONVERSATION", "UPTIME"]


class DashboardConfigWidgetComparisonGroup(TypedDict, total=False):
    filters: Required[Iterable[DashboardConfigFilter]]

    name: Required[str]

    color: Literal[
        "GREEN", "RED", "ORANGE", "PURPLE", "GREY", "BLUE", "PEACH", "TEAL", "INDIGO", "AMBER", "ROSE", "CYAN"
    ]


class DashboardConfigWidget(TypedDict, total=False):
    measures: Required[Iterable[DashboardConfigWidgetMeasure]]

    name: Required[str]

    comparison_groups: Annotated[Iterable[DashboardConfigWidgetComparisonGroup], PropertyInfo(alias="comparisonGroups")]

    comparison_mode: Annotated[Literal["NONE", "PREVIOUS_PERIOD"], PropertyInfo(alias="comparisonMode")]

    description: str

    display: Literal["LINE", "NUMBER", "RADAR", "STACKED_BAR", "TABLE"]

    filters: Iterable[DashboardConfigFilter]

    interval: Literal["HOUR", "DAY", "WEEK", "MONTH"]

    size: Literal["SMALL", "MEDIUM", "LARGE", "EXTRA_LARGE"]


class DashboardConfig(TypedDict, total=False):
    kind: Required[Literal["dashboard"]]

    name: Required[str]

    description: str

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    filters: Iterable[DashboardConfigFilter]

    is_default: Annotated[bool, PropertyInfo(alias="isDefault")]

    time_range: Annotated[
        Union[
            DashboardConfigTimeRangeUnionMember0,
            DashboardConfigTimeRangeUnionMember1,
            DashboardConfigTimeRangeUnionMember2,
            DashboardConfigTimeRangeUnionMember3,
        ],
        PropertyInfo(alias="timeRange"),
    ]

    widgets: Iterable[DashboardConfigWidget]


class LiveReportConfigFilter(TypedDict, total=False):
    type: Required[Literal["CALL_PROPERTY", "MODALITY", "DATASET", "METRIC_VALUE"]]

    operator: Literal[
        "EQUALS",
        "NOT_EQUALS",
        "GREATER_THAN",
        "GREATER_THAN_OR_EQUAL_TO",
        "LESS_THAN",
        "LESS_THAN_OR_EQUAL_TO",
        "CONTAINS",
        "STARTS_WITH",
        "IS_SET",
        "IS_NOT_SET",
    ]

    property: str

    value: Union[str, float, bool]


class LiveReportConfigTarget(TypedDict, total=False):
    metric: Required[str]

    value: Required[float]

    aggregation: Literal["PASS_RATE", "AVG", "MEDIAN", "PERCENTILE", "MIN", "MAX"]

    comparator: Literal["AT_LEAST", "AT_MOST"]

    label: str

    pass_operator: Annotated[
        Literal[
            "EQUALS", "NOT_EQUALS", "GREATER_THAN", "GREATER_THAN_OR_EQUAL_TO", "LESS_THAN", "LESS_THAN_OR_EQUAL_TO"
        ],
        PropertyInfo(alias="passOperator"),
    ]

    pass_value: Annotated[Union[str, float, bool], PropertyInfo(alias="passValue")]

    percentile: int


class LiveReportConfig(TypedDict, total=False):
    kind: Required[Literal["liveReport"]]

    name: Required[str]

    agent: str

    cadence: Literal["DAILY", "WEEKLY", "MONTHLY"]

    dashboard: str

    delivery_hour: Annotated[int, PropertyInfo(alias="deliveryHour")]

    description: str

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    enabled: bool

    filters: Iterable[LiveReportConfigFilter]

    include_transcript_excerpts: Annotated[bool, PropertyInfo(alias="includeTranscriptExcerpts")]

    notify: SimulationGroupConfigNotify

    targets: Iterable[LiveReportConfigTarget]

    timezone: str


class PronunciationListConfigEntryUnionMember1Pronunciation(TypedDict, total=False):
    ipa: Required[str]


class PronunciationListConfigEntryUnionMember1(TypedDict, total=False):
    word: Required[str]

    pronunciations: Iterable[PronunciationListConfigEntryUnionMember1Pronunciation]


class PronunciationListConfig(TypedDict, total=False):
    kind: Required[Literal["pronunciationList"]]

    language: Required[str]

    name: Required[str]

    description: str

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    entries: List[Union[str, PronunciationListConfigEntryUnionMember1]]


class KnowledgeBaseConfig(TypedDict, total=False):
    kind: Required[Literal["knowledgeBase"]]

    name: Required[str]

    content: str

    description: str

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    url: str


class ProjectConfigMember(TypedDict, total=False):
    email: Required[str]

    role: Required[Literal["OWNER", "ADMIN", "MEMBER", "VIEWER"]]


class ProjectConfig(TypedDict, total=False):
    kind: Required[Literal["project"]]

    name: Required[str]

    category: Literal[
        "HEALTHCARE",
        "FINANCIAL",
        "RETAIL",
        "HOSPITALITY",
        "AUTOMOTIVE",
        "GOVERNMENT",
        "EDUCATION",
        "REAL_ESTATE",
        "OTHER",
    ]

    data_storage_region: Annotated[Literal["US_EAST_1", "EU_WEST_1"], PropertyInfo(alias="dataStorageRegion")]

    description: str

    display_name: Annotated[str, PropertyInfo(alias="displayName")]

    issue_sensitivity: Annotated[Literal["LOW", "NORMAL", "HIGH"], PropertyInfo(alias="issueSensitivity")]

    members: Iterable[ProjectConfigMember]

    resources: List[
        Union[
            AgentConfig,
            HTTPRequestDefinitionConfig,
            PersonaConfig,
            ImprovFlowConfig,
            ScriptedFlowConfig,
            CollectorConfig,
            MetricConfig,
            APICheckMetricConfig,
            ThresholdMetricConfig,
            SimulationPlanConfig,
            QaSimulationPlanConfig,
            SimulationGroupConfig,
            AlertConfig,
            ToolConfig,
            DashboardConfig,
            LiveReportConfig,
            PronunciationListConfig,
            KnowledgeBaseConfig,
        ]
    ]


class SourceAgentValueFile(TypedDict, total=False):
    at: Required[str]

    file: Required[str]


class SourceAgent(TypedDict, total=False):
    name: Required[str]
    """The name the config gives the agent"""

    file: str
    """The config file of the agent, from the top of the repository"""

    project: str
    """The project the agent is listed under, in a bundle sent with an organization key"""

    value_files: Annotated[Iterable[SourceAgentValueFile], PropertyInfo(alias="valueFiles")]
    """
    The files its values were loaded from with `file://`. `at` is where the value
    is, such as `prompt` or `settings.subAgents.0.systemPrompt`
    """


class Source(TypedDict, total=False):
    agents: Iterable[SourceAgent]

    branch: str

    commit_sha: Annotated[str, PropertyInfo(alias="commitSha")]

    origin: Literal["GITHUB_ACTIONS", "GIT"]
    """Whether the client read this from a GitHub Actions run or from git in the folder"""

    repository: str
    """The repository on its host, without an address or a sign-in"""

    repository_host: Annotated[str, PropertyInfo(alias="repositoryHost")]

    root: str
    """
    The folder the paths in the config are read from, from the top of the
    repository: the config folder, or for a TypeScript config the folder the apply
    ran in. Empty when it is the top itself
    """

    when_unchanged: Annotated[Literal["SAVE", "SAVE_BRANCH", "KEEP"], PropertyInfo(alias="whenUnchanged")]
    """
    What an apply that changes nothing does with the repository and branch Roark
    already has for an agent. `SAVE`, also when left out: this apply takes their
    place. `SAVE_BRANCH`: its branch does, in the same repository only. `KEEP`: both
    stay. What stayed is in `keptSources`. An apply that changes something always
    takes their place
    """


class ConfigApplyParams(TypedDict, total=False):
    resources: Required[
        List[
            Union[
                Union[
                    AgentConfig,
                    HTTPRequestDefinitionConfig,
                    PersonaConfig,
                    ImprovFlowConfig,
                    ScriptedFlowConfig,
                    CollectorConfig,
                    MetricConfig,
                    APICheckMetricConfig,
                    ThresholdMetricConfig,
                    SimulationPlanConfig,
                    QaSimulationPlanConfig,
                    SimulationGroupConfig,
                    AlertConfig,
                    ToolConfig,
                    DashboardConfig,
                    LiveReportConfig,
                    PronunciationListConfig,
                    KnowledgeBaseConfig,
                ],
                ProjectConfig,
            ]
        ]
    ]

    prune: bool

    save_as_draft: Annotated[bool, PropertyInfo(alias="saveAsDraft")]

    source: Source

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .config_flow_step import ConfigFlowStep

__all__ = [
    "Bundle",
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


class AgentConfigAutoimprove(BaseModel):
    autopilot: Optional[Literal["PREPARE", "OFF"]] = None

    locked: Optional[
        List[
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
    ] = None


class AgentConfigDeviceToolToolAnswer(BaseModel):
    """
    One mock answer of a tool. `argumentMatch` lists the arguments it is for, by
    name, and without it the answer is for every call. `outcome` is what the tool
    does: `ANSWERS` (the default) gives `response`, `FAILS` says that it failed,
    with `message`, `NO_ANSWER` says nothing until its time is up, and
    `NOT_CONNECTED` cannot be reached. `responses` are given one after the other,
    then `response`. `response` and `responses` go only with `ANSWERS`, and
    `message` only with `FAILS`.
    """

    argument_match: Optional[Dict[str, Union[str, float, bool, None]]] = FieldInfo(alias="argumentMatch", default=None)

    message: Optional[str] = None

    outcome: Optional[Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"]] = None

    response: Optional[object] = None

    responses: Optional[List[object]] = None


class AgentConfigDeviceToolToolParameter(BaseModel):
    type: Literal["object"]

    defs: Optional[Dict[str, Dict[str, object]]] = FieldInfo(alias="$defs", default=None)

    definitions: Optional[Dict[str, Dict[str, object]]] = None

    properties: Optional[Dict[str, Dict[str, object]]] = None

    required: Optional[List[str]] = None


class AgentConfigDeviceToolTool(BaseModel):
    """
    One tool the device brings, as the device sends it, and with `answers` what it
    answers in tests. No test reaches a real device. Left out, `answers` stay as
    they are.
    """

    description: str

    name: str

    answers: Optional[List[AgentConfigDeviceToolToolAnswer]] = None

    changes_data: Optional[bool] = FieldInfo(alias="changesData", default=None)

    parameters: Optional[AgentConfigDeviceToolToolParameter] = None

    timeout_ms: Optional[int] = FieldInfo(alias="timeoutMs", default=None)


class AgentConfigDeviceTool(BaseModel):
    """
    What the device the agent runs on brings to a call: its tools, and what it says
    about where it is. Tests use it when the agent's `deviceToolSource` is `DEVICE`,
    and always mock its tools.
    """

    tools: List[AgentConfigDeviceToolTool]
    """The tools of the device, at most 64, and 64 KB as JSON without their answers."""

    name: Optional[str] = None
    """A name for the device, shown where a test used it."""

    place: Optional[str] = None
    """What a device would tell the agent about where it is, at most 8192 bytes."""

    timezone: Optional[str] = None
    """
    The IANA timezone of the place. The agent is told the current time there when a
    test starts.
    """


class AgentConfigEndpoint(BaseModel):
    direction: Optional[Literal["INCOMING", "OUTGOING", "INCOMING_AND_OUTGOING"]] = None

    environment: Optional[str] = None

    outbound_dial_http_request_definition: Optional[str] = FieldInfo(
        alias="outboundDialHttpRequestDefinition", default=None
    )

    outbound_dial_type: Optional[Literal["NONE", "HTTP_REQUEST"]] = FieldInfo(alias="outboundDialType", default=None)

    type: Optional[Literal["PHONE", "WEBSOCKET"]] = None

    value: Optional[str] = None


class AgentConfigLlm(BaseModel):
    model: str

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


class AgentConfigSettingSubAgentHandoff(BaseModel):
    description: str

    to: str

    history: Optional[Literal["SHARED", "NONE"]] = None

    note: Optional[str] = None

    once: Optional[bool] = None


class AgentConfigSettingSubAgentModelConfigUnionMember0Llm(BaseModel):
    model: str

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

    max_tokens: Optional[int] = FieldInfo(alias="maxTokens", default=None)

    temperature: Optional[float] = None


class AgentConfigSettingSubAgentModelConfigUnionMember0Stt(BaseModel):
    model: str

    provider: Literal[
        "DEEPGRAM", "OPENAI_WHISPER", "SPEECHMATICS", "ASSEMBLYAI", "ELEVENLABS", "SONIOX", "SMALLEST", "AIRCAPS"
    ]

    endpointing_ms: Optional[int] = FieldInfo(alias="endpointingMs", default=None)

    keyterms: Optional[List[str]] = None

    smart_format: Optional[bool] = FieldInfo(alias="smartFormat", default=None)

    turn_detection: Optional[Literal["pipeline", "provider"]] = FieldInfo(alias="turnDetection", default=None)


class AgentConfigSettingSubAgentModelConfigUnionMember0Tt(BaseModel):
    model: str

    provider: Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]

    voice_id: str = FieldInfo(alias="voiceId")

    similarity_boost: Optional[float] = FieldInfo(alias="similarityBoost", default=None)

    speed: Optional[float] = None

    stability: Optional[float] = None


class AgentConfigSettingSubAgentModelConfigUnionMember0(BaseModel):
    llm: List[AgentConfigSettingSubAgentModelConfigUnionMember0Llm]

    stt: List[AgentConfigSettingSubAgentModelConfigUnionMember0Stt]

    tts: List[AgentConfigSettingSubAgentModelConfigUnionMember0Tt]

    type: Literal["CASCADE"]


class AgentConfigSettingSubAgentModelConfigUnionMember1SpeechToSpeech(BaseModel):
    model: str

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

    backend_model: Optional[str] = FieldInfo(alias="backendModel", default=None)

    backend_reasoning_effort: Optional[Literal["low", "medium", "high"]] = FieldInfo(
        alias="backendReasoningEffort", default=None
    )

    max_output_tokens: Optional[int] = FieldInfo(alias="maxOutputTokens", default=None)

    temperature: Optional[float] = None

    voice: Optional[str] = None


class AgentConfigSettingSubAgentModelConfigUnionMember1(BaseModel):
    speech_to_speech: AgentConfigSettingSubAgentModelConfigUnionMember1SpeechToSpeech = FieldInfo(
        alias="speechToSpeech"
    )

    type: Literal["SPEECH_TO_SPEECH"]


class AgentConfigSettingSubAgent(BaseModel):
    key: str

    handoffs: Optional[List[AgentConfigSettingSubAgentHandoff]] = None

    is_initial: Optional[bool] = FieldInfo(alias="isInitial", default=None)

    model_configs: Optional[
        List[
            Union[AgentConfigSettingSubAgentModelConfigUnionMember0, AgentConfigSettingSubAgentModelConfigUnionMember1]
        ]
    ] = FieldInfo(alias="modelConfigs", default=None)

    name: Optional[str] = None

    system_prompt: Optional[str] = FieldInfo(alias="systemPrompt", default=None)

    tools: Optional[List[str]] = None


class AgentConfigSettingTurnTakingAircap(BaseModel):
    end_certainty: Optional[float] = FieldInfo(alias="endCertainty", default=None)

    max_silence_secs: Optional[float] = FieldInfo(alias="maxSilenceSecs", default=None)

    speech_eagerness: Optional[Literal["high", "medium", "low"]] = FieldInfo(alias="speechEagerness", default=None)

    speech_level: Optional[float] = FieldInfo(alias="speechLevel", default=None)

    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)


class AgentConfigSettingTurnTakingDeepgramFlux(BaseModel):
    end_certainty: Optional[float] = FieldInfo(alias="endCertainty", default=None)

    max_silence_secs: Optional[float] = FieldInfo(alias="maxSilenceSecs", default=None)


class AgentConfigSettingTurnTakingElevenRealtime(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None


class AgentConfigSettingTurnTakingGeminiLive(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    pre_speech_secs: Optional[float] = FieldInfo(alias="preSpeechSecs", default=None)

    speech_eagerness: Optional[Literal["high", "low"]] = FieldInfo(alias="speechEagerness", default=None)

    speech_pickup: Optional[Literal["easily", "clear"]] = FieldInfo(alias="speechPickup", default=None)

    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)


class AgentConfigSettingTurnTakingNovaSonic(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    speech_eagerness: Optional[Literal["high", "medium", "low"]] = FieldInfo(alias="speechEagerness", default=None)


class AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember0(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    noise_filter: Optional[Literal["none", "near", "far"]] = FieldInfo(alias="noiseFilter", default=None)

    noise_filter_strength: Optional[float] = FieldInfo(alias="noiseFilterStrength", default=None)

    pre_speech_secs: Optional[float] = FieldInfo(alias="preSpeechSecs", default=None)

    speech_level: Optional[float] = FieldInfo(alias="speechLevel", default=None)

    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)

    type: Optional[Literal["pauses"]] = None


class AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember1(BaseModel):
    type: Literal["meaning"]

    detector: Optional[Literal["roark", "model"]] = None

    noise_filter: Optional[Literal["none", "near", "far"]] = FieldInfo(alias="noiseFilter", default=None)

    noise_filter_strength: Optional[float] = FieldInfo(alias="noiseFilterStrength", default=None)

    speech_eagerness: Optional[Literal["high", "medium", "low"]] = FieldInfo(alias="speechEagerness", default=None)


class AgentConfigSettingTurnTakingPhonic(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    interrupt_min_words: Optional[int] = FieldInfo(alias="interruptMinWords", default=None)

    speech_eagerness: Optional[Literal["high", "medium", "relaxed", "measured", "low", "lowest"]] = FieldInfo(
        alias="speechEagerness", default=None
    )


class AgentConfigSettingTurnTakingRimePrism(BaseModel):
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


class AgentConfigSettingTurnTakingRoark(BaseModel):
    interrupt_min_speech_secs: Optional[float] = FieldInfo(alias="interruptMinSpeechSecs", default=None)

    interrupt_min_words: Optional[int] = FieldInfo(alias="interruptMinWords", default=None)

    interrupt_phrases: Optional[List[str]] = FieldInfo(alias="interruptPhrases", default=None)


class AgentConfigSettingTurnTakingSoniox(BaseModel):
    end_readiness: Optional[float] = FieldInfo(alias="endReadiness", default=None)

    end_sooner: Optional[Literal["none", "little", "more", "most"]] = FieldInfo(alias="endSooner", default=None)

    max_silence_secs: Optional[float] = FieldInfo(alias="maxSilenceSecs", default=None)


class AgentConfigSettingTurnTakingSpeechmaticsAgent(BaseModel):
    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)


class AgentConfigSettingTurnTakingUltravox(BaseModel):
    detector: Optional[Literal["roark", "model"]] = None

    interrupt_min_speech_secs: Optional[float] = FieldInfo(alias="interruptMinSpeechSecs", default=None)

    speech_level: Optional[float] = FieldInfo(alias="speechLevel", default=None)

    start_secs: Optional[float] = FieldInfo(alias="startSecs", default=None)

    stop_secs: Optional[float] = FieldInfo(alias="stopSecs", default=None)


class AgentConfigSettingTurnTaking(BaseModel):
    aircaps: Optional[AgentConfigSettingTurnTakingAircap] = None

    deepgram_flux: Optional[AgentConfigSettingTurnTakingDeepgramFlux] = FieldInfo(alias="deepgramFlux", default=None)

    eleven_realtime: Optional[AgentConfigSettingTurnTakingElevenRealtime] = FieldInfo(
        alias="elevenRealtime", default=None
    )

    gemini_live: Optional[AgentConfigSettingTurnTakingGeminiLive] = FieldInfo(alias="geminiLive", default=None)

    grok_voice: Optional[AgentConfigSettingTurnTakingElevenRealtime] = FieldInfo(alias="grokVoice", default=None)

    nova_sonic: Optional[AgentConfigSettingTurnTakingNovaSonic] = FieldInfo(alias="novaSonic", default=None)

    openai_live: Optional[AgentConfigSettingTurnTakingNovaSonic] = FieldInfo(alias="openaiLive", default=None)

    openai_realtime: Optional[
        Union[
            AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember0,
            AgentConfigSettingTurnTakingOpenaiRealtimeUnionMember1,
        ]
    ] = FieldInfo(alias="openaiRealtime", default=None)

    phonic: Optional[AgentConfigSettingTurnTakingPhonic] = None

    rime_prism: Optional[AgentConfigSettingTurnTakingRimePrism] = FieldInfo(alias="rimePrism", default=None)

    roark: Optional[AgentConfigSettingTurnTakingRoark] = None

    smallest_hydra: Optional[AgentConfigSettingTurnTakingElevenRealtime] = FieldInfo(
        alias="smallestHydra", default=None
    )

    smallest_pulse: Optional[Dict[str, object]] = FieldInfo(alias="smallestPulse", default=None)

    soniox: Optional[AgentConfigSettingTurnTakingSoniox] = None

    speechmatics_agent: Optional[AgentConfigSettingTurnTakingSpeechmaticsAgent] = FieldInfo(
        alias="speechmaticsAgent", default=None
    )

    ultravox: Optional[AgentConfigSettingTurnTakingUltravox] = None


class AgentConfigSetting(BaseModel):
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
    ] = FieldInfo(alias="backgroundNoise", default=None)

    background_noise_url: Optional[str] = FieldInfo(alias="backgroundNoiseUrl", default=None)

    background_noise_volume: Optional[float] = FieldInfo(alias="backgroundNoiseVolume", default=None)

    call_max_duration_seconds: Optional[int] = FieldInfo(alias="callMaxDurationSeconds", default=None)

    call_silence_timeout_seconds: Optional[int] = FieldInfo(alias="callSilenceTimeoutSeconds", default=None)

    chat_inactivity_timeout_seconds: Optional[int] = FieldInfo(alias="chatInactivityTimeoutSeconds", default=None)

    chat_max_duration_seconds: Optional[int] = FieldInfo(alias="chatMaxDurationSeconds", default=None)

    device_tool_source: Optional[Literal["AGENT", "DEVICE"]] = FieldInfo(alias="deviceToolSource", default=None)

    end_call_goodbye_message: Optional[str] = FieldInfo(alias="endCallGoodbyeMessage", default=None)

    end_call_goodbye_mode: Optional[Literal["MODEL_DECIDES", "SPEAK_TEXT", "SAY_NOTHING"]] = FieldInfo(
        alias="endCallGoodbyeMode", default=None
    )

    end_detection_phrases: Optional[List[str]] = FieldInfo(alias="endDetectionPhrases", default=None)

    end_detection_reasons: Optional[List[str]] = FieldInfo(alias="endDetectionReasons", default=None)

    first_message: Optional[str] = FieldInfo(alias="firstMessage", default=None)

    first_message_audio_url: Optional[str] = FieldInfo(alias="firstMessageAudioUrl", default=None)

    first_message_mode: Optional[Literal["SPEAK_TEXT", "PLAY_AUDIO", "WAIT_FOR_CALLER"]] = FieldInfo(
        alias="firstMessageMode", default=None
    )

    idle_max_count: Optional[int] = FieldInfo(alias="idleMaxCount", default=None)

    idle_messages: Optional[List[str]] = FieldInfo(alias="idleMessages", default=None)

    idle_timeout_seconds: Optional[int] = FieldInfo(alias="idleTimeoutSeconds", default=None)

    interruption_mode: Optional[Literal["ALLOW", "BLOCK"]] = FieldInfo(alias="interruptionMode", default=None)

    knowledge_bases: Optional[List[str]] = FieldInfo(alias="knowledgeBases", default=None)

    language: Optional[str] = None

    modalities: Optional[List[Literal["voice", "chat", "call"]]] = None

    sub_agents: Optional[List[AgentConfigSettingSubAgent]] = FieldInfo(alias="subAgents", default=None)

    turn_taking: Optional[AgentConfigSettingTurnTaking] = FieldInfo(alias="turnTaking", default=None)

    vad_max_silence_secs: Optional[float] = FieldInfo(alias="vadMaxSilenceSecs", default=None)

    vad_start_secs: Optional[float] = FieldInfo(alias="vadStartSecs", default=None)

    vad_stop_secs: Optional[float] = FieldInfo(alias="vadStopSecs", default=None)

    voice_isolation_mode: Optional[Literal["OFF", "ON"]] = FieldInfo(alias="voiceIsolationMode", default=None)

    voice_isolation_provider: Optional[Literal["NEARFIELD"]] = FieldInfo(alias="voiceIsolationProvider", default=None)

    while_tool_runs_after_seconds: Optional[int] = FieldInfo(alias="whileToolRunsAfterSeconds", default=None)

    while_tool_runs_message: Optional[str] = FieldInfo(alias="whileToolRunsMessage", default=None)

    while_tool_runs_mode: Optional[Literal["MODEL_DECIDES", "SAY_NOTHING", "SPEAK_TEXT"]] = FieldInfo(
        alias="whileToolRunsMode", default=None
    )


class AgentConfigStt(BaseModel):
    model: str

    provider: Literal[
        "DEEPGRAM", "OPENAI_WHISPER", "SPEECHMATICS", "ASSEMBLYAI", "ELEVENLABS", "SONIOX", "SMALLEST", "AIRCAPS"
    ]


class AgentConfigTt(BaseModel):
    provider: Literal["CARTESIA", "ELEVENLABS", "OPENAI", "RIME", "ASSEMBLYAI", "DEEPGRAM", "FISH_AUDIO", "SMALLEST"]

    voice_id: str = FieldInfo(alias="voiceId")

    model: Optional[str] = None


class AgentConfig(BaseModel):
    kind: Literal["agent"]

    name: str

    autoimprove: Optional[AgentConfigAutoimprove] = None

    custom_id: Optional[str] = FieldInfo(alias="customId", default=None)

    description: Optional[str] = None

    device_tools: Optional[AgentConfigDeviceTool] = FieldInfo(alias="deviceTools", default=None)

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    endpoints: Optional[List[AgentConfigEndpoint]] = None

    greeting: Optional[str] = None

    job_description: Optional[str] = FieldInfo(alias="jobDescription", default=None)

    knowledge_bases: Optional[List[str]] = FieldInfo(alias="knowledgeBases", default=None)

    language: Optional[str] = None

    llm: Optional[AgentConfigLlm] = None

    modalities: Optional[List[Literal["voice", "chat", "call"]]] = None

    prompt: Optional[str] = None

    provider: Optional[
        Literal[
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
    ] = None

    set_up_metrics: Optional[bool] = FieldInfo(alias="setUpMetrics", default=None)

    set_up_tests: Optional[bool] = FieldInfo(alias="setUpTests", default=None)

    settings: Optional[AgentConfigSetting] = None

    stt: Optional[AgentConfigStt] = None

    tools: Optional[List[str]] = None

    tts: Optional[AgentConfigTt] = None

    voice: Optional[str] = None


class HTTPRequestDefinitionConfig(BaseModel):
    kind: Literal["httpRequestDefinition"]

    name: str

    url: str

    body: Optional[str] = None

    description: Optional[str] = None

    headers: Optional[Dict[str, str]] = None

    max_attempts: Optional[int] = FieldInfo(alias="maxAttempts", default=None)

    method: Optional[Literal["POST", "PUT", "PATCH", "GET"]] = None

    timeout_ms: Optional[int] = FieldInfo(alias="timeoutMs", default=None)


class PersonaConfig(BaseModel):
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

    gender: Literal["MALE", "FEMALE"]

    kind: Literal["persona"]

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

    name: str

    age: Optional[Literal["CHILD", "TEENAGER", "ADULT", "ELDERLY"]] = None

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
    ] = FieldInfo(alias="backgroundNoise", default=None)

    backstory_prompt: Optional[str] = FieldInfo(alias="backstoryPrompt", default=None)

    base_emotion: Optional[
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
        ]
    ] = FieldInfo(alias="baseEmotion", default=None)

    confirmation_style: Optional[Literal["EXPLICIT", "VAGUE"]] = FieldInfo(alias="confirmationStyle", default=None)

    description: Optional[str] = None

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    has_disfluencies: Optional[bool] = FieldInfo(alias="hasDisfluencies", default=None)

    idle_message_max_spoken_count: Optional[int] = FieldInfo(alias="idleMessageMaxSpokenCount", default=None)

    idle_message_reset_count_on_user_speech_enabled: Optional[bool] = FieldInfo(
        alias="idleMessageResetCountOnUserSpeechEnabled", default=None
    )

    idle_messages: Optional[List[str]] = FieldInfo(alias="idleMessages", default=None)

    idle_timeout_seconds: Optional[int] = FieldInfo(alias="idleTimeoutSeconds", default=None)

    intent_clarity: Optional[Literal["CLEAR", "INDIRECT", "VAGUE"]] = FieldInfo(alias="intentClarity", default=None)

    interruption: Optional[Literal["OFF", "BACKCHANNEL", "OCCASIONAL", "HEAVY"]] = None

    memory_reliability: Optional[Literal["HIGH", "LOW"]] = FieldInfo(alias="memoryReliability", default=None)

    properties: Optional[Dict[str, object]] = None

    response_timing: Optional[Literal["RELAXED", "NORMAL", "QUICK", "BARGE_IN"]] = FieldInfo(
        alias="responseTiming", default=None
    )

    secondary_language: Optional[Literal["EN"]] = FieldInfo(alias="secondaryLanguage", default=None)

    speech_clarity: Optional[Literal["CLEAR", "VAGUE", "RAMBLING"]] = FieldInfo(alias="speechClarity", default=None)

    speech_pace: Optional[Literal["SUPER_SLOW", "SLOW", "NORMAL", "FAST", "SUPER_FAST"]] = FieldInfo(
        alias="speechPace", default=None
    )

    understood_languages: Optional[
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
        ]
    ] = FieldInfo(alias="understoodLanguages", default=None)


class ImprovFlowConfigHappyPath(BaseModel):
    environment: str

    persona: str

    expectations: Optional[List[str]] = None

    hold_instructions: Optional[str] = FieldInfo(alias="holdInstructions", default=None)

    hold_max_seconds: Optional[int] = FieldInfo(alias="holdMaxSeconds", default=None)

    hold_mode: Optional[Literal["DEFAULT", "CUSTOM", "NEVER"]] = FieldInfo(alias="holdMode", default=None)

    opening_line: Optional[str] = FieldInfo(alias="openingLine", default=None)

    prompt: Optional[str] = None

    title: Optional[str] = None


class ImprovFlowConfigEdgeCaseMockAnswer(BaseModel):
    """
    One mock answer of a tool in one flow or edge case, naming its `toolName`.
    `argumentMatch` lists the arguments it is for, by name, and without it the
    answer is for every call. `outcome` is what the tool does: `ANSWERS` (the
    default) gives `response`, `FAILS` says that it failed, with `message`,
    `NO_ANSWER` says nothing until its time is up, and `NOT_CONNECTED` cannot be
    reached. `responses` are given one after the other, then `response`. `response`
    and `responses` go only with `ANSWERS`, and `message` only with `FAILS`.
    """

    tool_name: str = FieldInfo(alias="toolName")

    argument_match: Optional[Dict[str, Union[str, float, bool, None]]] = FieldInfo(alias="argumentMatch", default=None)

    message: Optional[str] = None

    outcome: Optional[Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"]] = None

    response: Optional[object] = None

    responses: Optional[List[object]] = None


class ImprovFlowConfigEdgeCase(BaseModel):
    name: str

    environment: Optional[str] = None

    expectations: Optional[List[str]] = None

    hold_instructions: Optional[str] = FieldInfo(alias="holdInstructions", default=None)

    hold_max_seconds: Optional[int] = FieldInfo(alias="holdMaxSeconds", default=None)

    hold_mode: Optional[Literal["DEFAULT", "CUSTOM", "NEVER"]] = FieldInfo(alias="holdMode", default=None)

    include_flow_expectations: Optional[bool] = FieldInfo(alias="includeFlowExpectations", default=None)

    mock_answers: Optional[List[ImprovFlowConfigEdgeCaseMockAnswer]] = FieldInfo(alias="mockAnswers", default=None)

    opening_line: Optional[str] = FieldInfo(alias="openingLine", default=None)

    persona: Optional[str] = None

    prompt: Optional[str] = None

    title: Optional[str] = None


class ImprovFlowConfig(BaseModel):
    agents: List[str]

    happy_path: ImprovFlowConfigHappyPath = FieldInfo(alias="happyPath")

    kind: Literal["flow"]

    name: str

    type: Literal["improv"]

    description: Optional[str] = None

    edge_cases: Optional[List[ImprovFlowConfigEdgeCase]] = FieldInfo(alias="edgeCases", default=None)

    expectations: Optional[List[str]] = None

    folder: Optional[str] = None

    mock_answers: Optional[List[ImprovFlowConfigEdgeCaseMockAnswer]] = FieldInfo(alias="mockAnswers", default=None)

    title: Optional[str] = None


class ScriptedFlowConfigOffScript(BaseModel):
    max_attempts: Optional[int] = FieldInfo(alias="maxAttempts", default=None)

    reaction: Optional[Literal["STAY_SILENT", "REPEAT", "RESPOND", "SAY"]] = None

    say_line: Optional[str] = FieldInfo(alias="sayLine", default=None)

    then: Optional[Literal["HANG_UP", "MOVE_ON", "ADAPT", "HANG_UP_INVALIDATE"]] = None

    wait_seconds: Optional[int] = FieldInfo(alias="waitSeconds", default=None)


class ScriptedFlowConfig(BaseModel):
    graph: List[ConfigFlowStep]

    kind: Literal["flow"]

    name: str

    type: Literal["scripted"]

    adherence: Optional[Literal["LOOSE", "STRICT"]] = None

    agents: Optional[List[str]] = None

    branching_mode: Optional[Literal["DETERMINISTIC", "ADAPTIVE"]] = FieldInfo(alias="branchingMode", default=None)

    description: Optional[str] = None

    environment: Optional[str] = None

    expectations: Optional[List[str]] = None

    folder: Optional[str] = None

    mock_answers: Optional[List[ImprovFlowConfigEdgeCaseMockAnswer]] = FieldInfo(alias="mockAnswers", default=None)

    off_script: Optional[ScriptedFlowConfigOffScript] = FieldInfo(alias="offScript", default=None)

    persona: Optional[str] = None

    title: Optional[str] = None


class CollectorMetricConfigPronunciation(BaseModel):
    list: str

    strictness: Optional[Literal["STRICT", "NORMAL", "LENIENT"]] = None


class CollectorMetricConfig(BaseModel):
    metric: str

    excluded_phrases: Optional[List[str]] = FieldInfo(alias="excludedPhrases", default=None)

    pronunciation: Optional[CollectorMetricConfigPronunciation] = None

    screening_brief: Optional[str] = FieldInfo(alias="screeningBrief", default=None)

    verified_properties: Optional[List[str]] = FieldInfo(alias="verifiedProperties", default=None)

    voicemail_script: Optional[str] = FieldInfo(alias="voicemailScript", default=None)


class CollectorConfigFilterConditionUnionMember0(BaseModel):
    key: str

    type: Literal["AGENT", "CALL_SOURCE", "CALL_PROPERTY", "INTEGRATION", "CALL_DIRECTION", "CALL_ENDED_STATUS"]

    operator: Optional[
        Literal[
            "EQUALS",
            "NOT_EQUALS",
            "CONTAINS",
            "STARTS_WITH",
            "GREATER_THAN",
            "LESS_THAN",
            "GREATER_THAN_OR_EQUALS",
            "LESS_THAN_OR_EQUALS",
        ]
    ] = None

    value: Optional[str] = None


class CollectorConfigFilterConditionUnionMember1(BaseModel):
    operator: Literal["GREATER_THAN", "LESS_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN_OR_EQUALS"]

    type: Literal["CALL_DURATION"]

    value: str


class CollectorConfigFilter(BaseModel):
    conditions: List[Union[CollectorConfigFilterConditionUnionMember0, CollectorConfigFilterConditionUnionMember1]]


class CollectorConfig(BaseModel):
    kind: Literal["collector"]

    metrics: List[Union[str, CollectorMetricConfig]]

    modality: Literal["voice", "chat", "call"]

    name: str

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    filters: Optional[List[CollectorConfigFilter]] = None

    status: Optional[Literal["ACTIVE", "INACTIVE"]] = None


class MetricConfigOption(BaseModel):
    display_order: int = FieldInfo(alias="displayOrder")

    label: str

    description: Optional[str] = None


class MetricConfigScaleLabel(BaseModel):
    display_order: int = FieldInfo(alias="displayOrder")

    label: str

    range_max: float = FieldInfo(alias="rangeMax")

    range_min: float = FieldInfo(alias="rangeMin")

    color_hex: Optional[str] = FieldInfo(alias="colorHex", default=None)

    description: Optional[str] = None


class MetricConfig(BaseModel):
    kind: Literal["metric"]

    name: str

    prompt: str

    type: Literal["BOOLEAN", "SCALE", "NUMERIC", "TEXT", "CLASSIFICATION"]

    applicability_condition: Optional[str] = FieldInfo(alias="applicabilityCondition", default=None)

    calculation_type: Optional[Literal["LLM_JUDGE"]] = FieldInfo(alias="calculationType", default=None)

    contexts: Optional[List[Literal["CALL", "SEGMENT", "TURN"]]] = None

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    false_label: Optional[str] = FieldInfo(alias="falseLabel", default=None)

    grades_short_calls: Optional[bool] = FieldInfo(alias="gradesShortCalls", default=None)

    max_selections: Optional[int] = FieldInfo(alias="maxSelections", default=None)

    options: Optional[List[MetricConfigOption]] = None

    participant_role: Optional[Literal["AGENT", "CUSTOMER"]] = FieldInfo(alias="participantRole", default=None)

    scale_labels: Optional[List[MetricConfigScaleLabel]] = FieldInfo(alias="scaleLabels", default=None)

    scale_max: Optional[int] = FieldInfo(alias="scaleMax", default=None)

    scale_min: Optional[int] = FieldInfo(alias="scaleMin", default=None)

    scope: Optional[Literal["GLOBAL", "PER_PARTICIPANT"]] = None

    true_label: Optional[str] = FieldInfo(alias="trueLabel", default=None)


class APICheckMetricConfigHTTPRequest(BaseModel):
    url: str

    body: Optional[str] = None

    headers: Optional[Dict[str, str]] = None

    max_attempts: Optional[int] = FieldInfo(alias="maxAttempts", default=None)

    method: Optional[Literal["GET", "POST"]] = None

    timeout_ms: Optional[int] = FieldInfo(alias="timeoutMs", default=None)


class APICheckMetricConfig(BaseModel):
    calculation_type: Literal["HTTP_REQUEST"] = FieldInfo(alias="calculationType")

    http_request: APICheckMetricConfigHTTPRequest = FieldInfo(alias="httpRequest")

    kind: Literal["metric"]

    name: str

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    false_label: Optional[str] = FieldInfo(alias="falseLabel", default=None)

    grades_short_calls: Optional[bool] = FieldInfo(alias="gradesShortCalls", default=None)

    true_label: Optional[str] = FieldInfo(alias="trueLabel", default=None)


class ThresholdMetricConfig(BaseModel):
    calculation_type: Literal["THRESHOLD"] = FieldInfo(alias="calculationType")

    kind: Literal["metric"]

    name: str

    operator: Literal[
        "GREATER_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN", "LESS_THAN_OR_EQUALS", "EQUALS", "NOT_EQUALS"
    ]

    source_metric: str = FieldInfo(alias="sourceMetric")

    value: Union[str, float, bool]

    aggregation_mode: Optional[Literal["EACH", "COUNT", "AVERAGE", "MIN", "MAX", "MEDIAN", "P95", "P99", "SUM"]] = (
        FieldInfo(alias="aggregationMode", default=None)
    )

    count_threshold: Optional[int] = FieldInfo(alias="countThreshold", default=None)

    false_label: Optional[str] = FieldInfo(alias="falseLabel", default=None)

    opens_issues: Optional[bool] = FieldInfo(alias="opensIssues", default=None)

    source_participant_role: Optional[Literal["AGENT", "CUSTOMER"]] = FieldInfo(
        alias="sourceParticipantRole", default=None
    )

    source_variant: Optional[str] = FieldInfo(alias="sourceVariant", default=None)

    true_label: Optional[str] = FieldInfo(alias="trueLabel", default=None)


class SimulationPlanConfigAgentEndpoint(BaseModel):
    agent: str

    direction: Optional[Literal["INCOMING", "OUTGOING", "INCOMING_AND_OUTGOING"]] = None

    environment: Optional[str] = None

    value: Optional[str] = None


class SimulationPlanMetricConfig(BaseModel):
    metric: str

    min_pass_rate: Optional[float] = FieldInfo(alias="minPassRate", default=None)

    pronunciation: Optional[CollectorMetricConfigPronunciation] = None


class SimulationPlanConfigFlowSequenceStep(BaseModel):
    edge_case: Optional[str] = FieldInfo(alias="edgeCase", default=None)

    flow: Optional[str] = None

    system: Optional[str] = None

    variables: Optional[Dict[str, str]] = None


class SimulationPlanConfigFlowSequenceCustomer(BaseModel):
    persona: str

    label: Optional[str] = None

    variables: Optional[Dict[str, str]] = None


class SimulationPlanConfigFlowSequence(BaseModel):
    name: str

    steps: List[SimulationPlanConfigFlowSequenceStep]

    customers: Optional[List[SimulationPlanConfigFlowSequenceCustomer]] = None

    iterations: Optional[int] = None

    on_step_failure: Optional[Literal["stop", "continue"]] = FieldInfo(alias="onStepFailure", default=None)

    wait_between_steps_seconds: Optional[int] = FieldInfo(alias="waitBetweenStepsSeconds", default=None)


class SimulationPlanConfigFlow(BaseModel):
    edge_cases: Optional[List[str]] = FieldInfo(alias="edgeCases", default=None)

    environment_override: Optional[str] = FieldInfo(alias="environmentOverride", default=None)

    flow: Optional[str] = None

    happy_path: Optional[bool] = FieldInfo(alias="happyPath", default=None)

    persona_override: Optional[str] = FieldInfo(alias="personaOverride", default=None)

    system: Optional[str] = None


class SimulationPlanConfigNotifySlack(BaseModel):
    channel_id: str = FieldInfo(alias="channelId")

    channel_name: str = FieldInfo(alias="channelName")


class SimulationPlanConfigNotify(BaseModel):
    email: Optional[Union[bool, List[str]]] = None

    slack: Optional[List[SimulationPlanConfigNotifySlack]] = None


class SimulationPlanConfigScheduleUnionMember0(BaseModel):
    type: Literal["hourly"]

    enabled: Optional[bool] = None

    end_date: Optional[str] = FieldInfo(alias="endDate", default=None)

    max_runs: Optional[int] = FieldInfo(alias="maxRuns", default=None)

    minute: Optional[int] = None

    timezone: Optional[str] = None


class SimulationPlanConfigScheduleUnionMember1(BaseModel):
    every_minutes: int = FieldInfo(alias="everyMinutes")

    type: Literal["interval"]

    enabled: Optional[bool] = None

    end_date: Optional[str] = FieldInfo(alias="endDate", default=None)

    max_runs: Optional[int] = FieldInfo(alias="maxRuns", default=None)

    timezone: Optional[str] = None


class SimulationPlanConfigScheduleUnionMember2(BaseModel):
    time: str

    type: Literal["daily"]

    enabled: Optional[bool] = None

    end_date: Optional[str] = FieldInfo(alias="endDate", default=None)

    max_runs: Optional[int] = FieldInfo(alias="maxRuns", default=None)

    timezone: Optional[str] = None


class SimulationPlanConfigScheduleUnionMember3(BaseModel):
    days: List[Literal["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]]

    time: str

    type: Literal["weekly"]

    enabled: Optional[bool] = None

    end_date: Optional[str] = FieldInfo(alias="endDate", default=None)

    max_runs: Optional[int] = FieldInfo(alias="maxRuns", default=None)

    timezone: Optional[str] = None


class SimulationPlanConfigScheduleUnionMember4(BaseModel):
    day_of_month: int = FieldInfo(alias="dayOfMonth")

    time: str

    type: Literal["monthly"]

    enabled: Optional[bool] = None

    end_date: Optional[str] = FieldInfo(alias="endDate", default=None)

    max_runs: Optional[int] = FieldInfo(alias="maxRuns", default=None)

    timezone: Optional[str] = None


class SimulationPlanConfigScheduleUnionMember5(BaseModel):
    at: str

    type: Literal["once"]

    enabled: Optional[bool] = None

    timezone: Optional[str] = None


class SimulationPlanConfig(BaseModel):
    agent_endpoints: List[SimulationPlanConfigAgentEndpoint] = FieldInfo(alias="agentEndpoints")

    direction: Literal["INBOUND", "OUTBOUND"]

    kind: Literal["simulationPlan"]

    max_duration_seconds: int = FieldInfo(alias="maxDurationSeconds")

    metrics: List[Union[str, SimulationPlanMetricConfig]]

    name: str

    calls_per_second: Optional[float] = FieldInfo(alias="callsPerSecond", default=None)

    description: Optional[str] = None

    end_call_phrases: Optional[List[str]] = FieldInfo(alias="endCallPhrases", default=None)

    end_call_reasons: Optional[List[str]] = FieldInfo(alias="endCallReasons", default=None)

    enrich_with_live_conversation: Optional[bool] = FieldInfo(alias="enrichWithLiveConversation", default=None)

    execution_mode: Optional[Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"]] = FieldInfo(
        alias="executionMode", default=None
    )

    flow_sequences: Optional[List[SimulationPlanConfigFlowSequence]] = FieldInfo(alias="flowSequences", default=None)

    flows: Optional[List[SimulationPlanConfigFlow]] = None

    include_automatic_metrics: Optional[bool] = FieldInfo(alias="includeAutomaticMetrics", default=None)

    include_flow_metrics: Optional[bool] = FieldInfo(alias="includeFlowMetrics", default=None)

    iterations: Optional[int] = None

    max_concurrent_jobs: Optional[int] = FieldInfo(alias="maxConcurrentJobs", default=None)

    max_invalidated_retries: Optional[int] = FieldInfo(alias="maxInvalidatedRetries", default=None)

    max_no_response_retries: Optional[int] = FieldInfo(alias="maxNoResponseRetries", default=None)

    no_response_retry_backoff_seconds: Optional[int] = FieldInfo(alias="noResponseRetryBackoffSeconds", default=None)

    notify: Optional[SimulationPlanConfigNotify] = None

    ramp_up_seconds: Optional[int] = FieldInfo(alias="rampUpSeconds", default=None)

    schedule: Optional[
        Union[
            SimulationPlanConfigScheduleUnionMember0,
            SimulationPlanConfigScheduleUnionMember1,
            SimulationPlanConfigScheduleUnionMember2,
            SimulationPlanConfigScheduleUnionMember3,
            SimulationPlanConfigScheduleUnionMember4,
            SimulationPlanConfigScheduleUnionMember5,
        ]
    ] = None

    silence_timeout_seconds: Optional[int] = FieldInfo(alias="silenceTimeoutSeconds", default=None)

    template: Optional[Literal["manual"]] = None


class QaSimulationPlanConfigQuestion(BaseModel):
    ask: str

    expect: Optional[str] = None

    name: Optional[str] = None


class QaSimulationPlanConfig(BaseModel):
    agent_endpoints: List[SimulationPlanConfigAgentEndpoint] = FieldInfo(alias="agentEndpoints")

    direction: Literal["INBOUND", "OUTBOUND"]

    environment: str

    kind: Literal["simulationPlan"]

    max_duration_seconds: int = FieldInfo(alias="maxDurationSeconds")

    name: str

    persona: str

    questions: List[QaSimulationPlanConfigQuestion]

    template: Literal["question-answer-check"]

    calls_per_second: Optional[float] = FieldInfo(alias="callsPerSecond", default=None)

    description: Optional[str] = None

    end_call_phrases: Optional[List[str]] = FieldInfo(alias="endCallPhrases", default=None)

    end_call_reasons: Optional[List[str]] = FieldInfo(alias="endCallReasons", default=None)

    enrich_with_live_conversation: Optional[bool] = FieldInfo(alias="enrichWithLiveConversation", default=None)

    execution_mode: Optional[Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"]] = FieldInfo(
        alias="executionMode", default=None
    )

    grade_with_knowledge_base: Optional[bool] = FieldInfo(alias="gradeWithKnowledgeBase", default=None)

    include_automatic_metrics: Optional[bool] = FieldInfo(alias="includeAutomaticMetrics", default=None)

    include_flow_metrics: Optional[bool] = FieldInfo(alias="includeFlowMetrics", default=None)

    iterations: Optional[int] = None

    max_concurrent_jobs: Optional[int] = FieldInfo(alias="maxConcurrentJobs", default=None)

    max_invalidated_retries: Optional[int] = FieldInfo(alias="maxInvalidatedRetries", default=None)

    max_no_response_retries: Optional[int] = FieldInfo(alias="maxNoResponseRetries", default=None)

    metrics: Optional[List[str]] = None

    no_response_retry_backoff_seconds: Optional[int] = FieldInfo(alias="noResponseRetryBackoffSeconds", default=None)

    notify: Optional[SimulationPlanConfigNotify] = None

    ramp_up_seconds: Optional[int] = FieldInfo(alias="rampUpSeconds", default=None)

    schedule: Optional[
        Union[
            SimulationPlanConfigScheduleUnionMember0,
            SimulationPlanConfigScheduleUnionMember1,
            SimulationPlanConfigScheduleUnionMember2,
            SimulationPlanConfigScheduleUnionMember3,
            SimulationPlanConfigScheduleUnionMember4,
            SimulationPlanConfigScheduleUnionMember5,
        ]
    ] = None

    silence_timeout_seconds: Optional[int] = FieldInfo(alias="silenceTimeoutSeconds", default=None)


class SimulationGroupConfigNotify(BaseModel):
    email: Optional[Union[bool, List[str]]] = None

    slack: Optional[List[SimulationPlanConfigNotifySlack]] = None


class SimulationGroupConfig(BaseModel):
    kind: Literal["simulationGroup"]

    name: str

    plans: List[str]

    description: Optional[str] = None

    notify: Optional[SimulationGroupConfigNotify] = None

    schedule: Optional[
        Union[
            SimulationPlanConfigScheduleUnionMember0,
            SimulationPlanConfigScheduleUnionMember1,
            SimulationPlanConfigScheduleUnionMember2,
            SimulationPlanConfigScheduleUnionMember3,
            SimulationPlanConfigScheduleUnionMember4,
            SimulationPlanConfigScheduleUnionMember5,
        ]
    ] = None


class AlertThresholdTrigger(BaseModel):
    metric: str

    type: Literal["threshold"]

    aggregation: Optional[Literal["COUNT", "RATE_PER_MINUTE", "MEAN", "SUM"]] = None

    consecutive_open: Optional[int] = FieldInfo(alias="consecutiveOpen", default=None)

    consecutive_resolve: Optional[int] = FieldInfo(alias="consecutiveResolve", default=None)

    evaluation: Optional[Literal["WINDOW", "EACH_CALL"]] = None

    filters: Optional[List[CollectorConfigFilter]] = None

    grouping: Optional[Literal["NONE", "BY_AGENT"]] = None

    metric_variant: Optional[str] = FieldInfo(alias="metricVariant", default=None)

    min_sample_size: Optional[int] = FieldInfo(alias="minSampleSize", default=None)

    operator: Optional[Literal["GT", "GTE", "LT", "LTE"]] = None

    resolve_when: Optional[Literal["CHECKS_PASS", "NO_FAILURES_FOR"]] = FieldInfo(alias="resolveWhen", default=None)

    scope: Optional[Literal["ALL", "LIVE", "SIMULATED"]] = None

    threshold_value: Optional[float] = FieldInfo(alias="thresholdValue", default=None)

    window_minutes: Optional[int] = FieldInfo(alias="windowMinutes", default=None)


class AlertEventTrigger(BaseModel):
    events: List[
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

    type: Literal["event"]


class AlertSimulationTrigger(BaseModel):
    conditions: List[Literal["SUCCESS", "FAILURE", "THRESHOLD_FAILED"]]

    type: Literal["simulation"]

    delivery_format: Optional[Literal["MESSAGE", "PDF"]] = FieldInfo(alias="deliveryFormat", default=None)

    plan: Optional[str] = None


class AlertConfigAction(BaseModel):
    slack: Optional[List[SimulationPlanConfigNotifySlack]] = None

    webhooks: Optional[List[str]] = None


class AlertConfig(BaseModel):
    kind: Literal["alert"]

    name: str

    trigger: Union[AlertThresholdTrigger, AlertEventTrigger, AlertSimulationTrigger]

    actions: Optional[AlertConfigAction] = None

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    enabled: Optional[bool] = None


class ToolConfigHandlerUnionMember0(BaseModel):
    type: Literal["http"]

    url: str

    body: Optional[str] = None

    headers: Optional[Dict[str, str]] = None

    method: Optional[Literal["GET", "POST", "PUT", "PATCH", "DELETE"]] = None

    timeout_ms: Optional[int] = FieldInfo(alias="timeoutMs", default=None)


class ToolConfigHandlerUnionMember1AppointmentType(BaseModel):
    name: str

    calendar_target: Optional[str] = FieldInfo(alias="calendarTarget", default=None)

    duration_minutes: Optional[int] = FieldInfo(alias="durationMinutes", default=None)

    event_type_id: Optional[int] = FieldInfo(alias="eventTypeId", default=None)

    event_type_uri: Optional[str] = FieldInfo(alias="eventTypeUri", default=None)

    go_high_level_calendar: Optional[str] = FieldInfo(alias="goHighLevelCalendar", default=None)

    when_to_use: Optional[str] = FieldInfo(alias="whenToUse", default=None)


class ToolConfigHandlerUnionMember1(BaseModel):
    appointment_types: List[ToolConfigHandlerUnionMember1AppointmentType] = FieldInfo(alias="appointmentTypes")

    calendar_connection: str = FieldInfo(alias="calendarConnection")

    operation: Literal["CHECK_AVAILABILITY", "BOOK", "LOOKUP_BOOKING", "RESCHEDULE", "CANCEL", "LIST_BOOKINGS"]

    type: Literal["calendar"]

    simulate: Optional[bool] = None


class ToolConfigHandlerUnionMember2BriefingUnionMember0(BaseModel):
    text: str

    type: Literal["text"]


class ToolConfigHandlerUnionMember2BriefingUnionMember1(BaseModel):
    type: Literal["summary"]


class ToolConfigHandlerUnionMember2Lookup(BaseModel):
    url: str

    body: Optional[str] = None

    headers: Optional[Dict[str, str]] = None

    method: Optional[Literal["GET", "POST", "PUT", "PATCH", "DELETE"]] = None

    timeout_ms: Optional[int] = FieldInfo(alias="timeoutMs", default=None)


class ToolConfigHandlerUnionMember2(BaseModel):
    type: Literal["transfer"]

    briefing: Optional[
        Union[ToolConfigHandlerUnionMember2BriefingUnionMember0, ToolConfigHandlerUnionMember2BriefingUnionMember1]
    ] = None

    extension: Optional[str] = None

    headers: Optional[Dict[str, str]] = None

    lookup: Optional[ToolConfigHandlerUnionMember2Lookup] = None

    to: Optional[str] = None


class ToolDeviceHandler(BaseModel):
    type: Literal["device"]

    timeout_ms: Optional[int] = FieldInfo(alias="timeoutMs", default=None)


class ToolConfigMessage(BaseModel):
    before: Optional[str] = None

    failure: Optional[str] = None

    slow: Optional[str] = None


class ToolConfig(BaseModel):
    kind: Literal["tool"]

    name: str

    agent: Optional[str] = None

    changes_data: Optional[bool] = FieldInfo(alias="changesData", default=None)

    description: Optional[str] = None

    expected_result: Optional[str] = FieldInfo(alias="expectedResult", default=None)

    handler: Optional[
        Union[
            ToolConfigHandlerUnionMember0,
            ToolConfigHandlerUnionMember1,
            ToolConfigHandlerUnionMember2,
            ToolDeviceHandler,
        ]
    ] = None

    in_tests: Optional[Literal["REAL", "MOCK"]] = FieldInfo(alias="inTests", default=None)
    """
    What the tool does in tests: `REAL` really calls it, `MOCK` never does and gives
    its mock answers, or "Done." without one that fits. `null` takes the choice
    back. A new tool that changes data starts as `MOCK` when this is left out.
    """

    invocation_criteria: Optional[str] = FieldInfo(alias="invocationCriteria", default=None)

    messages: Optional[ToolConfigMessage] = None

    mock_answers: Optional[List[AgentConfigDeviceToolToolAnswer]] = FieldInfo(alias="mockAnswers", default=None)

    parameters: Optional[Dict[str, Literal["string", "number", "boolean"]]] = None

    response_fields: Optional[List[str]] = FieldInfo(alias="responseFields", default=None)


class DashboardConfigFilter(BaseModel):
    type: Literal[
        "METRIC_PROPERTY", "CALL_PROPERTY", "AGENT_PROPERTY", "CALL_ID", "MODALITY", "DATASET", "METRIC_VALUE"
    ]

    operator: Optional[
        Literal[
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
    ] = None

    property: Optional[str] = None

    value: Optional[Union[str, float, bool]] = None


class DashboardConfigTimeRangeUnionMember0(BaseModel):
    type: Literal["LAST"]

    unit: Literal["DAYS", "WEEKS", "MONTHS"]

    value: int


class DashboardConfigTimeRangeUnionMember1(BaseModel):
    period: Literal[
        "TODAY", "YESTERDAY", "THIS_WEEK", "LAST_WEEK", "THIS_MONTH", "LAST_MONTH", "THIS_YEAR", "LAST_YEAR"
    ]

    type: Literal["CALENDAR_ALIGNED"]


class DashboardConfigTimeRangeUnionMember2(BaseModel):
    from_: str = FieldInfo(alias="from")

    to: str

    type: Literal["FIXED"]


class DashboardConfigTimeRangeUnionMember3(BaseModel):
    from_: str = FieldInfo(alias="from")

    type: Literal["SINCE"]


class DashboardConfigWidgetMeasureBreakdown(BaseModel):
    type: Literal["METRIC_PROPERTY", "CALL_PROPERTY", "AGENT_PROPERTY", "DATASET"]

    property: Optional[str] = None


class DashboardConfigWidgetMeasure(BaseModel):
    aggregation: Optional[Literal["COUNT", "AVG", "MIN", "MAX", "SUM", "MEDIAN", "PERCENTILE", "PASS_RATE"]] = None

    breakdown: Optional[DashboardConfigWidgetMeasureBreakdown] = None

    color: Optional[
        Literal["GREEN", "RED", "ORANGE", "PURPLE", "GREY", "BLUE", "PEACH", "TEAL", "INDIGO", "AMBER", "ROSE", "CYAN"]
    ] = None

    distinct_by: Optional[Literal["NONE", "CALL"]] = FieldInfo(alias="distinctBy", default=None)

    filters: Optional[List[DashboardConfigFilter]] = None

    is_baseline: Optional[bool] = FieldInfo(alias="isBaseline", default=None)

    metric: Optional[str] = None

    nested_aggregation: Optional[Literal["COUNT", "AVG", "MIN", "MAX", "SUM", "MEDIAN", "PERCENTILE", "PASS_RATE"]] = (
        FieldInfo(alias="nestedAggregation", default=None)
    )

    nested_aggregation_percentile: Optional[int] = FieldInfo(alias="nestedAggregationPercentile", default=None)

    pass_operator: Optional[
        Literal[
            "EQUALS",
            "NOT_EQUALS",
            "GREATER_THAN",
            "GREATER_THAN_OR_EQUAL_TO",
            "LESS_THAN",
            "LESS_THAN_OR_EQUAL_TO",
            "CONTAINS",
            "STARTS_WITH",
        ]
    ] = FieldInfo(alias="passOperator", default=None)

    pass_value: Optional[Union[str, float, bool]] = FieldInfo(alias="passValue", default=None)

    percentile: Optional[int] = None

    type: Optional[Literal["METRIC", "CONVERSATION", "UPTIME"]] = None


class DashboardConfigWidgetComparisonGroup(BaseModel):
    filters: List[DashboardConfigFilter]

    name: str

    color: Optional[
        Literal["GREEN", "RED", "ORANGE", "PURPLE", "GREY", "BLUE", "PEACH", "TEAL", "INDIGO", "AMBER", "ROSE", "CYAN"]
    ] = None


class DashboardConfigWidget(BaseModel):
    measures: List[DashboardConfigWidgetMeasure]

    name: str

    comparison_groups: Optional[List[DashboardConfigWidgetComparisonGroup]] = FieldInfo(
        alias="comparisonGroups", default=None
    )

    comparison_mode: Optional[Literal["NONE", "PREVIOUS_PERIOD"]] = FieldInfo(alias="comparisonMode", default=None)

    description: Optional[str] = None

    display: Optional[Literal["LINE", "NUMBER", "RADAR", "STACKED_BAR", "TABLE"]] = None

    filters: Optional[List[DashboardConfigFilter]] = None

    interval: Optional[Literal["HOUR", "DAY", "WEEK", "MONTH"]] = None

    size: Optional[Literal["SMALL", "MEDIUM", "LARGE", "EXTRA_LARGE"]] = None


class DashboardConfig(BaseModel):
    kind: Literal["dashboard"]

    name: str

    description: Optional[str] = None

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    filters: Optional[List[DashboardConfigFilter]] = None

    is_default: Optional[bool] = FieldInfo(alias="isDefault", default=None)

    time_range: Optional[
        Union[
            DashboardConfigTimeRangeUnionMember0,
            DashboardConfigTimeRangeUnionMember1,
            DashboardConfigTimeRangeUnionMember2,
            DashboardConfigTimeRangeUnionMember3,
        ]
    ] = FieldInfo(alias="timeRange", default=None)

    widgets: Optional[List[DashboardConfigWidget]] = None


class LiveReportConfigFilter(BaseModel):
    type: Literal["CALL_PROPERTY", "MODALITY", "DATASET", "METRIC_VALUE"]

    operator: Optional[
        Literal[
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
    ] = None

    property: Optional[str] = None

    value: Optional[Union[str, float, bool]] = None


class LiveReportConfigTarget(BaseModel):
    metric: str

    value: float

    aggregation: Optional[Literal["PASS_RATE", "AVG", "MEDIAN", "PERCENTILE", "MIN", "MAX"]] = None

    comparator: Optional[Literal["AT_LEAST", "AT_MOST"]] = None

    label: Optional[str] = None

    pass_operator: Optional[
        Literal[
            "EQUALS", "NOT_EQUALS", "GREATER_THAN", "GREATER_THAN_OR_EQUAL_TO", "LESS_THAN", "LESS_THAN_OR_EQUAL_TO"
        ]
    ] = FieldInfo(alias="passOperator", default=None)

    pass_value: Optional[Union[str, float, bool]] = FieldInfo(alias="passValue", default=None)

    percentile: Optional[int] = None


class LiveReportConfig(BaseModel):
    kind: Literal["liveReport"]

    name: str

    agent: Optional[str] = None

    cadence: Optional[Literal["DAILY", "WEEKLY", "MONTHLY"]] = None

    dashboard: Optional[str] = None

    delivery_hour: Optional[int] = FieldInfo(alias="deliveryHour", default=None)

    description: Optional[str] = None

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    enabled: Optional[bool] = None

    filters: Optional[List[LiveReportConfigFilter]] = None

    include_transcript_excerpts: Optional[bool] = FieldInfo(alias="includeTranscriptExcerpts", default=None)

    notify: Optional[SimulationGroupConfigNotify] = None

    targets: Optional[List[LiveReportConfigTarget]] = None

    timezone: Optional[str] = None


class PronunciationListConfigEntryUnionMember1Pronunciation(BaseModel):
    ipa: str


class PronunciationListConfigEntryUnionMember1(BaseModel):
    word: str

    pronunciations: Optional[List[PronunciationListConfigEntryUnionMember1Pronunciation]] = None


class PronunciationListConfig(BaseModel):
    kind: Literal["pronunciationList"]

    language: str

    name: str

    description: Optional[str] = None

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    entries: Optional[List[Union[str, PronunciationListConfigEntryUnionMember1]]] = None


class KnowledgeBaseConfig(BaseModel):
    kind: Literal["knowledgeBase"]

    name: str

    content: Optional[str] = None

    description: Optional[str] = None

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    url: Optional[str] = None


class ProjectConfigMember(BaseModel):
    email: str

    role: Literal["OWNER", "ADMIN", "MEMBER", "VIEWER"]


class ProjectConfig(BaseModel):
    kind: Literal["project"]

    name: str

    category: Optional[
        Literal[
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
    ] = None

    data_storage_region: Optional[Literal["US_EAST_1", "EU_WEST_1"]] = FieldInfo(
        alias="dataStorageRegion", default=None
    )

    description: Optional[str] = None

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    issue_sensitivity: Optional[Literal["LOW", "NORMAL", "HIGH"]] = FieldInfo(alias="issueSensitivity", default=None)

    members: Optional[List[ProjectConfigMember]] = None

    resources: Optional[
        List[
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
    ] = None


class SourceAgentValueFile(BaseModel):
    at: str

    file: str


class SourceAgent(BaseModel):
    name: str
    """The name the config gives the agent"""

    file: Optional[str] = None
    """The config file of the agent, from the top of the repository"""

    project: Optional[str] = None
    """The project the agent is listed under, in a bundle sent with an organization key"""

    value_files: Optional[List[SourceAgentValueFile]] = FieldInfo(alias="valueFiles", default=None)
    """
    The files its values were loaded from with `file://`. `at` is where the value
    is, such as `prompt` or `settings.subAgents.0.systemPrompt`
    """


class Source(BaseModel):
    agents: Optional[List[SourceAgent]] = None

    branch: Optional[str] = None

    commit_sha: Optional[str] = FieldInfo(alias="commitSha", default=None)

    origin: Optional[Literal["GITHUB_ACTIONS", "GIT"]] = None
    """Whether the client read this from a GitHub Actions run or from git in the folder"""

    repository: Optional[str] = None
    """The repository on its host, without an address or a sign-in"""

    repository_host: Optional[str] = FieldInfo(alias="repositoryHost", default=None)

    root: Optional[str] = None
    """
    The folder the paths in the config are read from, from the top of the
    repository: the config folder, or for a TypeScript config the folder the apply
    ran in. Empty when it is the top itself
    """

    when_unchanged: Optional[Literal["SAVE", "SAVE_BRANCH", "KEEP"]] = FieldInfo(alias="whenUnchanged", default=None)
    """
    What an apply that changes nothing does with the repository and branch Roark
    already has for an agent. `SAVE`, also when left out: this apply takes their
    place. `SAVE_BRANCH`: its branch does, in the same repository only. `KEEP`: both
    stay. What stayed is in `keptSources`. An apply that changes something always
    takes their place
    """


class Bundle(BaseModel):
    resources: List[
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

    prune: Optional[bool] = None

    save_as_draft: Optional[bool] = FieldInfo(alias="saveAsDraft", default=None)

    source: Optional[Source] = None

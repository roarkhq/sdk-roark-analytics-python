# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "MetricListDefinitionsResponse",
    "FormulaMetricResponse",
    "FormulaMetricResponseFormula",
    "FormulaMetricResponseFormulaSource",
    "HTTPRequestMetricResponse",
    "HTTPRequestMetricResponseHTTPRequest",
    "LlmJudgeMetricResponse",
    "LlmJudgeMetricResponseEvidenceSource",
    "LlmJudgeMetricResponseLimitRange",
    "LlmJudgeMetricResponseUnit",
    "Pagination",
    "PatternMetricResponse",
    "PatternMetricResponsePattern",
    "PatternMetricResponsePatternOutcome",
    "PatternMetricResponsePatternTrigger",
    "ProviderMetricResponse",
    "ThresholdMetricResponse",
    "ThresholdMetricResponseThreshold",
]


class LlmJudgeMetricResponseEvidenceSource(BaseModel):
    """
    For a Roark count or rate summed from the per-turn verdicts of a sibling metric
    (for example `incorrect_barge_in_yield_count` over
    `barge_in_yield_appropriateness`): where the reasoning and transcript positions
    live. The count value itself carries neither. `null` for a metric that is its
    own evidence.
    """

    counts_when: bool = FieldInfo(alias="countsWhen")
    """
    The per-turn value this metric tallies. `false` for an "incorrect" count over an
    appropriateness metric, `true` for a count of a boolean event.
    """

    metric_id: str = FieldInfo(alias="metricId")
    """
    Slug of the metric whose per-turn values are the evidence behind this count or
    rate
    """


class LlmJudgeMetricResponseLimitRange(BaseModel):
    """
    The range a threshold’s `value` on this metric is sensible in, in the metric’s
    own unit (see `unit`). Outside it a threshold passes or fails nearly every call:
    `5` on a pause measured in milliseconds is almost always 5 seconds mistyped.
    Advisory only: the API does not reject a value outside it. `null` when the
    platform has no opinion, which includes every custom metric.
    """

    max: Optional[float]
    """Highest sensible limit, or `null` for no upper bound"""

    min: Optional[float]
    """Lowest sensible limit, or `null` for no lower bound"""


class LlmJudgeMetricResponseUnit(BaseModel):
    """Unit information if applicable"""

    name: str
    """Name of the unit"""

    symbol: Optional[str]
    """Symbol for the unit"""


class LlmJudgeMetricResponse(BaseModel):
    id: str
    """Unique identifier for the metric definition"""

    applicability_condition: Optional[str] = FieldInfo(alias="applicabilityCondition")
    """
    When this metric applies, in plain words (for example "the caller asks to stop
    being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
    meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
    verdict, and checks on it count only the conversations it applies to. Null or
    empty: it applies to every conversation.
    """

    boolean_false_label: Optional[str] = FieldInfo(alias="booleanFalseLabel")
    """
    For a BOOLEAN metric, what a `false` value means. Also given to the judge as its
    polarity rule.
    """

    boolean_true_label: Optional[str] = FieldInfo(alias="booleanTrueLabel")
    """
    For a BOOLEAN metric, what a `true` value means. Also given to the judge as its
    polarity rule.
    """

    calculation_type: Literal["LLM_JUDGE"] = FieldInfo(alias="calculationType")
    """Metric evaluated by an LLM against a prompt."""

    description: str
    """Description of what the metric measures"""

    evidence_source: Optional[LlmJudgeMetricResponseEvidenceSource] = FieldInfo(alias="evidenceSource")
    """
    For a Roark count or rate summed from the per-turn verdicts of a sibling metric
    (for example `incorrect_barge_in_yield_count` over
    `barge_in_yield_appropriateness`): where the reasoning and transcript positions
    live. The count value itself carries neither. `null` for a metric that is its
    own evidence.
    """

    grades_short_calls: bool = FieldInfo(alias="gradesShortCalls")
    """
    Whether a simulation scores this metric on a call with fewer than 4 transcript
    lines or where your agent never spoke. Such calls skip every metric without it.
    """

    limit_range: Optional[LlmJudgeMetricResponseLimitRange] = FieldInfo(alias="limitRange")
    """
    The range a threshold’s `value` on this metric is sensible in, in the metric’s
    own unit (see `unit`). Outside it a threshold passes or fails nearly every call:
    `5` on a pause measured in milliseconds is almost always 5 seconds mistyped.
    Advisory only: the API does not reject a value outside it. `null` when the
    platform has no opinion, which includes every custom metric.
    """

    llm_prompt: Optional[str] = FieldInfo(alias="llmPrompt")
    """
    The rubric this judge applies, as stored. Read it back to confirm which criteria
    are live after a create or update.
    """

    metric_id: str = FieldInfo(alias="metricId")
    """Alias of `slug` retained for backwards compatibility. Same value as `slug`."""

    name: str
    """Name of the metric"""

    required_data: List[Literal["AGENT_TRANSCRIPT", "AGENT_TOOL_INVOCATIONS", "AGENT_RECORDING", "AGENT_TRACES"]] = (
        FieldInfo(alias="requiredData")
    )
    """
    Data this metric needs from your agent’s side of the call, which you send to
    Roark. Empty: Roark measures it from its own side. `AGENT_TRANSCRIPT`: what your
    agent’s speech-to-text heard during the call (the transcript it produced live,
    not one made afterwards from the recording), with the text your agent’s language
    model wrote for each of its own turns. The STT metrics read the caller’s turns
    in it, the TTS metrics your agent’s turns. `AGENT_TOOL_INVOCATIONS`: your
    agent’s tool calls. `AGENT_RECORDING`: your side’s recording of the call.
    `AGENT_TRACES`: OpenTelemetry traces from your voice pipeline. A check or
    formula needs everything the metrics it is built on need. Without the data, the
    metric records `captureStatus: NOT_APPLICABLE` or `DATA_MISSING` instead of a
    value.
    """

    requires_live_conversation: bool = FieldInfo(alias="requiresLiveConversation")
    """
    True when this metric can only be scored from a live recording
    (`supportedConversationSources` is `["LIVE"]`). Selecting one of these on a
    simulation run forces live enrichment: the run waits for your recording and, if
    none arrives, the metric produces no value. Check this before a run rather than
    discovering the wait afterwards. `requiredData` is the fuller version: it lists
    everything the metric needs from your agent’s side, including metrics that run
    on a simulation but still need your agent’s transcript.
    """

    scope: Literal["GLOBAL", "PER_PARTICIPANT"]
    """Whether metric is global or per-participant"""

    slug: str
    """Stable metric slug (e.g. "call_reason", "customer_satisfaction")"""

    supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] = FieldInfo(alias="supportedContexts")
    """Which levels this metric can produce values at"""

    supported_conversation_sources: Optional[List[Literal["SIMULATED", "LIVE"]]] = FieldInfo(
        alias="supportedConversationSources"
    )
    """
    Which kinds of conversation this metric can be scored on. `null` means both.
    `["LIVE"]` marks a metric that can only be scored from your own recording of a
    real call, and `["SIMULATED"]` one that only applies to simulations.
    """

    supports_variants: bool = FieldInfo(alias="supportsVariants")
    """
    Whether you can create a variant of this metric with `POST
    /v1/metric/definitions/{idOrSlug}/variants`. False for threshold metrics (their
    configuration comes from the metric they derive from), for HTTP request metrics
    (their configuration is the request, edited on the metric), for
    provider-computed metrics whose calculation lives in the collector rather than
    an editable prompt, and for metrics in a package that manages its own variants.
    Most of Roark’s own metrics are false, so read this rather than discovering it
    from a 403.
    """

    type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"]
    """Type of value this metric produces"""

    variant_id: str = FieldInfo(alias="variantId")
    """
    The resolved variant this response reflects (org-scoped Default if the org has
    customized it, otherwise the system Default). Pass this as sourceVariantId when
    building a derived metric off this one to pin the exact config.
    """

    version_id: str = FieldInfo(alias="versionId")
    """
    The variant's current version. Immutable snapshot of the config — editing the
    metric produces a new versionId. Use it to detect config changes.
    """

    unit: Optional[LlmJudgeMetricResponseUnit] = None
    """Unit information if applicable"""


class ProviderMetricResponse(BaseModel):
    id: str
    """Unique identifier for the metric definition"""

    applicability_condition: Optional[str] = FieldInfo(alias="applicabilityCondition")
    """
    When this metric applies, in plain words (for example "the caller asks to stop
    being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
    meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
    verdict, and checks on it count only the conversations it applies to. Null or
    empty: it applies to every conversation.
    """

    calculation_type: Literal["PROVIDER"] = FieldInfo(alias="calculationType")
    """System-managed metric produced by an analysis provider."""

    description: str
    """Description of what the metric measures"""

    evidence_source: Optional[LlmJudgeMetricResponseEvidenceSource] = FieldInfo(alias="evidenceSource")
    """
    For a Roark count or rate summed from the per-turn verdicts of a sibling metric
    (for example `incorrect_barge_in_yield_count` over
    `barge_in_yield_appropriateness`): where the reasoning and transcript positions
    live. The count value itself carries neither. `null` for a metric that is its
    own evidence.
    """

    grades_short_calls: bool = FieldInfo(alias="gradesShortCalls")
    """
    Whether a simulation scores this metric on a call with fewer than 4 transcript
    lines or where your agent never spoke. Such calls skip every metric without it.
    """

    limit_range: Optional[LlmJudgeMetricResponseLimitRange] = FieldInfo(alias="limitRange")
    """
    The range a threshold’s `value` on this metric is sensible in, in the metric’s
    own unit (see `unit`). Outside it a threshold passes or fails nearly every call:
    `5` on a pause measured in milliseconds is almost always 5 seconds mistyped.
    Advisory only: the API does not reject a value outside it. `null` when the
    platform has no opinion, which includes every custom metric.
    """

    metric_id: str = FieldInfo(alias="metricId")
    """Alias of `slug` retained for backwards compatibility. Same value as `slug`."""

    name: str
    """Name of the metric"""

    required_data: List[Literal["AGENT_TRANSCRIPT", "AGENT_TOOL_INVOCATIONS", "AGENT_RECORDING", "AGENT_TRACES"]] = (
        FieldInfo(alias="requiredData")
    )
    """
    Data this metric needs from your agent’s side of the call, which you send to
    Roark. Empty: Roark measures it from its own side. `AGENT_TRANSCRIPT`: what your
    agent’s speech-to-text heard during the call (the transcript it produced live,
    not one made afterwards from the recording), with the text your agent’s language
    model wrote for each of its own turns. The STT metrics read the caller’s turns
    in it, the TTS metrics your agent’s turns. `AGENT_TOOL_INVOCATIONS`: your
    agent’s tool calls. `AGENT_RECORDING`: your side’s recording of the call.
    `AGENT_TRACES`: OpenTelemetry traces from your voice pipeline. A check or
    formula needs everything the metrics it is built on need. Without the data, the
    metric records `captureStatus: NOT_APPLICABLE` or `DATA_MISSING` instead of a
    value.
    """

    requires_live_conversation: bool = FieldInfo(alias="requiresLiveConversation")
    """
    True when this metric can only be scored from a live recording
    (`supportedConversationSources` is `["LIVE"]`). Selecting one of these on a
    simulation run forces live enrichment: the run waits for your recording and, if
    none arrives, the metric produces no value. Check this before a run rather than
    discovering the wait afterwards. `requiredData` is the fuller version: it lists
    everything the metric needs from your agent’s side, including metrics that run
    on a simulation but still need your agent’s transcript.
    """

    scope: Literal["GLOBAL", "PER_PARTICIPANT"]
    """Whether metric is global or per-participant"""

    slug: str
    """Stable metric slug (e.g. "call_reason", "customer_satisfaction")"""

    supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] = FieldInfo(alias="supportedContexts")
    """Which levels this metric can produce values at"""

    supported_conversation_sources: Optional[List[Literal["SIMULATED", "LIVE"]]] = FieldInfo(
        alias="supportedConversationSources"
    )
    """
    Which kinds of conversation this metric can be scored on. `null` means both.
    `["LIVE"]` marks a metric that can only be scored from your own recording of a
    real call, and `["SIMULATED"]` one that only applies to simulations.
    """

    supports_variants: bool = FieldInfo(alias="supportsVariants")
    """
    Whether you can create a variant of this metric with `POST
    /v1/metric/definitions/{idOrSlug}/variants`. False for threshold metrics (their
    configuration comes from the metric they derive from), for HTTP request metrics
    (their configuration is the request, edited on the metric), for
    provider-computed metrics whose calculation lives in the collector rather than
    an editable prompt, and for metrics in a package that manages its own variants.
    Most of Roark’s own metrics are false, so read this rather than discovering it
    from a 403.
    """

    type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"]
    """Type of value this metric produces"""

    variant_id: str = FieldInfo(alias="variantId")
    """
    The resolved variant this response reflects (org-scoped Default if the org has
    customized it, otherwise the system Default). Pass this as sourceVariantId when
    building a derived metric off this one to pin the exact config.
    """

    version_id: str = FieldInfo(alias="versionId")
    """
    The variant's current version. Immutable snapshot of the config — editing the
    metric produces a new versionId. Use it to detect config changes.
    """

    unit: Optional[LlmJudgeMetricResponseUnit] = None
    """Unit information if applicable"""


class ThresholdMetricResponseThreshold(BaseModel):
    aggregation_mode: Literal["EACH", "COUNT", "AVERAGE", "MIN", "MAX", "MEDIAN", "P95", "P99", "SUM"] = FieldInfo(
        alias="aggregationMode"
    )

    count_threshold: Optional[int] = FieldInfo(alias="countThreshold")

    display_name: Optional[str] = FieldInfo(alias="displayName")
    """
    The threshold’s name in words, without its comparison: `Agent Longest Pause` for
    a threshold whose `name` is `Agent Longest Pause <= 5000 (Agent)`. The metric’s
    `name` is unchanged. Null when the source metric no longer exists.
    """

    opens_issues: bool = FieldInfo(alias="opensIssues")
    """
    Whether a live call that fails this threshold opens or joins an issue in this
    project even when no alert watches it. True unless turned off, except Roark’s
    Speech Pace thresholds, which start false. Change it with `opensIssues` on PUT
    /v1/metric/definitions/{idOrSlug}.
    """

    operator: Literal[
        "GREATER_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN", "LESS_THAN_OR_EQUALS", "EQUALS", "NOT_EQUALS"
    ]

    rule: Optional[str]
    """
    What passes, in words, with the limit in the unit a person says:
    `thresholdValue` `5000` on a metric measured in milliseconds reads `Passes at 5
    s or less`. Null when `displayName` is null.
    """

    source_metric_definition_id: str = FieldInfo(alias="sourceMetricDefinitionId")

    source_participant_role: Optional[Literal["AGENT", "CUSTOMER", "SIMULATED_CUSTOMER", "BACKGROUND_SPEAKER"]] = (
        FieldInfo(alias="sourceParticipantRole")
    )

    source_variant_id: Optional[str] = FieldInfo(alias="sourceVariantId")

    threshold_value: str = FieldInfo(alias="thresholdValue")


class ThresholdMetricResponse(BaseModel):
    id: str
    """Unique identifier for the metric definition"""

    applicability_condition: Optional[str] = FieldInfo(alias="applicabilityCondition")
    """
    When this metric applies, in plain words (for example "the caller asks to stop
    being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
    meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
    verdict, and checks on it count only the conversations it applies to. Null or
    empty: it applies to every conversation.
    """

    calculation_type: Literal["THRESHOLD"] = FieldInfo(alias="calculationType")
    """Boolean metric derived by comparing a source metric against a threshold."""

    description: str
    """Description of what the metric measures"""

    evidence_source: Optional[LlmJudgeMetricResponseEvidenceSource] = FieldInfo(alias="evidenceSource")
    """
    For a Roark count or rate summed from the per-turn verdicts of a sibling metric
    (for example `incorrect_barge_in_yield_count` over
    `barge_in_yield_appropriateness`): where the reasoning and transcript positions
    live. The count value itself carries neither. `null` for a metric that is its
    own evidence.
    """

    grades_short_calls: bool = FieldInfo(alias="gradesShortCalls")
    """
    Whether a simulation scores this metric on a call with fewer than 4 transcript
    lines or where your agent never spoke. Such calls skip every metric without it.
    """

    limit_range: Optional[LlmJudgeMetricResponseLimitRange] = FieldInfo(alias="limitRange")
    """
    The range a threshold’s `value` on this metric is sensible in, in the metric’s
    own unit (see `unit`). Outside it a threshold passes or fails nearly every call:
    `5` on a pause measured in milliseconds is almost always 5 seconds mistyped.
    Advisory only: the API does not reject a value outside it. `null` when the
    platform has no opinion, which includes every custom metric.
    """

    metric_id: str = FieldInfo(alias="metricId")
    """Alias of `slug` retained for backwards compatibility. Same value as `slug`."""

    name: str
    """Name of the metric"""

    required_data: List[Literal["AGENT_TRANSCRIPT", "AGENT_TOOL_INVOCATIONS", "AGENT_RECORDING", "AGENT_TRACES"]] = (
        FieldInfo(alias="requiredData")
    )
    """
    Data this metric needs from your agent’s side of the call, which you send to
    Roark. Empty: Roark measures it from its own side. `AGENT_TRANSCRIPT`: what your
    agent’s speech-to-text heard during the call (the transcript it produced live,
    not one made afterwards from the recording), with the text your agent’s language
    model wrote for each of its own turns. The STT metrics read the caller’s turns
    in it, the TTS metrics your agent’s turns. `AGENT_TOOL_INVOCATIONS`: your
    agent’s tool calls. `AGENT_RECORDING`: your side’s recording of the call.
    `AGENT_TRACES`: OpenTelemetry traces from your voice pipeline. A check or
    formula needs everything the metrics it is built on need. Without the data, the
    metric records `captureStatus: NOT_APPLICABLE` or `DATA_MISSING` instead of a
    value.
    """

    requires_live_conversation: bool = FieldInfo(alias="requiresLiveConversation")
    """
    True when this metric can only be scored from a live recording
    (`supportedConversationSources` is `["LIVE"]`). Selecting one of these on a
    simulation run forces live enrichment: the run waits for your recording and, if
    none arrives, the metric produces no value. Check this before a run rather than
    discovering the wait afterwards. `requiredData` is the fuller version: it lists
    everything the metric needs from your agent’s side, including metrics that run
    on a simulation but still need your agent’s transcript.
    """

    scope: Literal["GLOBAL", "PER_PARTICIPANT"]
    """Whether metric is global or per-participant"""

    slug: str
    """Stable metric slug (e.g. "call_reason", "customer_satisfaction")"""

    supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] = FieldInfo(alias="supportedContexts")
    """Which levels this metric can produce values at"""

    supported_conversation_sources: Optional[List[Literal["SIMULATED", "LIVE"]]] = FieldInfo(
        alias="supportedConversationSources"
    )
    """
    Which kinds of conversation this metric can be scored on. `null` means both.
    `["LIVE"]` marks a metric that can only be scored from your own recording of a
    real call, and `["SIMULATED"]` one that only applies to simulations.
    """

    supports_variants: bool = FieldInfo(alias="supportsVariants")
    """
    Whether you can create a variant of this metric with `POST
    /v1/metric/definitions/{idOrSlug}/variants`. False for threshold metrics (their
    configuration comes from the metric they derive from), for HTTP request metrics
    (their configuration is the request, edited on the metric), for
    provider-computed metrics whose calculation lives in the collector rather than
    an editable prompt, and for metrics in a package that manages its own variants.
    Most of Roark’s own metrics are false, so read this rather than discovering it
    from a 403.
    """

    type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"]
    """Type of value this metric produces"""

    variant_id: str = FieldInfo(alias="variantId")
    """
    The resolved variant this response reflects (org-scoped Default if the org has
    customized it, otherwise the system Default). Pass this as sourceVariantId when
    building a derived metric off this one to pin the exact config.
    """

    version_id: str = FieldInfo(alias="versionId")
    """
    The variant's current version. Immutable snapshot of the config — editing the
    metric produces a new versionId. Use it to detect config changes.
    """

    threshold: Optional[ThresholdMetricResponseThreshold] = None
    """Threshold configuration."""

    unit: Optional[LlmJudgeMetricResponseUnit] = None
    """Unit information if applicable"""


class FormulaMetricResponseFormulaSource(BaseModel):
    source_metric_definition_id: str = FieldInfo(alias="sourceMetricDefinitionId")

    source_variant_id: Optional[str] = FieldInfo(alias="sourceVariantId")


class FormulaMetricResponseFormula(BaseModel):
    expression: str

    sources: List[FormulaMetricResponseFormulaSource]


class FormulaMetricResponse(BaseModel):
    id: str
    """Unique identifier for the metric definition"""

    applicability_condition: Optional[str] = FieldInfo(alias="applicabilityCondition")
    """
    When this metric applies, in plain words (for example "the caller asks to stop
    being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
    meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
    verdict, and checks on it count only the conversations it applies to. Null or
    empty: it applies to every conversation.
    """

    calculation_type: Literal["FORMULA"] = FieldInfo(alias="calculationType")
    """Metric computed by evaluating an expression over other metrics."""

    description: str
    """Description of what the metric measures"""

    evidence_source: Optional[LlmJudgeMetricResponseEvidenceSource] = FieldInfo(alias="evidenceSource")
    """
    For a Roark count or rate summed from the per-turn verdicts of a sibling metric
    (for example `incorrect_barge_in_yield_count` over
    `barge_in_yield_appropriateness`): where the reasoning and transcript positions
    live. The count value itself carries neither. `null` for a metric that is its
    own evidence.
    """

    formula: FormulaMetricResponseFormula
    """Formula configuration."""

    grades_short_calls: bool = FieldInfo(alias="gradesShortCalls")
    """
    Whether a simulation scores this metric on a call with fewer than 4 transcript
    lines or where your agent never spoke. Such calls skip every metric without it.
    """

    limit_range: Optional[LlmJudgeMetricResponseLimitRange] = FieldInfo(alias="limitRange")
    """
    The range a threshold’s `value` on this metric is sensible in, in the metric’s
    own unit (see `unit`). Outside it a threshold passes or fails nearly every call:
    `5` on a pause measured in milliseconds is almost always 5 seconds mistyped.
    Advisory only: the API does not reject a value outside it. `null` when the
    platform has no opinion, which includes every custom metric.
    """

    metric_id: str = FieldInfo(alias="metricId")
    """Alias of `slug` retained for backwards compatibility. Same value as `slug`."""

    name: str
    """Name of the metric"""

    required_data: List[Literal["AGENT_TRANSCRIPT", "AGENT_TOOL_INVOCATIONS", "AGENT_RECORDING", "AGENT_TRACES"]] = (
        FieldInfo(alias="requiredData")
    )
    """
    Data this metric needs from your agent’s side of the call, which you send to
    Roark. Empty: Roark measures it from its own side. `AGENT_TRANSCRIPT`: what your
    agent’s speech-to-text heard during the call (the transcript it produced live,
    not one made afterwards from the recording), with the text your agent’s language
    model wrote for each of its own turns. The STT metrics read the caller’s turns
    in it, the TTS metrics your agent’s turns. `AGENT_TOOL_INVOCATIONS`: your
    agent’s tool calls. `AGENT_RECORDING`: your side’s recording of the call.
    `AGENT_TRACES`: OpenTelemetry traces from your voice pipeline. A check or
    formula needs everything the metrics it is built on need. Without the data, the
    metric records `captureStatus: NOT_APPLICABLE` or `DATA_MISSING` instead of a
    value.
    """

    requires_live_conversation: bool = FieldInfo(alias="requiresLiveConversation")
    """
    True when this metric can only be scored from a live recording
    (`supportedConversationSources` is `["LIVE"]`). Selecting one of these on a
    simulation run forces live enrichment: the run waits for your recording and, if
    none arrives, the metric produces no value. Check this before a run rather than
    discovering the wait afterwards. `requiredData` is the fuller version: it lists
    everything the metric needs from your agent’s side, including metrics that run
    on a simulation but still need your agent’s transcript.
    """

    scope: Literal["GLOBAL", "PER_PARTICIPANT"]
    """Whether metric is global or per-participant"""

    slug: str
    """Stable metric slug (e.g. "call_reason", "customer_satisfaction")"""

    supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] = FieldInfo(alias="supportedContexts")
    """Which levels this metric can produce values at"""

    supported_conversation_sources: Optional[List[Literal["SIMULATED", "LIVE"]]] = FieldInfo(
        alias="supportedConversationSources"
    )
    """
    Which kinds of conversation this metric can be scored on. `null` means both.
    `["LIVE"]` marks a metric that can only be scored from your own recording of a
    real call, and `["SIMULATED"]` one that only applies to simulations.
    """

    supports_variants: bool = FieldInfo(alias="supportsVariants")
    """
    Whether you can create a variant of this metric with `POST
    /v1/metric/definitions/{idOrSlug}/variants`. False for threshold metrics (their
    configuration comes from the metric they derive from), for HTTP request metrics
    (their configuration is the request, edited on the metric), for
    provider-computed metrics whose calculation lives in the collector rather than
    an editable prompt, and for metrics in a package that manages its own variants.
    Most of Roark’s own metrics are false, so read this rather than discovering it
    from a 403.
    """

    type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"]
    """Type of value this metric produces"""

    variant_id: str = FieldInfo(alias="variantId")
    """
    The resolved variant this response reflects (org-scoped Default if the org has
    customized it, otherwise the system Default). Pass this as sourceVariantId when
    building a derived metric off this one to pin the exact config.
    """

    version_id: str = FieldInfo(alias="versionId")
    """
    The variant's current version. Immutable snapshot of the config — editing the
    metric produces a new versionId. Use it to detect config changes.
    """

    unit: Optional[LlmJudgeMetricResponseUnit] = None
    """Unit information if applicable"""


class PatternMetricResponsePatternOutcome(BaseModel):
    operator: Literal[
        "GREATER_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN", "LESS_THAN_OR_EQUALS", "EQUALS", "NOT_EQUALS"
    ]

    source_metric_definition_id: str = FieldInfo(alias="sourceMetricDefinitionId")

    source_participant_role: Optional[Literal["AGENT", "CUSTOMER", "SIMULATED_CUSTOMER", "BACKGROUND_SPEAKER"]] = (
        FieldInfo(alias="sourceParticipantRole")
    )

    source_variant_id: Optional[str] = FieldInfo(alias="sourceVariantId")

    threshold_value: str = FieldInfo(alias="thresholdValue")

    window_after: Optional[int] = FieldInfo(alias="windowAfter")

    window_before: Optional[int] = FieldInfo(alias="windowBefore")


class PatternMetricResponsePatternTrigger(BaseModel):
    operator: Literal[
        "GREATER_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN", "LESS_THAN_OR_EQUALS", "EQUALS", "NOT_EQUALS"
    ]

    source_metric_definition_id: str = FieldInfo(alias="sourceMetricDefinitionId")

    source_participant_role: Optional[Literal["AGENT", "CUSTOMER", "SIMULATED_CUSTOMER", "BACKGROUND_SPEAKER"]] = (
        FieldInfo(alias="sourceParticipantRole")
    )

    source_variant_id: Optional[str] = FieldInfo(alias="sourceVariantId")

    threshold_value: str = FieldInfo(alias="thresholdValue")


class PatternMetricResponsePattern(BaseModel):
    operation: Literal["PATTERN_EXISTS", "PATTERN_COUNT", "OUTCOME_AGGREGATE"]

    outcome: Optional[PatternMetricResponsePatternOutcome]

    trigger_combinator: Optional[Literal["AND", "OR"]] = FieldInfo(alias="triggerCombinator")

    triggers: List[PatternMetricResponsePatternTrigger]

    window_mode: Optional[str] = FieldInfo(alias="windowMode")


class PatternMetricResponse(BaseModel):
    id: str
    """Unique identifier for the metric definition"""

    applicability_condition: Optional[str] = FieldInfo(alias="applicabilityCondition")
    """
    When this metric applies, in plain words (for example "the caller asks to stop
    being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
    meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
    verdict, and checks on it count only the conversations it applies to. Null or
    empty: it applies to every conversation.
    """

    calculation_type: Literal["PATTERN"] = FieldInfo(alias="calculationType")
    """Metric detecting a trigger condition followed by an outcome within a window."""

    description: str
    """Description of what the metric measures"""

    evidence_source: Optional[LlmJudgeMetricResponseEvidenceSource] = FieldInfo(alias="evidenceSource")
    """
    For a Roark count or rate summed from the per-turn verdicts of a sibling metric
    (for example `incorrect_barge_in_yield_count` over
    `barge_in_yield_appropriateness`): where the reasoning and transcript positions
    live. The count value itself carries neither. `null` for a metric that is its
    own evidence.
    """

    grades_short_calls: bool = FieldInfo(alias="gradesShortCalls")
    """
    Whether a simulation scores this metric on a call with fewer than 4 transcript
    lines or where your agent never spoke. Such calls skip every metric without it.
    """

    limit_range: Optional[LlmJudgeMetricResponseLimitRange] = FieldInfo(alias="limitRange")
    """
    The range a threshold’s `value` on this metric is sensible in, in the metric’s
    own unit (see `unit`). Outside it a threshold passes or fails nearly every call:
    `5` on a pause measured in milliseconds is almost always 5 seconds mistyped.
    Advisory only: the API does not reject a value outside it. `null` when the
    platform has no opinion, which includes every custom metric.
    """

    metric_id: str = FieldInfo(alias="metricId")
    """Alias of `slug` retained for backwards compatibility. Same value as `slug`."""

    name: str
    """Name of the metric"""

    pattern: PatternMetricResponsePattern
    """Pattern configuration."""

    required_data: List[Literal["AGENT_TRANSCRIPT", "AGENT_TOOL_INVOCATIONS", "AGENT_RECORDING", "AGENT_TRACES"]] = (
        FieldInfo(alias="requiredData")
    )
    """
    Data this metric needs from your agent’s side of the call, which you send to
    Roark. Empty: Roark measures it from its own side. `AGENT_TRANSCRIPT`: what your
    agent’s speech-to-text heard during the call (the transcript it produced live,
    not one made afterwards from the recording), with the text your agent’s language
    model wrote for each of its own turns. The STT metrics read the caller’s turns
    in it, the TTS metrics your agent’s turns. `AGENT_TOOL_INVOCATIONS`: your
    agent’s tool calls. `AGENT_RECORDING`: your side’s recording of the call.
    `AGENT_TRACES`: OpenTelemetry traces from your voice pipeline. A check or
    formula needs everything the metrics it is built on need. Without the data, the
    metric records `captureStatus: NOT_APPLICABLE` or `DATA_MISSING` instead of a
    value.
    """

    requires_live_conversation: bool = FieldInfo(alias="requiresLiveConversation")
    """
    True when this metric can only be scored from a live recording
    (`supportedConversationSources` is `["LIVE"]`). Selecting one of these on a
    simulation run forces live enrichment: the run waits for your recording and, if
    none arrives, the metric produces no value. Check this before a run rather than
    discovering the wait afterwards. `requiredData` is the fuller version: it lists
    everything the metric needs from your agent’s side, including metrics that run
    on a simulation but still need your agent’s transcript.
    """

    scope: Literal["GLOBAL", "PER_PARTICIPANT"]
    """Whether metric is global or per-participant"""

    slug: str
    """Stable metric slug (e.g. "call_reason", "customer_satisfaction")"""

    supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] = FieldInfo(alias="supportedContexts")
    """Which levels this metric can produce values at"""

    supported_conversation_sources: Optional[List[Literal["SIMULATED", "LIVE"]]] = FieldInfo(
        alias="supportedConversationSources"
    )
    """
    Which kinds of conversation this metric can be scored on. `null` means both.
    `["LIVE"]` marks a metric that can only be scored from your own recording of a
    real call, and `["SIMULATED"]` one that only applies to simulations.
    """

    supports_variants: bool = FieldInfo(alias="supportsVariants")
    """
    Whether you can create a variant of this metric with `POST
    /v1/metric/definitions/{idOrSlug}/variants`. False for threshold metrics (their
    configuration comes from the metric they derive from), for HTTP request metrics
    (their configuration is the request, edited on the metric), for
    provider-computed metrics whose calculation lives in the collector rather than
    an editable prompt, and for metrics in a package that manages its own variants.
    Most of Roark’s own metrics are false, so read this rather than discovering it
    from a 403.
    """

    type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"]
    """Type of value this metric produces"""

    variant_id: str = FieldInfo(alias="variantId")
    """
    The resolved variant this response reflects (org-scoped Default if the org has
    customized it, otherwise the system Default). Pass this as sourceVariantId when
    building a derived metric off this one to pin the exact config.
    """

    version_id: str = FieldInfo(alias="versionId")
    """
    The variant's current version. Immutable snapshot of the config — editing the
    metric produces a new versionId. Use it to detect config changes.
    """

    unit: Optional[LlmJudgeMetricResponseUnit] = None
    """Unit information if applicable"""


class HTTPRequestMetricResponseHTTPRequest(BaseModel):
    body: Optional[str]
    """The JSON body template, or null when the default payload is sent"""

    headers: Dict[str, str]
    """Request headers as key-value pairs"""

    max_attempts: Optional[int] = FieldInfo(alias="maxAttempts")
    """
    How many times Roark sends the request before recording an error. Null is the
    default, 3.
    """

    method: Literal["GET", "POST"]

    timeout_ms: Optional[int] = FieldInfo(alias="timeoutMs")
    """
    How long Roark waits for each attempt, in milliseconds. Null is the default,
    30000.
    """

    url: str
    """The URL the request is sent to, placeholders included"""


class HTTPRequestMetricResponse(BaseModel):
    id: str
    """Unique identifier for the metric definition"""

    applicability_condition: Optional[str] = FieldInfo(alias="applicabilityCondition")
    """
    When this metric applies, in plain words (for example "the caller asks to stop
    being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
    meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
    verdict, and checks on it count only the conversations it applies to. Null or
    empty: it applies to every conversation.
    """

    boolean_false_label: Optional[str] = FieldInfo(alias="booleanFalseLabel")
    """What a failed check is called"""

    boolean_true_label: Optional[str] = FieldInfo(alias="booleanTrueLabel")
    """What a passed check is called"""

    calculation_type: Literal["HTTP_REQUEST"] = FieldInfo(alias="calculationType")
    """
    BOOLEAN metric answered by your own endpoint: Roark sends a request about each
    call and records the {"passed", "reason"} it answers with.
    """

    description: str
    """Description of what the metric measures"""

    evidence_source: Optional[LlmJudgeMetricResponseEvidenceSource] = FieldInfo(alias="evidenceSource")
    """
    For a Roark count or rate summed from the per-turn verdicts of a sibling metric
    (for example `incorrect_barge_in_yield_count` over
    `barge_in_yield_appropriateness`): where the reasoning and transcript positions
    live. The count value itself carries neither. `null` for a metric that is its
    own evidence.
    """

    grades_short_calls: bool = FieldInfo(alias="gradesShortCalls")
    """
    Whether a simulation scores this metric on a call with fewer than 4 transcript
    lines or where your agent never spoke. Such calls skip every metric without it.
    """

    http_request: Optional[HTTPRequestMetricResponseHTTPRequest] = FieldInfo(alias="httpRequest")
    """The request this metric sends."""

    limit_range: Optional[LlmJudgeMetricResponseLimitRange] = FieldInfo(alias="limitRange")
    """
    The range a threshold’s `value` on this metric is sensible in, in the metric’s
    own unit (see `unit`). Outside it a threshold passes or fails nearly every call:
    `5` on a pause measured in milliseconds is almost always 5 seconds mistyped.
    Advisory only: the API does not reject a value outside it. `null` when the
    platform has no opinion, which includes every custom metric.
    """

    metric_id: str = FieldInfo(alias="metricId")
    """Alias of `slug` retained for backwards compatibility. Same value as `slug`."""

    name: str
    """Name of the metric"""

    required_data: List[Literal["AGENT_TRANSCRIPT", "AGENT_TOOL_INVOCATIONS", "AGENT_RECORDING", "AGENT_TRACES"]] = (
        FieldInfo(alias="requiredData")
    )
    """
    Data this metric needs from your agent’s side of the call, which you send to
    Roark. Empty: Roark measures it from its own side. `AGENT_TRANSCRIPT`: what your
    agent’s speech-to-text heard during the call (the transcript it produced live,
    not one made afterwards from the recording), with the text your agent’s language
    model wrote for each of its own turns. The STT metrics read the caller’s turns
    in it, the TTS metrics your agent’s turns. `AGENT_TOOL_INVOCATIONS`: your
    agent’s tool calls. `AGENT_RECORDING`: your side’s recording of the call.
    `AGENT_TRACES`: OpenTelemetry traces from your voice pipeline. A check or
    formula needs everything the metrics it is built on need. Without the data, the
    metric records `captureStatus: NOT_APPLICABLE` or `DATA_MISSING` instead of a
    value.
    """

    requires_live_conversation: bool = FieldInfo(alias="requiresLiveConversation")
    """
    True when this metric can only be scored from a live recording
    (`supportedConversationSources` is `["LIVE"]`). Selecting one of these on a
    simulation run forces live enrichment: the run waits for your recording and, if
    none arrives, the metric produces no value. Check this before a run rather than
    discovering the wait afterwards. `requiredData` is the fuller version: it lists
    everything the metric needs from your agent’s side, including metrics that run
    on a simulation but still need your agent’s transcript.
    """

    scope: Literal["GLOBAL", "PER_PARTICIPANT"]
    """Whether metric is global or per-participant"""

    slug: str
    """Stable metric slug (e.g. "call_reason", "customer_satisfaction")"""

    supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] = FieldInfo(alias="supportedContexts")
    """Which levels this metric can produce values at"""

    supported_conversation_sources: Optional[List[Literal["SIMULATED", "LIVE"]]] = FieldInfo(
        alias="supportedConversationSources"
    )
    """
    Which kinds of conversation this metric can be scored on. `null` means both.
    `["LIVE"]` marks a metric that can only be scored from your own recording of a
    real call, and `["SIMULATED"]` one that only applies to simulations.
    """

    supports_variants: bool = FieldInfo(alias="supportsVariants")
    """
    Whether you can create a variant of this metric with `POST
    /v1/metric/definitions/{idOrSlug}/variants`. False for threshold metrics (their
    configuration comes from the metric they derive from), for HTTP request metrics
    (their configuration is the request, edited on the metric), for
    provider-computed metrics whose calculation lives in the collector rather than
    an editable prompt, and for metrics in a package that manages its own variants.
    Most of Roark’s own metrics are false, so read this rather than discovering it
    from a 403.
    """

    type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"]
    """Type of value this metric produces"""

    variant_id: str = FieldInfo(alias="variantId")
    """
    The resolved variant this response reflects (org-scoped Default if the org has
    customized it, otherwise the system Default). Pass this as sourceVariantId when
    building a derived metric off this one to pin the exact config.
    """

    version_id: str = FieldInfo(alias="versionId")
    """
    The variant's current version. Immutable snapshot of the config — editing the
    metric produces a new versionId. Use it to detect config changes.
    """

    unit: Optional[LlmJudgeMetricResponseUnit] = None
    """Unit information if applicable"""


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")

    limit: int

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")


class MetricListDefinitionsResponse(BaseModel):
    """Cursor-paginated metric definitions available in the project"""

    data: List[
        Union[
            LlmJudgeMetricResponse,
            ProviderMetricResponse,
            ThresholdMetricResponse,
            FormulaMetricResponse,
            PatternMetricResponse,
            HTTPRequestMetricResponse,
        ]
    ]

    pagination: Pagination

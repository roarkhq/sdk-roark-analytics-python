# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "LiveReportDocumentDetailParam",
    "Definition",
    "DefinitionFilter",
    "DefinitionTarget",
    "Document",
    "DocumentAgent",
    "DocumentAgentTarget",
    "DocumentAppendix",
    "DocumentChart",
    "DocumentChartSery",
    "DocumentChartSeryBucket",
    "DocumentCheck",
    "DocumentEvidence",
    "DocumentExecutiveSummary",
    "DocumentExecutiveSummaryKeyFinding",
    "DocumentExecutiveSummaryKeyFindingCall",
    "DocumentExecutiveSummaryKeyFindingCallFact",
    "DocumentExecutiveSummarySection",
    "DocumentHeadline",
    "DocumentHeadlineStatTile",
    "DocumentRecommendation",
    "DocumentTarget",
    "DocumentTargetSery",
    "DocumentTheme",
    "DocumentThemeCheck",
    "DocumentThemeCollectorQuote",
    "DocumentThemeExcerpt",
    "DocumentThemeExcerptTurn",
    "DocumentThemeIssue",
    "DocumentVolume",
    "DocumentVolumeEnding",
    "SuggestedMetric",
]


class DefinitionFilter(TypedDict, total=False):
    type: Required[
        Literal["METRIC_PROPERTY", "CALL_PROPERTY", "AGENT_PROPERTY", "CALL_ID", "MODALITY", "DATASET", "METRIC_VALUE"]
    ]
    """What the filter narrows on. GET /v1/analytics/schema lists each type."""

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
    """
    Defaults to EQUALS. IS_SET / IS_NOT_SET (CALL_PROPERTY only) keep conversations
    where the property is set, whatever the value, or missing (never sent, sent as
    null, or removed); they take no value.
    """

    property: str
    """
    The property to compare. Required for CALL_PROPERTY and METRIC_PROPERTY; may be
    omitted for AGENT_PROPERTY, DATASET, MODALITY and CALL_ID.
    """

    value: Union[str, float, bool]
    """
    The value to compare against (an agent id, "call" / "chat", a property value).
    Required except with IS_SET / IS_NOT_SET.
    """


class DefinitionTarget(TypedDict, total=False):
    metric: Required[str]
    """The metric's slug (e.g. `task_completion`) or id."""

    value: Required[float]
    """The bar, in display units. A PASS_RATE bar is a percentage, 0-100."""

    aggregation: Literal["PASS_RATE", "AVG", "MEDIAN", "PERCENTILE", "MIN", "MAX"]
    """Defaults to PASS_RATE for thresholds and booleans, AVG for anything numeric."""

    comparator: Literal["AT_LEAST", "AT_MOST"]
    """
    AT_LEAST (default for PASS_RATE) or AT_MOST (default for every other
    aggregation).
    """

    label: str
    """Shown instead of the metric's name."""

    pass_operator: Annotated[
        Literal[
            "EQUALS", "NOT_EQUALS", "GREATER_THAN", "GREATER_THAN_OR_EQUAL_TO", "LESS_THAN", "LESS_THAN_OR_EQUAL_TO"
        ],
        PropertyInfo(alias="passOperator"),
    ]
    """
    PASS_RATE on a metric that isn't a threshold: the per-call condition a call
    passes on.
    """

    pass_value: Annotated[Union[str, float, bool], PropertyInfo(alias="passValue")]

    percentile: int
    """Required with PERCENTILE, e.g. 95."""


class Definition(TypedDict, total=False):
    agent_id: Required[Annotated[Optional[str], PropertyInfo(alias="agentId")]]

    agent_name: Required[Annotated[Optional[str], PropertyInfo(alias="agentName")]]

    dashboard_id: Required[Annotated[Optional[str], PropertyInfo(alias="dashboardId")]]

    description: Required[Optional[str]]

    filters: Required[Iterable[DefinitionFilter]]

    include_transcript_excerpts: Required[Annotated[bool, PropertyInfo(alias="includeTranscriptExcerpts")]]

    name: Required[str]

    targets: Required[Iterable[DefinitionTarget]]


class DocumentAgentTarget(TypedDict, total=False):
    actual: Required[Optional[float]]

    actual_label: Required[Annotated[Optional[str], PropertyInfo(alias="actualLabel")]]

    key: Required[str]

    status: Required[Literal["MET", "MISSED", "NO_DATA"]]


class DocumentAgent(TypedDict, total=False):
    agent_id: Required[Annotated[str, PropertyInfo(alias="agentId")]]

    agent_name: Required[Annotated[str, PropertyInfo(alias="agentName")]]

    conversation_count: Required[Annotated[int, PropertyInfo(alias="conversationCount")]]

    share_pct: Required[Annotated[float, PropertyInfo(alias="sharePct")]]

    targets: Required[Iterable[DocumentAgentTarget]]


class DocumentAppendix(TypedDict, total=False):
    methodology: Required[str]

    notes: Required[SequenceNotStr[str]]


class DocumentChartSeryBucket(TypedDict, total=False):
    date: Required[str]

    value: Required[float]

    comparison_date: Annotated[str, PropertyInfo(alias="comparisonDate")]

    comparison_value: Annotated[float, PropertyInfo(alias="comparisonValue")]

    passed: float

    percentage_of_baseline: Annotated[float, PropertyInfo(alias="percentageOfBaseline")]

    sample_size: Annotated[float, PropertyInfo(alias="sampleSize")]


class DocumentChartSery(TypedDict, total=False):
    aggregation: Required[Literal["COUNT", "AVG", "MIN", "MAX", "SUM", "MEDIAN", "PERCENTILE", "PASS_RATE"]]

    breakdown_value: Required[Annotated[Optional[str], PropertyInfo(alias="breakdownValue")]]

    buckets: Required[Iterable[DocumentChartSeryBucket]]

    comparison_group: Required[Annotated[Optional[str], PropertyInfo(alias="comparisonGroup")]]

    comparison_value: Required[Annotated[Optional[float], PropertyInfo(alias="comparisonValue")]]

    measure_index: Required[Annotated[int, PropertyInfo(alias="measureIndex")]]

    metric: Required[Optional[str]]

    percentage_of_baseline: Required[Annotated[Optional[float], PropertyInfo(alias="percentageOfBaseline")]]

    sample_size: Required[Annotated[Optional[float], PropertyInfo(alias="sampleSize")]]

    type: Required[Literal["METRIC", "CONVERSATION", "UPTIME"]]

    value: Required[float]


class DocumentChart(TypedDict, total=False):
    blocked: Required[bool]

    description: Required[Optional[str]]

    display: Required[Literal["LINE", "NUMBER", "RADAR", "STACKED_BAR", "TABLE"]]

    error: Required[Optional[str]]

    interval: Required[Literal["HOUR", "DAY", "WEEK", "MONTH"]]

    name: Required[str]

    omitted_series: Required[Annotated[int, PropertyInfo(alias="omittedSeries")]]

    series: Required[Iterable[DocumentChartSery]]


class DocumentCheck(TypedDict, total=False):
    check_name: Required[Annotated[str, PropertyInfo(alias="checkName")]]

    comparable: Required[bool]

    delta_pts: Required[Annotated[Optional[float], PropertyInfo(alias="deltaPts")]]

    evaluated_count: Required[Annotated[int, PropertyInfo(alias="evaluatedCount")]]

    failed_count: Required[Annotated[int, PropertyInfo(alias="failedCount")]]

    is_target: Required[Annotated[bool, PropertyInfo(alias="isTarget")]]

    metric_definition_id: Required[Annotated[str, PropertyInfo(alias="metricDefinitionId")]]

    metric_slug: Required[Annotated[str, PropertyInfo(alias="metricSlug")]]

    pass_rate_pct: Required[Annotated[Optional[float], PropertyInfo(alias="passRatePct")]]

    previous_pass_rate_pct: Required[Annotated[Optional[float], PropertyInfo(alias="previousPassRatePct")]]


class DocumentEvidence(TypedDict, total=False):
    failing_conversation_count: Required[Annotated[int, PropertyInfo(alias="failingConversationCount")]]

    failing_count_is_lower_bound: Required[Annotated[bool, PropertyInfo(alias="failingCountIsLowerBound")]]

    read_conversation_count: Required[Annotated[int, PropertyInfo(alias="readConversationCount")]]

    sampled: Required[bool]


class DocumentExecutiveSummaryKeyFindingCallFact(TypedDict, total=False):
    basis: Required[Literal["CONTRADICTS_GIVEN", "CONTRADICTS_CONVERSATION", "NOT_GIVEN"]]

    truth_quote: Required[Annotated[Optional[str], PropertyInfo(alias="truthQuote")]]

    truth_ref: Required[Annotated[Optional[str], PropertyInfo(alias="truthRef")]]

    truth_source_kind: Required[
        Annotated[
            Optional[Literal["AGENT_PROMPT", "KNOWLEDGE_BASE", "TOOL_RESULT", "CALLER"]],
            PropertyInfo(alias="truthSourceKind"),
        ]
    ]


class DocumentExecutiveSummaryKeyFindingCall(TypedDict, total=False):
    call_id: Required[Annotated[Optional[str], PropertyInfo(alias="callId")]]

    conversation_id: Required[Annotated[str, PropertyInfo(alias="conversationId")]]

    cue_ms: Required[Annotated[Optional[int], PropertyInfo(alias="cueMs")]]

    persona_name: Required[Annotated[Optional[str], PropertyInfo(alias="personaName")]]

    fact: Optional[DocumentExecutiveSummaryKeyFindingCallFact]


class DocumentExecutiveSummaryKeyFinding(TypedDict, total=False):
    body: Required[str]

    title: Required[str]

    calls: Iterable[DocumentExecutiveSummaryKeyFindingCall]

    metric_definition_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="metricDefinitionIds")]

    theme_slugs: Annotated[SequenceNotStr[str], PropertyInfo(alias="themeSlugs")]


class DocumentExecutiveSummarySection(TypedDict, total=False):
    body: Required[str]

    heading: Required[Optional[str]]

    metric_definition_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="metricDefinitionIds")]

    theme_slugs: Annotated[SequenceNotStr[str], PropertyInfo(alias="themeSlugs")]


class DocumentExecutiveSummary(TypedDict, total=False):
    key_findings: Required[Annotated[Iterable[DocumentExecutiveSummaryKeyFinding], PropertyInfo(alias="keyFindings")]]

    paragraphs: Required[SequenceNotStr[str]]

    sections: Iterable[DocumentExecutiveSummarySection]


class DocumentHeadlineStatTile(TypedDict, total=False):
    delta_direction: Required[
        Annotated[Optional[Literal["POSITIVE", "NEGATIVE", "NEUTRAL"]], PropertyInfo(alias="deltaDirection")]
    ]

    label: Required[str]

    sub: Required[Optional[str]]

    value: Required[str]


class DocumentHeadline(TypedDict, total=False):
    agent_name: Required[Annotated[Optional[str], PropertyInfo(alias="agentName")]]

    cadence: Required[Optional[Literal["DAILY", "WEEKLY", "MONTHLY"]]]

    period_end_iso: Required[Annotated[str, PropertyInfo(alias="periodEndIso")]]

    period_label: Required[Annotated[str, PropertyInfo(alias="periodLabel")]]

    period_start_iso: Required[Annotated[str, PropertyInfo(alias="periodStartIso")]]

    report_name: Required[Annotated[str, PropertyInfo(alias="reportName")]]

    stat_tiles: Required[Annotated[Iterable[DocumentHeadlineStatTile], PropertyInfo(alias="statTiles")]]

    timezone: Required[str]

    verdict: Required[Literal["ON_TARGET", "OFF_TARGET", "NO_TARGETS", "NO_DATA"]]

    verdict_prose: Required[Annotated[str, PropertyInfo(alias="verdictProse")]]


class DocumentRecommendation(TypedDict, total=False):
    after_text: Required[Annotated[Optional[str], PropertyInfo(alias="afterText")]]

    before_text: Required[Annotated[Optional[str], PropertyInfo(alias="beforeText")]]

    body: Required[str]

    channel: Required[
        Optional[Literal["PROMPT", "VOICE_CONFIG", "STT", "SPEECH_MODEL", "LLM_MODEL", "INFRA", "EXTERNAL"]]
    ]

    order: Required[int]

    prompt_optimization_finding_id: Required[
        Annotated[Optional[str], PropertyInfo(alias="promptOptimizationFindingId")]
    ]

    severity: Required[Optional[Literal["HIGH", "MEDIUM", "LOW"]]]

    source: Required[Literal["PROMPT_OPTIMIZER", "DEBRIEF"]]

    theme_slugs: Required[Annotated[SequenceNotStr[str], PropertyInfo(alias="themeSlugs")]]

    title: Required[str]


class DocumentTargetSery(TypedDict, total=False):
    date: Required[str]

    sample_size: Required[Annotated[Optional[int], PropertyInfo(alias="sampleSize")]]

    value: Required[Optional[float]]


class DocumentTarget(TypedDict, total=False):
    actual: Required[Optional[float]]

    actual_label: Required[Annotated[Optional[str], PropertyInfo(alias="actualLabel")]]

    aggregation: Required[Literal["PASS_RATE", "AVG", "MEDIAN", "PERCENTILE", "MIN", "MAX"]]

    comparator: Required[Literal["AT_LEAST", "AT_MOST"]]

    delta_direction: Required[
        Annotated[Optional[Literal["POSITIVE", "NEGATIVE", "NEUTRAL"]], PropertyInfo(alias="deltaDirection")]
    ]

    delta_label: Required[Annotated[Optional[str], PropertyInfo(alias="deltaLabel")]]

    error: Required[Optional[str]]

    failing_conversation_count: Required[Annotated[Optional[int], PropertyInfo(alias="failingConversationCount")]]

    key: Required[str]

    label: Required[str]

    lifecycle: Required[Optional[Literal["NEW_MISS", "STILL_MISSED", "RECOVERED", "HOLDING"]]]

    metric_definition_id: Required[Annotated[Optional[str], PropertyInfo(alias="metricDefinitionId")]]

    metric_name: Required[Annotated[str, PropertyInfo(alias="metricName")]]

    metric_slug: Required[Annotated[str, PropertyInfo(alias="metricSlug")]]

    percentile: Required[Optional[int]]

    previous: Required[Optional[float]]

    previous_label: Required[Annotated[Optional[str], PropertyInfo(alias="previousLabel")]]

    sample_size: Required[Annotated[int, PropertyInfo(alias="sampleSize")]]

    series: Required[Iterable[DocumentTargetSery]]

    status: Required[Literal["MET", "MISSED", "NO_DATA"]]

    target_label: Required[Annotated[str, PropertyInfo(alias="targetLabel")]]

    target_value: Required[Annotated[float, PropertyInfo(alias="targetValue")]]

    unit: Required[Literal["PERCENT", "VALUE"]]


class DocumentThemeCollectorQuote(TypedDict, total=False):
    conversation_id: Required[Annotated[str, PropertyInfo(alias="conversationId")]]

    metric_name: Required[Annotated[str, PropertyInfo(alias="metricName")]]

    quote: Required[str]


class DocumentThemeExcerptTurn(TypedDict, total=False):
    flag_note: Required[Annotated[Optional[str], PropertyInfo(alias="flagNote")]]

    flagged: Required[bool]

    offset_ms: Required[Annotated[Optional[int], PropertyInfo(alias="offsetMs")]]

    role: Required[Literal["AGENT", "CUSTOMER", "SIMULATED_CUSTOMER", "BACKGROUND_SPEAKER"]]

    text: Required[str]


class DocumentThemeExcerpt(TypedDict, total=False):
    call_id: Required[Annotated[Optional[str], PropertyInfo(alias="callId")]]

    caption: Required[Optional[str]]

    conversation_id: Required[Annotated[str, PropertyInfo(alias="conversationId")]]

    persona_name: Required[Annotated[Optional[str], PropertyInfo(alias="personaName")]]

    scenario_name: Required[Annotated[Optional[str], PropertyInfo(alias="scenarioName")]]

    turns: Required[Iterable[DocumentThemeExcerptTurn]]


class DocumentThemeIssue(TypedDict, total=False):
    id: Required[str]

    first_seen_at_iso: Required[Annotated[Optional[str], PropertyInfo(alias="firstSeenAtIso")]]

    status: Required[str]

    title: Required[str]


class DocumentThemeCheck(TypedDict, total=False):
    check_name: Required[Annotated[str, PropertyInfo(alias="checkName")]]

    conversation_ids: Required[Annotated[SequenceNotStr[str], PropertyInfo(alias="conversationIds")]]

    metric_definition_id: Required[Annotated[str, PropertyInfo(alias="metricDefinitionId")]]


class DocumentTheme(TypedDict, total=False):
    affected_conversation_count: Required[Annotated[int, PropertyInfo(alias="affectedConversationCount")]]

    analysis: Required[str]

    check_names: Required[Annotated[SequenceNotStr[str], PropertyInfo(alias="checkNames")]]

    collector_quote: Required[Annotated[Optional[DocumentThemeCollectorQuote], PropertyInfo(alias="collectorQuote")]]

    estimated_affected_conversation_count: Required[
        Annotated[Optional[int], PropertyInfo(alias="estimatedAffectedConversationCount")]
    ]

    excerpts: Required[Iterable[DocumentThemeExcerpt]]

    flagged_for_impact: Required[Annotated[bool, PropertyInfo(alias="flaggedForImpact")]]

    impact: Required[Optional[Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]]]

    impact_reason: Required[Annotated[Optional[str], PropertyInfo(alias="impactReason")]]

    issue: Required[Optional[DocumentThemeIssue]]

    lifecycle: Required[Optional[Literal["NEW", "PERSISTENT", "IMPROVING", "FIXED"]]]

    member_conversation_ids: Required[Annotated[SequenceNotStr[str], PropertyInfo(alias="memberConversationIds")]]

    metric_definition_ids: Required[Annotated[SequenceNotStr[str], PropertyInfo(alias="metricDefinitionIds")]]

    prevalence: Required[Optional[Literal["WIDESPREAD", "RECURRING", "ISOLATED"]]]

    root_cause_channel: Required[
        Annotated[
            Optional[Literal["PROMPT", "VOICE_CONFIG", "STT", "SPEECH_MODEL", "LLM_MODEL", "INFRA", "EXTERNAL"]],
            PropertyInfo(alias="rootCauseChannel"),
        ]
    ]

    severity: Required[Literal["HIGH", "MEDIUM", "LOW"]]

    slug: Required[str]

    title: Required[str]

    total_conversation_count: Required[Annotated[int, PropertyInfo(alias="totalConversationCount")]]

    checks: Iterable[DocumentThemeCheck]

    issue_id: Annotated[str, PropertyInfo(alias="issueId")]

    member_calls: Annotated[Iterable[DocumentExecutiveSummaryKeyFindingCall], PropertyInfo(alias="memberCalls")]

    missed_by_metrics: Annotated[SequenceNotStr[str], PropertyInfo(alias="missedByMetrics")]

    not_an_issue: Annotated[bool, PropertyInfo(alias="notAnIssue")]

    review_finding_id: Annotated[str, PropertyInfo(alias="reviewFindingId")]

    seen_once: Annotated[bool, PropertyInfo(alias="seenOnce")]

    source: Literal["CHECK", "REVIEW"]

    supported_by_transcript: Annotated[bool, PropertyInfo(alias="supportedByTranscript")]


class DocumentVolumeEnding(TypedDict, total=False):
    count: Required[int]

    label: Required[str]

    share_pct: Required[Annotated[float, PropertyInfo(alias="sharePct")]]

    value: Required[str]


class DocumentVolume(TypedDict, total=False):
    conversation_count: Required[Annotated[int, PropertyInfo(alias="conversationCount")]]

    delta_pct: Required[Annotated[Optional[float], PropertyInfo(alias="deltaPct")]]

    endings: Required[Iterable[DocumentVolumeEnding]]

    previous_conversation_count: Required[Annotated[Optional[int], PropertyInfo(alias="previousConversationCount")]]

    series: Required[Iterable[DocumentTargetSery]]


class Document(TypedDict, total=False):
    agents: Required[Iterable[DocumentAgent]]

    appendix: Required[DocumentAppendix]

    charts: Required[Iterable[DocumentChart]]

    checks: Required[Iterable[DocumentCheck]]

    evidence: Required[DocumentEvidence]

    executive_summary: Required[Annotated[DocumentExecutiveSummary, PropertyInfo(alias="executiveSummary")]]

    generated_at_iso: Required[Annotated[str, PropertyInfo(alias="generatedAtIso")]]

    headline: Required[DocumentHeadline]

    live_report_id: Required[Annotated[Optional[str], PropertyInfo(alias="liveReportId")]]

    model: Required[str]

    recommendations: Required[Iterable[DocumentRecommendation]]

    targets: Required[Iterable[DocumentTarget]]

    themes: Required[Iterable[DocumentTheme]]

    version: Required[Literal[1]]

    volume: Required[DocumentVolume]


class SuggestedMetric(TypedDict, total=False):
    description: Required[str]
    """
    What the metric measures. For CREATE_METRIC this is the rule the agent is held
    to: use it as the instructions of a new custom metric.
    """

    kind: Required[Literal["ADD_METRIC", "CREATE_METRIC"]]
    """
    ADD_METRIC: a metric the project already has measures this and does not score
    these calls. CREATE_METRIC: a yes/no metric drafted for it.
    """

    metric_definition_id: Required[Annotated[Optional[str], PropertyInfo(alias="metricDefinitionId")]]
    """
    The metric to add to a metric policy. Null for a drafted metric that has not
    been created.
    """

    metric_policy_id: Required[Annotated[Optional[str], PropertyInfo(alias="metricPolicyId")]]
    """The metric policy it was added to once APPLIED, else null."""

    name: Required[str]

    review_finding_id: Required[Annotated[str, PropertyInfo(alias="reviewFindingId")]]
    """The theme it is for: the `reviewFindingId` of one of `document.themes`."""

    status: Required[Literal["PROPOSED", "APPLIED", "DISMISSED"]]
    """
    PROPOSED until it is added to a metric policy, then APPLIED. Nothing is scored
    or billed before that.
    """


class LiveReportDocumentDetailParam(TypedDict, total=False):
    id: Required[str]

    announced_at: Required[Annotated[Optional[str], PropertyInfo(alias="announcedAt")]]

    cadence: Required[Optional[Literal["DAILY", "WEEKLY", "MONTHLY"]]]

    completed_at: Required[Annotated[Optional[str], PropertyInfo(alias="completedAt")]]

    created_at: Required[Annotated[str, PropertyInfo(alias="createdAt")]]

    definition: Required[Definition]

    document: Required[Optional[Document]]

    error_message: Required[Annotated[Optional[str], PropertyInfo(alias="errorMessage")]]

    live_report_id: Required[Annotated[Optional[str], PropertyInfo(alias="liveReportId")]]

    period_end: Required[Annotated[str, PropertyInfo(alias="periodEnd")]]

    period_start: Required[Annotated[str, PropertyInfo(alias="periodStart")]]

    project_id: Required[Annotated[str, PropertyInfo(alias="projectId")]]

    status: Required[Literal["PENDING", "GENERATING", "READY", "FAILED"]]

    suggested_metrics: Required[Annotated[Iterable[SuggestedMetric], PropertyInfo(alias="suggestedMetrics")]]
    """
    Metrics that would catch this report's themes on later calls. Suggested on daily
    reports only. Dismissed ones are left out.
    """

    suggested_metrics_pending: Required[Annotated[bool, PropertyInfo(alias="suggestedMetricsPending")]]
    """
    True while `suggestedMetrics` are still being worked out, which goes on for a
    few minutes after the report is ready.
    """

    timezone: Required[str]

    trigger: Required[Literal["SCHEDULED", "MANUAL", "FIRST_CALLS"]]

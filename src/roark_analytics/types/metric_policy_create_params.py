# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "MetricPolicyCreateParams",
    "Condition",
    "ConditionCondition",
    "Metric",
    "MetricSetting",
    "MetricSettingPronunciation",
]


class MetricSettingPronunciation(TypedDict, total=False):
    list_id: Required[Annotated[str, PropertyInfo(alias="listId")]]
    """
    The pronunciation list to score the agent against: one of yours, or one of
    Roark's.
    """

    strictness: Required[Literal["STRICT", "NORMAL", "LENIENT"]]
    """
    How close the spoken pronunciation has to be to one of the list's
    pronunciations: STRICT, NORMAL (the default) or LENIENT.
    """


class MetricSetting(TypedDict, total=False):
    """
    The metric's per-collector setting. A metric takes at most one field, and which
    one depends on the metric: verifiedProperties for Property Verification,
    excludedPhrases for voice consistency, voicemailScript for voicemail,
    screeningBrief for call screening, toolDefinitionIds for tool invocation,
    knowledgeBaseDocumentIds for knowledge grounding, pronunciation for
    pronunciation metrics (required for them). A field the metric doesn't take is
    rejected with a 400.
    """

    excluded_phrases: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludedPhrases")]
    """
    Voice consistency metrics: phrases whose agent lines are not judged, such as a
    recorded prompt in a different voice.
    """

    knowledge_base_document_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="knowledgeBaseDocumentIds")]
    """
    Knowledge grounding metrics: the knowledge base documents to ground against, in
    priority order. Empty or omitted uses every knowledge base in the project.
    """

    pronunciation: MetricSettingPronunciation

    screening_brief: Annotated[str, PropertyInfo(alias="screeningBrief")]
    """
    Call screening metrics: what the agent should say when a screener asks who is
    calling and why.
    """

    tool_definition_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="toolDefinitionIds")]
    """
    Tool invocation metrics: the tool definitions to score. Required, with at least
    one tool, for Tool Invocation Correct, Order Correct, Parameters Correct and
    Result Correct, which score only the tools listed (a tool added to the agent
    later is not scored until it is listed). Tool Invocation Count and Tool
    Hallucination score every tool call when it is empty or omitted.
    """

    verified_properties: Annotated[SequenceNotStr[str], PropertyInfo(alias="verifiedProperties")]
    """
    Property Verification metrics: the conversation properties to check against the
    transcript. Empty or omitted checks every custom property.
    """

    voicemail_script: Annotated[str, PropertyInfo(alias="voicemailScript")]
    """Voicemail metrics: the message the agent is expected to leave on voicemail."""


class Metric(TypedDict, total=False):
    id: Required[str]
    """The metric definition to collect"""

    settings: Optional[MetricSetting]
    """
    Optional. Omit, or send null, to collect the metric with its default (every
    property, every tool, no excluded phrases). Null is what a read returns for a
    metric on its default, so a fetched metrics list can be sent back as is.
    """


class ConditionCondition(TypedDict, total=False):
    condition_key: Required[Annotated[str, PropertyInfo(alias="conditionKey")]]
    """
    Key to match against. For AGENT: the agent ID. For CALL_SOURCE: the source name.
    For CALL_PROPERTY: the property key. For CALL_DIRECTION: INBOUND or OUTBOUND.
    For CALL_ENDED_STATUS: the ended status, such as CUSTOMER_ENDED_CALL or
    VOICE_MAIL_REACHED. Not used for CALL_DURATION (send an empty string).
    """

    condition_type: Required[
        Annotated[
            Literal[
                "AGENT",
                "CALL_SOURCE",
                "CALL_PROPERTY",
                "INTEGRATION",
                "CALL_DURATION",
                "CALL_DIRECTION",
                "CALL_ENDED_STATUS",
            ],
            PropertyInfo(alias="conditionType"),
        ]
    ]
    """
    Type of condition: AGENT (match by agent ID), CALL_SOURCE (match by source e.g.
    VAPI, RETELL), CALL_PROPERTY (match by call property key/value), INTEGRATION
    (match by integration ID), CALL_DURATION (match by how long the call lasted),
    CALL_DIRECTION (match INBOUND or OUTBOUND calls), CALL_ENDED_STATUS (match by
    how the call ended). CALL_DURATION, CALL_DIRECTION and CALL_ENDED_STATUS apply
    to call policies only.
    """

    condition_operator: Annotated[
        Optional[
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
        ],
        PropertyInfo(alias="conditionOperator"),
    ]
    """
    Comparison operator. Required for CALL_PROPERTY and CALL_DURATION conditions.
    CALL_DURATION takes GREATER_THAN, LESS_THAN, GREATER_THAN_OR_EQUALS or
    LESS_THAN_OR_EQUALS.
    """

    condition_value: Annotated[Optional[str], PropertyInfo(alias="conditionValue")]
    """
    Value to compare against. Required for CALL_PROPERTY and CALL_DURATION
    conditions. For CALL_DURATION, the call length in milliseconds, such as "120000"
    for 2 minutes.
    """


class Condition(TypedDict, total=False):
    conditions: Required[Iterable[ConditionCondition]]


class MetricPolicyCreateParams(TypedDict, total=False):
    metrics: Required[Iterable[Metric]]
    """
    Metric definitions to collect when this policy matches, each with an optional
    setting
    """

    modality: Required[Literal["voice", "chat", "call"]]
    """
    Modality this policy targets: `voice` or `chat` (`call` is still accepted for
    `voice`). A policy fires for exactly one modality and can only reference metrics
    that support that modality.
    """

    name: Required[str]
    """Name of the metric policy"""

    conditions: Iterable[Condition]
    """Condition groups. Omit to match all calls."""

    status: Literal["ACTIVE", "INACTIVE"]
    """Status of the policy (default: ACTIVE)"""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "MetricPolicyListResponse",
    "Data",
    "DataCondition",
    "DataConditionCondition",
    "DataMetric",
    "DataMetricSetting",
    "DataMetricSettingPronunciation",
    "Pagination",
]


class DataConditionCondition(BaseModel):
    condition_key: str = FieldInfo(alias="conditionKey")
    """
    Key to match against. For AGENT: the agent ID. For CALL_SOURCE: the source name.
    For CALL_PROPERTY: the property key. For CALL_DIRECTION: INBOUND or OUTBOUND.
    For CALL_ENDED_STATUS: the ended status, such as CUSTOMER_ENDED_CALL or
    VOICE_MAIL_REACHED. Not used for CALL_DURATION (send an empty string).
    """

    condition_operator: Optional[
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
    ] = FieldInfo(alias="conditionOperator")
    """
    Comparison operator. Required for CALL_PROPERTY and CALL_DURATION conditions.
    CALL_DURATION takes GREATER_THAN, LESS_THAN, GREATER_THAN_OR_EQUALS or
    LESS_THAN_OR_EQUALS.
    """

    condition_type: Literal[
        "AGENT", "CALL_SOURCE", "CALL_PROPERTY", "INTEGRATION", "CALL_DURATION", "CALL_DIRECTION", "CALL_ENDED_STATUS"
    ] = FieldInfo(alias="conditionType")
    """
    Type of condition: AGENT (match by agent ID), CALL_SOURCE (match by source e.g.
    VAPI, RETELL), CALL_PROPERTY (match by call property key/value), INTEGRATION
    (match by integration ID), CALL_DURATION (match by how long the call lasted),
    CALL_DIRECTION (match INBOUND or OUTBOUND calls), CALL_ENDED_STATUS (match by
    how the call ended). CALL_DURATION, CALL_DIRECTION and CALL_ENDED_STATUS apply
    to call policies only.
    """

    condition_value: Optional[str] = FieldInfo(alias="conditionValue")
    """
    Value to compare against. Required for CALL_PROPERTY and CALL_DURATION
    conditions. For CALL_DURATION, the call length in milliseconds, such as "120000"
    for 2 minutes.
    """


class DataCondition(BaseModel):
    conditions: List[DataConditionCondition]


class DataMetricSettingPronunciation(BaseModel):
    list_id: str = FieldInfo(alias="listId")
    """
    The pronunciation list to score the agent against: one of yours, or one of
    Roark's.
    """

    strictness: Literal["STRICT", "NORMAL", "LENIENT"]
    """
    How close the spoken pronunciation has to be to one of the list's
    pronunciations: STRICT, NORMAL (the default) or LENIENT.
    """


class DataMetricSetting(BaseModel):
    """
    The metric's per-collector setting. A metric takes at most one field, and which
    one depends on the metric: verifiedProperties for Property Verification,
    excludedPhrases for voice consistency, voicemailScript for voicemail,
    screeningBrief for call screening, toolDefinitionIds for tool invocation,
    knowledgeBaseDocumentIds for knowledge grounding, pronunciation for
    pronunciation metrics (required for them). A field the metric doesn't take is
    rejected with a 400.
    """

    excluded_phrases: Optional[List[str]] = FieldInfo(alias="excludedPhrases", default=None)
    """
    Voice consistency metrics: phrases whose agent lines are not judged, such as a
    recorded prompt in a different voice.
    """

    knowledge_base_document_ids: Optional[List[str]] = FieldInfo(alias="knowledgeBaseDocumentIds", default=None)
    """
    Knowledge grounding metrics: the knowledge base documents to ground against, in
    priority order. Empty or omitted uses every knowledge base in the project.
    """

    pronunciation: Optional[DataMetricSettingPronunciation] = None

    screening_brief: Optional[str] = FieldInfo(alias="screeningBrief", default=None)
    """
    Call screening metrics: what the agent should say when a screener asks who is
    calling and why.
    """

    tool_definition_ids: Optional[List[str]] = FieldInfo(alias="toolDefinitionIds", default=None)
    """
    Tool invocation metrics: the tool definitions to score. Required, with at least
    one tool, for Tool Invocation Correct, Order Correct, Parameters Correct and
    Result Correct, which score only the tools listed (a tool added to the agent
    later is not scored until it is listed). Tool Invocation Count and Tool
    Hallucination score every tool call when it is empty or omitted.
    """

    verified_properties: Optional[List[str]] = FieldInfo(alias="verifiedProperties", default=None)
    """
    Property Verification metrics: the conversation properties to check against the
    transcript. Empty or omitted checks every custom property.
    """

    voicemail_script: Optional[str] = FieldInfo(alias="voicemailScript", default=None)
    """Voicemail metrics: the message the agent is expected to leave on voicemail."""


class DataMetric(BaseModel):
    id: str

    excluded_agent_ids: List[str] = FieldInfo(alias="excludedAgentIds")
    """
    Agents this policy does not collect the metric on, though its conditions match
    them. Set when the metric is turned off for one agent on its page. An update
    that does not change the policy's metrics keeps them.
    """

    settings: Optional[DataMetricSetting]
    """The metric's per-collector setting, or null when it runs with its default"""


class Data(BaseModel):
    """A metric policy defining when metrics should be collected"""

    id: str
    """Unique identifier of the metric policy"""

    conditions: Optional[List[DataCondition]]
    """Condition groups for this policy. Null means the policy matches all calls."""

    created_at: str = FieldInfo(alias="createdAt")
    """When the policy was created"""

    for_agent_id: Optional[str] = FieldInfo(alias="forAgentId")
    """
    The agent this policy was made for on the agent's page, where turning a metric
    on adds it. Null for every other policy.
    """

    metrics: List[DataMetric]
    """Metric definitions associated with this policy"""

    name: str
    """Name of the metric policy"""

    status: Literal["ACTIVE", "INACTIVE"]
    """Status of the metric policy (ACTIVE or INACTIVE)"""

    type: Literal["SYSTEM", "USER"]
    """Type of the metric policy (SYSTEM or USER)"""

    updated_at: str = FieldInfo(alias="updatedAt")
    """When the policy was last updated"""


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class MetricPolicyListResponse(BaseModel):
    """Paginated list of metric policies"""

    data: List[Data]

    pagination: Pagination

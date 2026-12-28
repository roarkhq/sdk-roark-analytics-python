# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["MetricUpdateDefinitionParams", "ClassificationOption", "HTTPRequest", "ScaleLabel", "Source"]


class ClassificationOption(TypedDict, total=False):
    """Option for classification metrics."""

    description: Required[str]

    display_order: Required[Annotated[int, PropertyInfo(alias="displayOrder")]]

    label: Required[str]


class HTTPRequest(TypedDict, total=False):
    url: Required[str]
    """
    Public http(s) URL. May contain {{path}} placeholders into the request payload,
    which are URL-encoded.
    """

    body: Optional[str]
    """
    A JSON template with {{path}} placeholders into the request payload, such as
    {"cardId": "{{call.properties.cardId}}"}. Omit or pass null to send the default
    payload.
    """

    headers: Dict[str, str]
    """
    Request headers, for example your own Authorization header. Values may contain
    placeholders.
    """

    max_attempts: Annotated[Optional[int], PropertyInfo(alias="maxAttempts")]
    """
    How many times to send the request before recording an error: once, plus retries
    after a timeout, a connection failure or an HTTP 5xx. At most 5. Omit or pass
    null for 3.
    """

    method: Literal["GET", "POST"]
    """GET or POST (default POST). A GET request has no body."""

    timeout_ms: Annotated[Optional[int], PropertyInfo(alias="timeoutMs")]
    """
    How long to wait for each attempt, in milliseconds. At most 300000. Omit or pass
    null for 30000.
    """


class ScaleLabel(TypedDict, total=False):
    display_order: Required[Annotated[int, PropertyInfo(alias="displayOrder")]]
    """Display order of this label"""

    label: Required[str]
    """Label for this range"""

    range_max: Required[Annotated[float, PropertyInfo(alias="rangeMax")]]
    """Maximum value for this label range"""

    range_min: Required[Annotated[float, PropertyInfo(alias="rangeMin")]]
    """Minimum value for this label range"""

    color_hex: Annotated[str, PropertyInfo(alias="colorHex")]
    """Hex color code for this label (e.g. "#FF0000")"""

    description: str
    """Description of what this range means"""


class Source(TypedDict, total=False):
    source_metric_definition_id: Required[Annotated[str, PropertyInfo(alias="sourceMetricDefinitionId")]]
    """ID of a metric referenced in the formula"""

    source_variant_id: Annotated[str, PropertyInfo(alias="sourceVariantId")]
    """Variant of the source metric to use"""


class MetricUpdateDefinitionParams(TypedDict, total=False):
    analysis_package_id: Annotated[object, PropertyInfo(alias="analysisPackageId")]

    applicability_condition: Annotated[Optional[str], PropertyInfo(alias="applicabilityCondition")]
    """
    When this metric applies, in plain words (for example "the caller asks to stop
    being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
    meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
    verdict, and checks on it count only the conversations it applies to. Null or
    empty: it applies to every conversation. Send null or an empty string to remove
    it.
    """

    boolean_false_label: Annotated[str, PropertyInfo(alias="booleanFalseLabel")]
    """New label for the false case (BOOLEAN output only)"""

    boolean_true_label: Annotated[str, PropertyInfo(alias="booleanTrueLabel")]
    """New label for the true case (BOOLEAN output only)"""

    calc_type: Annotated[object, PropertyInfo(alias="calcType")]

    change_reason: Annotated[str, PropertyInfo(alias="changeReason")]
    """Optional free-text audit note recorded on the new version."""

    classification_options: Annotated[Iterable[ClassificationOption], PropertyInfo(alias="classificationOptions")]
    """Replacement set of classification options (CLASSIFICATION output only)"""

    formula: str
    """
    New formula expression (FORMULA only). Pass `sources` alongside if the
    referenced metrics change.
    """

    grades_short_calls: Annotated[bool, PropertyInfo(alias="gradesShortCalls")]
    """
    Score this metric on a simulated call with fewer than 4 transcript lines or
    where your agent never spoke (custom metrics only, not ones that judge the
    audio). Such calls skip every other metric. Default false.
    """

    http_request: Annotated[HTTPRequest, PropertyInfo(alias="httpRequest")]
    """
    Replacement request (HTTP_REQUEST only). Send the whole request; omitted headers
    are removed.
    """

    llm_prompt: Annotated[str, PropertyInfo(alias="llmPrompt")]
    """
    New LLM prompt (only for LLM_JUDGE metrics whose prompt is editable). A custom
    metric prompt must include a transcript variable such as `{{transcript}}` and
    `{{world_context}}`, which gives the judge the current date and time when it
    grades.
    """

    max_classifications: Annotated[int, PropertyInfo(alias="maxClassifications")]
    """New maximum number of classifications (CLASSIFICATION output only)"""

    metric_id: Annotated[object, PropertyInfo(alias="metricId")]

    name: str
    """New name (only for metrics whose name is editable)"""

    opens_issues: Annotated[bool, PropertyInfo(alias="opensIssues")]
    """
    Whether a live call that fails this threshold opens or joins an issue in this
    project even when no alert watches it (THRESHOLD only). Applies to this project
    alone, so Roark’s own thresholds take it too. Omit to leave it unchanged.
    """

    operator: Literal[
        "GREATER_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN", "LESS_THAN_OR_EQUALS", "EQUALS", "NOT_EQUALS"
    ]
    """
    New comparison (THRESHOLD only). Changes the threshold everywhere it is used:
    every collector, run plan, flow and alert on it grades against the new rule from
    now on. Values already recorded stay as they are. A threshold name that was
    generated from its rule is rewritten; a name you gave it is kept. Refused with
    403 for a Roark threshold or one managed in config as code, and 409 when another
    threshold in the project already has the new rule.
    """

    organization_id: Annotated[object, PropertyInfo(alias="organizationId")]

    output_type: Annotated[object, PropertyInfo(alias="outputType")]

    participant_role: Annotated[object, PropertyInfo(alias="participantRole")]

    project_id: Annotated[object, PropertyInfo(alias="projectId")]

    scale_labels: Annotated[Iterable[ScaleLabel], PropertyInfo(alias="scaleLabels")]
    """Replacement set of scale-range labels (SCALE output only)"""

    scale_max: Annotated[int, PropertyInfo(alias="scaleMax")]
    """New scale maximum (SCALE output only)"""

    scale_min: Annotated[int, PropertyInfo(alias="scaleMin")]
    """New scale minimum (SCALE output only)"""

    scope: object

    slug: object

    source: object

    sources: Iterable[Source]
    """
    Replacement formula sources, required when `formula` changes the referenced
    metrics (FORMULA only).
    """

    supported_contexts: Annotated[List[Literal["CALL", "SEGMENT", "TURN"]], PropertyInfo(alias="supportedContexts")]
    """
    Replacement set of supported contexts. Omit to leave unchanged. Scope and
    participantRole cannot change after create, so moving to SEGMENT or TURN grading
    only works on a PER_PARTICIPANT metric (see create).
    """

    supports_multiple_variants: Annotated[object, PropertyInfo(alias="supportsMultipleVariants")]

    threshold_value: Annotated[str, PropertyInfo(alias="thresholdValue")]
    """
    New limit (THRESHOLD only), in the source metric's storage unit, as in
    `threshold.thresholdValue`. Omit `operator` to keep the current comparison.
    """

    tool_definition_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="toolDefinitionIds")]
    """
    Replacement set of scoped tool-definition ids (only for metrics whose tool
    scoping is editable)
    """

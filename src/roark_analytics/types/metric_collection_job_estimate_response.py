# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["MetricCollectionJobEstimateResponse", "Data"]


class Data(BaseModel):
    """
    What a metric collection job would grade and cost, worked out without creating
    it
    """

    billed_metric_count: int = FieldInfo(alias="billedMetricCount")
    """How many of them are billed. Thresholds and free metrics are not."""

    conversation_count: int = FieldInfo(alias="conversationCount")
    """Calls or chats the job would grade"""

    conversation_minutes: float = FieldInfo(alias="conversationMinutes")
    """Their total length in minutes, as metrics are priced per minute"""

    estimated_cost_micros: int = FieldInfo(alias="estimatedCostMicros")
    """
    What the job would cost, in millionths of a US dollar: the same figure its
    credit hold uses. 0 when nothing in it is billed.
    """

    metric_count: int = FieldInfo(alias="metricCount")
    """
    Metrics the job would run, including the source metrics of thresholds it
    measures again
    """


class MetricCollectionJobEstimateResponse(BaseModel):
    data: Data
    """
    What a metric collection job would grade and cost, worked out without creating
    it
    """

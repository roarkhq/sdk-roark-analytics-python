# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AutoimproveJobCreateParams"]


class AutoimproveJobCreateParams(TypedDict, total=False):
    agent_id: Required[Annotated[str, PropertyInfo(alias="agentId")]]
    """The production agent to improve. It is never modified until you promote."""

    customer_integration_id: Annotated[str, PropertyInfo(alias="customerIntegrationId")]
    """
    The provider integration whose credentials Roark uses. Omit to use the project's
    active integration for the agent's provider. The integration must have agent
    config writes enabled. Not needed for an agent hosted on Roark.
    """

    issue_id: Annotated[str, PropertyInfo(alias="issueId")]
    """
    The issue this job fixes. It must be in this project, and its conversations must
    be with agentId. The job then counts as the issue's fix: Roark starts no
    automatic fix for it, and the issue links to the job.
    """

    max_iterations: Annotated[int, PropertyInfo(alias="maxIterations")]
    """Cap on decision turns. Defaults to 50."""

    max_sim_calls: Annotated[int, PropertyInfo(alias="maxSimCalls")]
    """Cap on simulated calls dialed. Defaults to 200."""

    objective_label: Annotated[str, PropertyInfo(alias="objectiveLabel")]
    """
    Human-readable label for the objective, shown everywhere the job appears.
    Required with objectiveMetricDefinitionId.
    """

    objective_metric_definition_id: Annotated[str, PropertyInfo(alias="objectiveMetricDefinitionId")]
    """
    The metric that defines success: a pass/fail metric, or a threshold variant of a
    scale metric (for example "PII Handling >= 4"). Roark measures the pass rate of
    this metric across simulated calls. Required unless issueId is set; with issueId
    and no metric, the job is started with the defaults of a one-click issue fix
    (the issue's check or one Roark writes from it, 90%, at most 50 simulated
    calls).
    """

    staging_agent_id: Annotated[str, PropertyInfo(alias="stagingAgentId")]
    """
    An existing agent to stage changes on instead of the default shadow clone. Must
    be a different agent from agentId, on the same provider. Does not apply to an
    agent hosted on Roark.
    """

    target_value: Annotated[float, PropertyInfo(alias="targetValue")]
    """
    The pass-rate percentage that counts as fixed. Defaults to 90, the only value an
    issue fix without objectiveMetricDefinitionId takes.
    """

    validation_run_plan_id: Annotated[str, PropertyInfo(alias="validationRunPlanId")]
    """
    An existing simulation run plan to validate with. Omit to let Roark author its
    own suite.
    """

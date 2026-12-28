# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["SimulationAutoOptimizationListParams"]


class SimulationAutoOptimizationListParams(TypedDict, total=False):
    after: str
    """The `nextCursor` of the previous page, for the page after it."""

    limit: int
    """How many to return, newest first. Default 10, max 25."""

    simulation_run_plan_job_id: Annotated[str, PropertyInfo(alias="simulationRunPlanJobId")]
    """
    Only the auto-optimization this run is a round of: one item at most, none when
    the run is an ordinary one.
    """

    status: Literal["RUNNING", "NEEDS_INPUT", "COMPLETED", "CANCELLED", "FAILED"]
    """Only those in this status. Applies with `simulationRunPlanJobId` too."""

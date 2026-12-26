# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["CallListParams", "Property"]


class Property(TypedDict, total=False):
    eq: str
    """
    Case-insensitive exact match. For agent_name and agent_id this matches any agent
    on the call. For any other name it matches the stored property value.
    """

    exists: bool
    """true: the property is set. false: the property is missing."""


class CallListParams(TypedDict, total=False):
    after: str
    """Cursor for pagination - use the nextCursor value from a previous response"""

    agent_id: Annotated[str, PropertyInfo(alias="agentId")]
    """
    Calls that include any of these agents. One id, or several separated by commas,
    at most 100. A call with more than one agent matches when any of them is listed.
    An id that is not an agent on a call in this project matches nothing. Combines
    with the other filters, including sortBy and sortDirection.
    """

    counted_in_results: Annotated[Literal["true", "false"], PropertyInfo(alias="countedInResults")]
    """
    true: only simulated calls their run's results count (not invalidated, for
    example because the agent never spoke). false: only the simulated calls the
    results leave out, each invalidated. Live calls, and calls removed from their
    run, match neither.
    """

    exclude_hidden_runs: Annotated[Literal["true", "false"], PropertyInfo(alias="excludeHiddenRuns")]
    """
    true: leave out calls from runs hidden from the runs list. Live calls stay in.
    false is the same as leaving it out.
    """

    interface_type: Annotated[str, PropertyInfo(alias="interfaceType")]
    """Calls that came through any of these: PHONE, WEB or DEVICE, comma-separated"""

    limit: int
    """Maximum number of calls to return (default: 20, max: 100)"""

    properties: Dict[str, Property]
    """
    Filter on properties, one entry per property name.
    properties[<name>][exists]=true keeps calls that have the property set (whatever
    the value), properties[<name>][exists]=false keeps calls missing it (never sent,
    sent as null, or removed). properties[<name>][eq]=<value> keeps calls whose
    value equals it, ignoring case. agent_name and agent_id are built in and read
    the agents linked to the call, not a stored snapshot: agent_name matches an
    agent name, agent_id matches an agent id (a UUID). A call with several agents
    matches when any of them does. A custom property the project has never stored
    matches no calls under eq. Names match the way properties are stored, so
    planTier and plan_tier are one property, and agentName is agent_name. At most 20
    properties. A name taken by a built-in call filter, such as status, is rejected
    with 400. One operator per property.
    """

    search_text: Annotated[str, PropertyInfo(alias="searchText")]
    """
    Search text to filter calls by title, summary, transcript, notes or call id. A
    phone number in any common format, such as (608) 813-8733 or +16088138733,
    matches the customer phone number on the call instead of the transcript. A
    search that takes too long returns 400 with code search_timeout: narrow the
    search text or add filters and try again.
    """

    simulation_run_plan_ids: Annotated[str, PropertyInfo(alias="simulationRunPlanIds")]
    """Calls from every run of any of these run plans, comma-separated, at most 100"""

    simulation_run_plan_job_id: Annotated[str, PropertyInfo(alias="simulationRunPlanJobId")]
    """
    Filter by simulation run plan job ID to get all calls from a specific simulation
    batch
    """

    simulation_run_plan_job_ids: Annotated[str, PropertyInfo(alias="simulationRunPlanJobIds")]
    """
    Calls from any of these simulation runs (run plan job ids), comma-separated, at
    most 100
    """

    sort_by: Annotated[
        Literal["createdAt", "startedAt", "endedAt", "duration", "title", "status"], PropertyInfo(alias="sortBy")
    ]
    """Field to sort by (default: createdAt)"""

    sort_direction: Annotated[Literal["asc", "desc"], PropertyInfo(alias="sortDirection")]
    """Sort direction (default: desc)"""

    status: Literal["RINGING", "IN_PROGRESS", "ENDED"]
    """Filter by call status"""

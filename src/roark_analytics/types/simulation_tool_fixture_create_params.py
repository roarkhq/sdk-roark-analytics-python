# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union
from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["SimulationToolFixtureCreateParams"]


class SimulationToolFixtureCreateParams(TypedDict, total=False):
    tool_name: Required[Annotated[str, PropertyInfo(alias="toolName")]]
    """The tool this fixture answers for."""

    argument_match: Annotated[Dict[str, Union[str, float, bool, None]], PropertyInfo(alias="argumentMatch")]
    """
    Answer only calls carrying these argument values. Part of the fixture identity:
    one tool can have a fixture per match, and the one naming the most arguments
    wins. Omit to answer any call.
    """

    customer_flow_variant_id: Annotated[str, PropertyInfo(alias="customerFlowVariantId")]
    """
    Pin the fixture to one flow variant (scenario). Omit for a project-wide fixture.
    A variant-pinned fixture beats the project-wide one.
    """

    description: str
    """Why this fixture exists."""

    enabled: bool
    """Defaults to true."""

    response: object
    """
    The exact JSON to return: on every call, or after `responses` is used up.
    Defaults to the last of `responses`. One of the two is required.
    """

    responses: List[object]
    """
    Answers for the fixture's 1st, 2nd, ... call within one simulation, in order, to
    test a retry or a changed state (no slot, then a slot). Calls answered this way
    are never treated as retries.
    """

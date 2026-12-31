# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["SimulationToolFixtureCreateParams"]


class SimulationToolFixtureCreateParams(TypedDict, total=False):
    tool_name: Required[Annotated[str, PropertyInfo(alias="toolName")]]
    """The tool this fixture answers for."""

    agent_id: Annotated[str, PropertyInfo(alias="agentId")]
    """
    Answer for a tool the device of this agent brings (see
    `/v1/agent/{agentId}/device-tool-list`). `toolName` is the name the device
    sends.
    """

    argument_match: Annotated[Dict[str, Union[str, float, bool, None]], PropertyInfo(alias="argumentMatch")]
    """
    Answer only calls carrying these argument values. Part of the fixture identity:
    one tool can have a fixture per match, and the one naming the most arguments
    wins. Omit to answer any call.
    """

    customer_flow_id: Annotated[str, PropertyInfo(alias="customerFlowId")]
    """
    Answer in every variant of one flow. An agent hosted on Roark never really calls
    a tool the flow has an answer for, whatever the tool does in other tests.
    """

    customer_flow_variant_id: Annotated[str, PropertyInfo(alias="customerFlowVariantId")]
    """
    Pin the fixture to one flow variant (scenario). Set at most one of
    `customerFlowVariantId`, `customerFlowId` and `agentId`; with none of them it
    answers in every test. The narrower one is tried first: variant, flow, agent,
    then the tool itself.
    """

    description: str
    """Why this fixture exists."""

    enabled: bool
    """Defaults to true."""

    message: str
    """Why the tool failed, as the agent is told. Only with the outcome FAILS."""

    outcome: Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"]
    """Defaults to ANSWERS."""

    response: object
    """
    The exact JSON to return: on every call, or after `responses` is used up.
    Defaults to the last of `responses`. One of the two is required, unless
    `outcome` is something other than ANSWERS: then neither is allowed.
    """

    responses: List[object]
    """
    Answers for the fixture's 1st, 2nd, ... call within one simulation, in order, to
    test a retry or a changed state (no slot, then a slot). Calls answered this way
    are never treated as retries.
    """

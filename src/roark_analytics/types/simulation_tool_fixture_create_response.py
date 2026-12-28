# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["SimulationToolFixtureCreateResponse", "Data"]


class Data(BaseModel):
    """
    A deterministic tool response for Roark test calls: where the scenario-aware
    model makes mocked tools plausible, a fixture makes one exact, so a simulation
    can force the branch under test. Never applies to real callers.
    """

    id: str

    argument_match: Dict[str, Union[str, float, bool, None]] = FieldInfo(alias="argumentMatch")
    """
    Argument values a tool call must carry, by argument name (a dotted path such as
    `address.postcode` reaches into nested objects). Values compare as text,
    ignoring case and spacing, so `4417` matches `"4417"`. Extra arguments never
    matter. Empty matches any call. At most 20 arguments and 1 KB as JSON.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """ISO 8601."""

    customer_flow_variant_id: Optional[str] = FieldInfo(alias="customerFlowVariantId")
    """The flow variant this fixture is pinned to. Null = project-wide."""

    description: Optional[str]
    """Why this fixture exists."""

    enabled: bool

    responses: Optional[List[object]]
    """
    Answers for the fixture's 1st, 2nd, ... call within one simulation, in order.
    Null when `response` answers every call.
    """

    tool_name: str = FieldInfo(alias="toolName")

    updated_at: str = FieldInfo(alias="updatedAt")
    """ISO 8601."""

    response: Optional[object] = None
    """
    The exact JSON the tool returns during Roark test calls: on every call, or after
    `responses` is used up.
    """


class SimulationToolFixtureCreateResponse(BaseModel):
    data: Data
    """
    A deterministic tool response for Roark test calls: where the scenario-aware
    model makes mocked tools plausible, a fixture makes one exact, so a simulation
    can force the branch under test. Never applies to real callers.
    """

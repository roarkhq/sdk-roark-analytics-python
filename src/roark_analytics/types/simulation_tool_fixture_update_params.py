# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import TypedDict

__all__ = ["SimulationToolFixtureUpdateParams"]


class SimulationToolFixtureUpdateParams(TypedDict, total=False):
    description: Optional[str]

    enabled: bool

    response: object

    responses: Optional[List[object]]
    """Answers in order; null removes them so `response` answers every call."""

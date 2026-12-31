# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, TypedDict

__all__ = ["SimulationToolFixtureUpdateParams"]


class SimulationToolFixtureUpdateParams(TypedDict, total=False):
    description: Optional[str]

    enabled: bool

    message: Optional[str]
    """Why the tool failed, as the agent is told. Only with the outcome FAILS."""

    outcome: Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"]
    """
    Anything other than ANSWERS removes the response and the answers in order. Going
    back to ANSWERS needs a `response` or `responses`.
    """

    response: object

    responses: Optional[List[object]]
    """Answers in order; null removes them so `response` answers every call."""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

__all__ = ["AutoimproveJobDismissParams"]


class AutoimproveJobDismissParams(TypedDict, total=False):
    note: Optional[str]
    """Why, in your own words. Up to 2000 characters."""

    reason: Optional[Literal["NOT_A_REAL_PROBLEM", "FIX_IS_WRONG", "WANTED_BEHAVIOUR", "OTHER"]]
    """
    Why you are turning the job down: NOT_A_REAL_PROBLEM, FIX_IS_WRONG,
    WANTED_BEHAVIOUR (the agent should keep doing this) or OTHER.
    """

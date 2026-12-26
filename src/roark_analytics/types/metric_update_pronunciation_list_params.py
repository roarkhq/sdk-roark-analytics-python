# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["MetricUpdatePronunciationListParams"]


class MetricUpdatePronunciationListParams(TypedDict, total=False):
    description: Optional[str]
    """New description. Omit to keep it, or send null to clear it."""

    name: str
    """New name. Omit to keep it."""

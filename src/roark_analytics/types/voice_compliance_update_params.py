# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["VoiceComplianceUpdateParams"]


class VoiceComplianceUpdateParams(TypedDict, total=False):
    jurisdictions: Required[Optional[SequenceNotStr[str]]]
    """
    Jurisdiction codes, such as US, US-CA, CA, EU, GB or AU. A state brings in its
    country. Null goes back to the default selection.
    """

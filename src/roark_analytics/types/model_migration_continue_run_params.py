# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ModelMigrationContinueRunParams"]


class ModelMigrationContinueRunParams(TypedDict, total=False):
    spend_cap_usd_micros: Annotated[float, PropertyInfo(alias="spendCapUsdMicros")]
    """
    The cap in millionths of a dollar: a whole number above zero and at most 10,000
    dollars. Needed unless `run.resultOnlyFrom` is set: a run that only writes its
    result makes no call and keeps its cap, and ignores one sent.
    """

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ModelMigrationUpdateSpendCapParams"]


class ModelMigrationUpdateSpendCapParams(TypedDict, total=False):
    spend_cap_usd_micros: Required[Annotated[float, PropertyInfo(alias="spendCapUsdMicros")]]
    """
    The cap in millionths of a dollar: a whole number above zero and at most 10,000
    dollars.
    """

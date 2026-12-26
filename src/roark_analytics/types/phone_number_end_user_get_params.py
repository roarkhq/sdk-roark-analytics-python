# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["PhoneNumberEndUserGetParams"]


class PhoneNumberEndUserGetParams(TypedDict, total=False):
    country: Required[Literal["MT"]]
    """ISO 3166-1 alpha-2 country whose numbers must name an end user. MT only."""

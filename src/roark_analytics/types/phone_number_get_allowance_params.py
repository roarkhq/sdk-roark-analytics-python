# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["PhoneNumberGetAllowanceParams"]


class PhoneNumberGetAllowanceParams(TypedDict, total=False):
    country: Literal["US", "CA", "MT"]
    """The country of the next number, which decides its price (default: US)"""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ModelMigrationReplaySetCreateParams"]


class ModelMigrationReplaySetCreateParams(TypedDict, total=False):
    byte_count: Required[Annotated[int, PropertyInfo(alias="byteCount")]]
    """
    The size of the file in bytes, at most 250 MB. The upload link takes exactly
    this many bytes.
    """

    name: Required[str]
    """What to call the set, such as the file name. Up to 200 characters."""

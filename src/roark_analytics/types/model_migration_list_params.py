# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["ModelMigrationListParams"]


class ModelMigrationListParams(TypedDict, total=False):
    after: str
    """
    The `nextCursor` of the previous page. A cursor whose migration has since been
    deleted gives an empty page: list again from the first page.
    """

    limit: int
    """How many migrations to return (default 20, at most 50)."""

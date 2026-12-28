# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["KnowledgeBaseUpdateParams"]


class KnowledgeBaseUpdateParams(TypedDict, total=False):
    content: str
    """
    New content, for TEXT, JSON and URL knowledge bases. A FILE knowledge base
    cannot be edited: create a new one. Agents keep the copy they were published
    with until they are published again.
    """

    description: Optional[str]
    """New description. Null clears it."""

    name: str
    """New name. Unique within the project."""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["KnowledgeBaseListParams"]


class KnowledgeBaseListParams(TypedDict, total=False):
    after: str

    limit: int

    search_text: Annotated[str, PropertyInfo(alias="searchText")]

    source_type: Annotated[Literal["TEXT", "FILE", "JSON", "URL"], PropertyInfo(alias="sourceType")]
    """
    How the knowledge base content was provided. TEXT/JSON are stored as-is; FILE
    was uploaded and its text content extracted (PDF → text); URL was scraped from a
    webpage into markdown.
    """

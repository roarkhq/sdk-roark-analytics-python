# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["KnowledgeBaseDeleteResponse", "Data"]


class Data(BaseModel):
    id: str
    """The deleted knowledge base."""

    deleted: Literal[True]


class KnowledgeBaseDeleteResponse(BaseModel):
    data: Data

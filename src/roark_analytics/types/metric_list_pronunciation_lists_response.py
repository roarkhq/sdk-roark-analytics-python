# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["MetricListPronunciationListsResponse", "Data", "Pagination"]


class Data(BaseModel):
    """
    A pronunciation list without its words: the words a pronunciation metric checks
    the agent says the way they should sound.
    """

    id: str
    """Pronunciation list ID"""

    config_managed: bool = FieldInfo(alias="configManaged")
    """
    Whether this list is managed by config as code. PUT and DELETE on a managed list
    return 409: change it in the config file that declares it.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """Creation timestamp in ISO 8601 format"""

    description: Optional[str]
    """Optional note on what the list covers"""

    entry_count: int = FieldInfo(alias="entryCount")
    """How many words the list has"""

    language: str
    """BCP 47 language tag. One language, and one accent, per list."""

    name: str
    """Name, unique in the organization"""

    source: Literal["SYSTEM", "CUSTOM"]
    """
    CUSTOM for your organization's own lists. SYSTEM for the read-only lists Roark
    provides.
    """

    updated_at: str = FieldInfo(alias="updatedAt")
    """Last update timestamp in ISO 8601 format"""


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class MetricListPronunciationListsResponse(BaseModel):
    """A page of your organization's pronunciation lists and Roark's, newest first"""

    data: List[Data]

    pagination: Pagination

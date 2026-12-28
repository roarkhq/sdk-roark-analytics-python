# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["MetricReplacePronunciationListEntriesResponse", "Data", "DataEntry", "DataEntryPronunciation"]


class DataEntryPronunciation(BaseModel):
    ipa: str


class DataEntry(BaseModel):
    pronunciations: List[DataEntryPronunciation]

    word: str
    """
    A word or a phrase as it is spelled in the transcript, such as a brand, a name
    or a place name like Coeur d'Alene. A phrase is checked as a whole. Matched
    without regard to case, and listed once per list.
    """


class Data(BaseModel):
    """
    A pronunciation list: the words a pronunciation metric checks the agent says the
    way they should sound. Lists belong to the organization, so every project in it
    can use them.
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

    entries: List[DataEntry]
    """
    The words, in display order, each with its accepted pronunciations in IPA (empty
    only for a word nothing could fill in)
    """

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


class MetricReplacePronunciationListEntriesResponse(BaseModel):
    data: Data
    """
    A pronunciation list: the words a pronunciation metric checks the agent says the
    way they should sound. Lists belong to the organization, so every project in it
    can use them.
    """

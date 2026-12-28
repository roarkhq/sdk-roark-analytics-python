# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

__all__ = ["MetricCreatePronunciationListParams", "Entry", "EntryPronunciation"]


class EntryPronunciation(TypedDict, total=False):
    ipa: Required[str]


class Entry(TypedDict, total=False):
    word: Required[str]
    """
    A word or a phrase as it is spelled in the transcript, such as a brand, a name
    or a place name like Coeur d'Alene. A phrase is checked as a whole. Matched
    without regard to case, and listed once per list.
    """

    pronunciations: Iterable[EntryPronunciation]
    """
    How the entry may sound: at most 5 pronunciations, each an object with its
    `ipa`, in the International Phonetic Alphabet, without slashes. List more than
    one when several pronunciations are acceptable: the agent passes if it matches
    any of them. For a phrase, give the IPA of every word with a single space
    between words. Omit it, or send an empty array, and Roark fills it in: with the
    pronunciations the entry already has in this list, or else with one suggestion
    made for the list language, which the response returns so you can check it.
    Sent, it replaces the entry's pronunciations. An entry is only scored once it
    has a pronunciation.
    """


class MetricCreatePronunciationListParams(TypedDict, total=False):
    language: Required[str]
    """
    BCP 47 language tag, such as en-US, en-GB or hi-IN. Fixed once the list exists:
    make a separate list per language or accent.
    """

    name: Required[str]
    """Name, unique in the organization"""

    description: Optional[str]
    """Optional note on what the list covers"""

    entries: Iterable[Entry]
    """
    The words and phrases to score, at most 500, in the order to show them. Each can
    be listed once (case does not matter).
    """

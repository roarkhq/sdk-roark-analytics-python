# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AutoimproveJobPullRequestParam"]


class AutoimproveJobPullRequestParam(TypedDict, total=False):
    base_branch: Required[Annotated[Optional[str], PropertyInfo(alias="baseBranch")]]

    can_try_again: Required[Annotated[bool, PropertyInfo(alias="canTryAgain")]]
    """
    Whether asking for it again makes sense: there is none now, and what stood in
    the way can have passed. When false, asking is refused.
    """

    closed_at: Required[Annotated[Optional[str], PropertyInfo(alias="closedAt")]]
    """In ISO 8601 format."""

    head_branch: Required[Annotated[Optional[str], PropertyInfo(alias="headBranch")]]

    merged_at: Required[Annotated[Optional[str], PropertyInfo(alias="mergedAt")]]
    """In ISO 8601 format."""

    number: Required[Optional[int]]

    opened_at: Required[Annotated[Optional[str], PropertyInfo(alias="openedAt")]]
    """In ISO 8601 format."""

    reason: Required[Optional[str]]
    """
    A code for why there is no pull request, or why Roark closed it.
    `configSource.pullRequests` of the agent uses the same codes. May get new
    values: for one you do not know, go by `reasonText`. Null while there is nothing
    to say.
    """

    reason_detail: Required[Annotated[Optional[str], PropertyInfo(alias="reasonDetail")]]
    """
    The file, the branch or the limit the reason is about. Null when it is about
    none.
    """

    reason_text: Required[Annotated[Optional[str], PropertyInfo(alias="reasonText")]]
    """
    The reason in words, to stand after "No pull request for this fix: ". Null
    without a reason.
    """

    repository: Required[Optional[str]]

    status: Required[Literal["QUEUED", "WAITING", "REFUSED", "OPEN", "MERGED", "CLOSED", "WITHDRAWN", "LOST"]]
    """
    QUEUED: Roark is about to open it, or tries again by itself. WAITING: something
    has to change first, see `reasonText`. REFUSED: there is none, see `reasonText`.
    OPEN and MERGED: as on GitHub. A merged one takes effect with the next apply of
    the config. With the reason `MERGED_NOT_LIVE`, an apply came after it and left
    the fix out. CLOSED: closed on GitHub without merging, and not by Roark. When a
    person closed it the fix is rejected. WITHDRAWN: Roark closed it. LOST: Roark
    lost access to the repository, so it may still be open on GitHub.
    """

    url: Required[Optional[str]]

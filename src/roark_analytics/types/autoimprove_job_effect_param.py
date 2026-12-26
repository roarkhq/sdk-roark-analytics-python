# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AutoimproveJobEffectParam"]


class AutoimproveJobEffectParam(TypedDict, total=False):
    before_failed: Required[Annotated[Optional[int], PropertyInfo(alias="beforeFailed")]]
    """
    Live calls and chats with the issue in the 30 days before the fix. Null when
    they cannot be read.
    """

    before_graded: Required[Annotated[Optional[int], PropertyInfo(alias="beforeGraded")]]
    """Live calls and chats checked in the same 30 days. Null when they cannot be read."""

    checked_at: Required[Annotated[Optional[str], PropertyInfo(alias="checkedAt")]]
    """When Roark last checked (ISO 8601)."""

    issue_closed_at: Required[Annotated[Optional[str], PropertyInfo(alias="issueClosedAt")]]
    """
    When the fix resolved its issue on going live (ISO 8601). Null when it did not:
    no issue, the issue was already resolved, or a newer fix speaks for it.
    """

    settled_at: Required[Annotated[Optional[str], PropertyInfo(alias="settledAt")]]
    """When the watch reached HELD, HELD_FEW_CALLS or CAME_BACK (ISO 8601)."""

    since_failed: Required[Annotated[int, PropertyInfo(alias="sinceFailed")]]
    """Live calls and chats with the issue since the fix."""

    since_graded: Required[Annotated[int, PropertyInfo(alias="sinceGraded")]]
    """Live calls and chats checked since the fix."""

    started_at: Required[Annotated[str, PropertyInfo(alias="startedAt")]]
    """When the watch started: when the fix went live (ISO 8601)."""

    state: Required[Literal["WATCHING", "HELD", "HELD_FEW_CALLS", "CAME_BACK"]]
    """
    The issue is resolved when the fix goes live (FIX_APPLIED). WATCHING: still
    checking live calls and chats. HELD: the issue stopped where at least 5 repeats
    were expected, or fell by 90 percent, after at least 24 hours live; the fix is
    confirmed on the issue (FIX_HELD). HELD_FEW_CALLS: too few conversations to tell
    after 30 days, but nothing repeated and the saved test passes; the fix is
    confirmed on the issue (FIX_HELD). CAME_BACK: the issue repeated or reopened
    within 30 days; the issue was reopened as a regression. When the fix is rolled
    back, or a version without it goes live, the watch stops where it was and the
    issue the fix resolved stays resolved, unless the rollback asked to reopen it; a
    resolved issue reopens as a regression if the problem comes back.
    """

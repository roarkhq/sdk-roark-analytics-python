# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AutoimproveJobRollbackParams"]


class AutoimproveJobRollbackParams(TypedDict, total=False):
    reopen_issue: Annotated[bool, PropertyInfo(alias="reopenIssue")]
    """
    Also reopen the issue the job resolved, in the same step. The issue is reopened,
    not counted as a regression, and Roark does not start another job for it by
    itself: start the next one yourself. Ignored when the job's issue is not
    resolved by this job (already open, resolved another way, or none). Defaults to
    false.
    """

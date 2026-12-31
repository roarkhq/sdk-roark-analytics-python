# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel
from .autoimprove_job_pull_request import AutoimproveJobPullRequest

__all__ = ["AutoimproveJobCreatePullRequestResponse"]


class AutoimproveJobCreatePullRequestResponse(BaseModel):
    data: AutoimproveJobPullRequest

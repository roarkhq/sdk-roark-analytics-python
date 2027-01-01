# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["ConfigApplyResponse", "Data", "DataChange", "DataKeptSource", "DataSummary"]


class DataChange(BaseModel):
    config_key: str = FieldInfo(alias="configKey")

    kind: Literal[
        "agent",
        "persona",
        "httpRequestDefinition",
        "flow",
        "collector",
        "metric",
        "simulationPlan",
        "simulationGroup",
        "alert",
        "tool",
        "dashboard",
        "liveReport",
        "pronunciationList",
        "knowledgeBase",
        "project",
        "member",
    ]

    name: str

    op: Literal["create", "update", "delete", "noop"]

    status: Literal["applied", "skipped", "failed"]

    id: Optional[str] = None

    detail: Optional[str] = None

    error: Optional[str] = None

    project: Optional[str] = None

    signing_secret: Optional[str] = FieldInfo(alias="signingSecret", default=None)


class DataSummary(BaseModel):
    create: int

    delete: int

    failed: int

    noop: int

    update: int


class DataKeptSource(BaseModel):
    branch: Optional[str]
    """Null when no apply named it"""

    repository: str


class Data(BaseModel):
    changes: List[DataChange]

    summary: DataSummary

    kept_sources: Optional[List[DataKeptSource]] = FieldInfo(alias="keptSources", default=None)
    """
    Set when the apply changed nothing and ran from another repository or branch
    than the one Roark has for its agents: the ones Roark keeps
    """


class ConfigApplyResponse(BaseModel):
    data: Data

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["CustomerFlowListParams"]


class CustomerFlowListParams(TypedDict, total=False):
    after: str

    agent_id: Annotated[str, PropertyInfo(alias="agentId")]

    folder_id: Annotated[str, PropertyInfo(alias="folderId")]

    include_subfolders: Annotated[Literal["true", "false"], PropertyInfo(alias="includeSubfolders")]

    include_system: Annotated[Literal["true", "false"], PropertyInfo(alias="includeSystem")]

    limit: int

    search_text: Annotated[str, PropertyInfo(alias="searchText")]

    type: Literal["SCRIPTED", "IMPROV", "VOICEMAIL"]

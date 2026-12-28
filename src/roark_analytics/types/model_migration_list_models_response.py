# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["ModelMigrationListModelsResponse", "Data", "DataModel", "DataModelReasoningEffort"]


class DataModelReasoningEffort(BaseModel):
    needs_responses_api: bool = FieldInfo(alias="needsResponsesApi")

    reasoning_effort: str = FieldInfo(alias="reasoningEffort")


class DataModel(BaseModel):
    api_families: List[Literal["CHAT_COMPLETIONS", "RESPONSES"]] = FieldInfo(alias="apiFamilies")

    blocked_reason: Optional[Literal["NO_PRICE", "NO_ACCESS"]] = FieldInfo(alias="blockedReason")

    can_be_current: bool = FieldInfo(alias="canBeCurrent")

    can_be_tested: bool = FieldInfo(alias="canBeTested")

    chat_completions_tools: Literal["ANY", "ONLY_WITHOUT_REASONING", "NONE"] = FieldInfo(alias="chatCompletionsTools")

    default_reasoning_effort: Optional[str] = FieldInfo(alias="defaultReasoningEffort")

    deprecated: bool

    model: str

    name: str

    reasoning_efforts: List[DataModelReasoningEffort] = FieldInfo(alias="reasoningEfforts")


class Data(BaseModel):
    """
    The models a migration can be started with. `canBeCurrent`: can be named as the
    model in use. `canBeTested`: can be a candidate. A model with either false is
    listed with its `blockedReason`. A reasoning effort with `needsResponsesApi` can
    only be asked for on the Responses API. A model whose `chatCompletionsTools` is
    `ONLY_WITHOUT_REASONING` calls tools on Chat Completions only at reasoning
    effort `none`, so a setting of it that reasons needs the Responses API when the
    file's requests have tools.
    """

    max_setting_count: int = FieldInfo(alias="maxSettingCount")

    models: List[DataModel]


class ModelMigrationListModelsResponse(BaseModel):
    data: Data
    """
    The models a migration can be started with. `canBeCurrent`: can be named as the
    model in use. `canBeTested`: can be a candidate. A model with either false is
    listed with its `blockedReason`. A reasoning effort with `needsResponsesApi` can
    only be asked for on the Responses API. A model whose `chatCompletionsTools` is
    `ONLY_WITHOUT_REASONING` calls tools on Chat Completions only at reasoning
    effort `none`, so a setting of it that reasons needs the Responses API when the
    file's requests have tools.
    """

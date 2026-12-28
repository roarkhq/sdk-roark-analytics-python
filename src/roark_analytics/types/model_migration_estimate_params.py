# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ModelMigrationEstimateParams", "Candidate", "NamedModel", "PlatformAnswer"]


class Candidate(TypedDict, total=False):
    """
    One setting to compare with the model in use: a model and, where it takes one, a
    reasoning effort. The API family is chosen by Roark.
    """

    model: Required[str]
    """The provider's name for the model, as `GET /v1/model-migration/models` lists it."""

    helper_reasoning_effort: Annotated[Optional[str], PropertyInfo(alias="helperReasoningEffort")]
    """
    The effort for router, guard, signal and filler prompts, from the same
    `reasoningEfforts`. Only where effort can be set for each prompt on its own
    (`platformAnswers.reasoningEffortPerPrompt` is `YES`). Left out: the same as
    `reasoningEffort`.
    """

    reasoning_effort: Annotated[Optional[str], PropertyInfo(alias="reasoningEffort")]
    """
    As the provider spells it, such as `low`, from the model's `reasoningEfforts`.
    Left out: the model's own default, or none for a model that takes none.
    """


class PlatformAnswer(TypedDict, total=False):
    """
    What you know about the platform your agents run on. NOT_KNOWN is an answer: a
    finding that rests on it becomes an open question of the result.
    """

    api_family_may_change: Required[
        Annotated[Literal["YES", "NO", "NOT_KNOWN"], PropertyInfo(alias="apiFamilyMayChange")]
    ]
    """May requests move between Chat Completions and Responses?"""

    reasoning_effort_per_prompt: Required[
        Annotated[Literal["YES", "NO", "NOT_KNOWN"], PropertyInfo(alias="reasoningEffortPerPrompt")]
    ]
    """Can reasoning effort be set for each prompt on its own?"""

    handover_to_self: Annotated[Literal["CARRIES_ON", "REFUSED", "NOT_KNOWN"], PropertyInfo(alias="handoverToSelf")]
    """
    What your platform does when an agent hands the conversation over to the agent
    already speaking. CARRIES_ON: the agent is told and carries on. REFUSED: the
    hand-over is refused. Only simulated conversations use it. Left out or
    NOT_KNOWN: a setting whose simulated conversations had one is held back, and the
    result asks you. The estimate says in `handoverToSelfPromptKeys` when the file
    has such a hand-over, and ignores this answer.
    """


class NamedModel(TypedDict, total=False):
    """
    The model a recorded name stands for, when the file names no model Roark knows,
    such as a deployment name.
    """

    model: Required[str]
    """
    The provider's name for the model it stands for, one the models list says
    `canBeCurrent`.
    """

    recorded_name: Required[Annotated[str, PropertyInfo(alias="recordedName")]]
    """
    A recorded name from the estimate's `unnamedRecordedNames`, as the file spells
    it.
    """


class ModelMigrationEstimateParams(TypedDict, total=False):
    candidates: Required[Iterable[Candidate]]
    """One to 13 settings, each a different model or a different reasoning effort."""

    current_model: Required[Annotated[str, PropertyInfo(alias="currentModel")]]
    """
    The provider's name for the model in use, one the models list says
    `canBeCurrent`. Each prompt is compared with the model its requests were
    recorded on; this one stands in where they name none Roark knows.
    """

    platform_answers: Required[Annotated[PlatformAnswer, PropertyInfo(alias="platformAnswers")]]
    """
    What you know about the platform your agents run on. NOT_KNOWN is an answer: a
    finding that rests on it becomes an open question of the result.
    """

    replay_set_id: Required[Annotated[str, PropertyInfo(alias="replaySetId")]]
    """A set of recorded requests whose status is READY."""

    named_models: Annotated[Iterable[NamedModel], PropertyInfo(alias="namedModels")]
    """
    The model each recorded name Roark does not know stands for: each name once, at
    most 50. A name left out runs as `currentModel` and is listed in the estimate's
    `unnamedRecordedNames`.
    """

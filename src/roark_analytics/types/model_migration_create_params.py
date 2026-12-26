# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ModelMigrationCreateParams", "Candidate", "NamedModel", "PlatformAnswer", "SimulationAnswer"]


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


class SimulationAnswer(TypedDict, total=False):
    answer: Required[Literal["YES", "NO"]]
    """
    `YES`: the guess is right, and the run simulates on it. `NO`: it is not, or you
    do not know.
    """

    question_id: Required[Annotated[str, PropertyInfo(alias="questionId")]]
    """The `id` of a question in the estimate's `simulationQuestions`."""


class ModelMigrationCreateParams(TypedDict, total=False):
    candidates: Required[Iterable[Candidate]]
    """One to 13 settings, each a different model or a different reasoning effort."""

    current_model: Required[Annotated[str, PropertyInfo(alias="currentModel")]]
    """
    The provider's name for the model in use, one the models list says
    `canBeCurrent`. Each prompt is compared with the model its requests were
    recorded on; this one stands in where they name none Roark knows.
    """

    name: Required[str]
    """Up to 200 characters."""

    no_caller_details_confirmed: Required[Annotated[bool, PropertyInfo(alias="noCallerDetailsConfirmed")]]
    """
    You confirm that the recorded requests hold no caller details. They are sent to
    the models exactly as uploaded. Must be true: refused with
    `model_migration_caller_details_not_confirmed` otherwise.
    """

    platform_answers: Required[Annotated[PlatformAnswer, PropertyInfo(alias="platformAnswers")]]
    """
    What you know about the platform your agents run on. NOT_KNOWN is an answer: a
    finding that rests on it becomes an open question of the result.
    """

    replay_set_id: Required[Annotated[str, PropertyInfo(alias="replaySetId")]]
    """A set of recorded requests whose status is READY."""

    spend_cap_usd_micros: Required[Annotated[float, PropertyInfo(alias="spendCapUsdMicros")]]
    """
    The most the migration may cost you, in millionths of a dollar: a whole number
    above zero and at most 10,000 dollars. The migration stops at it with what it
    has. Take it from the estimate: `totalHighUsdMicros` is the top of the estimate,
    and `creditCap.capUsdMicros` the most your credit holds when that is less.
    """

    named_models: Annotated[Iterable[NamedModel], PropertyInfo(alias="namedModels")]
    """
    The model each recorded name Roark does not know stands for: each name once, at
    most 50. A name left out runs as `currentModel` and is listed in the estimate's
    `unnamedRecordedNames`.
    """

    simulation_answers: Annotated[Iterable[SimulationAnswer], PropertyInfo(alias="simulationAnswers")]
    """
    Your answers to the estimate's `simulationQuestions`, each at most once. A
    question not answered, or answered `NO`, leaves its guess untaken: a run that
    needs it plays no simulated conversations, and its verdicts rest on the recorded
    requests alone. An answer to a question the estimate does not ask is refused
    with `invalid_parameter` on `simulationAnswers`.
    """

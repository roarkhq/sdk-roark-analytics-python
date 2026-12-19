# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ModelMigrationAnswerQuestionParams"]


class ModelMigrationAnswerQuestionParams(TypedDict, total=False):
    migration_id: Required[Annotated[str, PropertyInfo(alias="migrationId")]]

    result_version: Required[Annotated[str, PropertyInfo(alias="resultVersion")]]
    """
    The `result.resultVersion` the answer was chosen on. Refused with
    `model_migration_result_changed` once the result has been replaced.
    """

    answer_id: Annotated[Optional[str], PropertyInfo(alias="answerId")]
    """
    One of the question's `answers[].id`. Leave it out and say what instead in
    `note` for none of them.
    """

    confirmed_rerun_usd_micros: Annotated[Optional[float], PropertyInfo(alias="confirmedRerunUsdMicros")]
    """
    Starts the re-run the answer needs, for an answer in `run.answerRerunAnswers`:
    the answer's `rerun.highUsdMicros`, which the person confirmed. Credit is held
    for it as for a start, and it is charged like a run. Left out, the answer is
    saved and Roark re-runs it by hand.
    """

    note: Optional[str]
    """
    Up to 2,000 characters, read by a person at Roark. Needed when `answerId` is
    left out. It is never run or sent anywhere automatically.
    """

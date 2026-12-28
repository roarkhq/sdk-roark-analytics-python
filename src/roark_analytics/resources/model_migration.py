# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional

import httpx

from ..types import (
    model_migration_list_params,
    model_migration_create_params,
    model_migration_estimate_params,
    model_migration_continue_run_params,
    model_migration_answer_question_params,
    model_migration_update_spend_cap_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.model_migration_list_response import ModelMigrationListResponse
from ..types.model_migration_cancel_response import ModelMigrationCancelResponse
from ..types.model_migration_create_response import ModelMigrationCreateResponse
from ..types.model_migration_finish_response import ModelMigrationFinishResponse
from ..types.model_migration_estimate_response import ModelMigrationEstimateResponse
from ..types.model_migration_get_by_id_response import ModelMigrationGetByIDResponse
from ..types.model_migration_list_models_response import ModelMigrationListModelsResponse
from ..types.model_migration_clear_answer_response import ModelMigrationClearAnswerResponse
from ..types.model_migration_continue_run_response import ModelMigrationContinueRunResponse
from ..types.model_migration_get_download_response import ModelMigrationGetDownloadResponse
from ..types.model_migration_answer_question_response import ModelMigrationAnswerQuestionResponse
from ..types.model_migration_update_spend_cap_response import ModelMigrationUpdateSpendCapResponse

__all__ = ["ModelMigrationResource", "AsyncModelMigrationResource"]


class ModelMigrationResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ModelMigrationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return ModelMigrationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ModelMigrationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return ModelMigrationResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        candidates: Iterable[model_migration_create_params.Candidate],
        current_model: str,
        name: str,
        no_caller_details_confirmed: bool,
        platform_answers: model_migration_create_params.PlatformAnswer,
        replay_set_id: str,
        spend_cap_usd_micros: float,
        named_models: Iterable[model_migration_create_params.NamedModel] | Omit = omit,
        simulation_answers: Iterable[model_migration_create_params.SimulationAnswer] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationCreateResponse:
        """
        Starts a model migration: Roark replays a READY set of recorded requests on the
        model in use and on each candidate, compares what they do, and writes a result.
        It costs money: model cost plus Roark's charge, never more than the cap. Before
        it: list the models (`GET /v1/model-migration/models`), upload and submit a set
        until it is READY, and estimate (`POST /v1/model-migration/estimate`) with the
        same choices. A start is refused for whatever the estimate lists in `problems`.
        The migration is PENDING, then RUNNING; read it with `GET
        /v1/model-migration/{migrationId}` for its stage, calls and spend, and again
        until it ends. A project has one migration running at a time; when another has
        not ended, the refusal names it in `details.migrationId`. Needs a credential
        that acts as a person: a personal API key with write access, made in Settings,
        or the key an MCP connector received when someone signed it in. Any other
        project API key is refused with `model_migration_personal_credential_required`,
        and so is a person who may no longer change agents in the project. The migration
        records that person as the one who confirmed that the file holds no caller
        details.

        Args:
          candidates: One to 13 settings, each a different model or a different reasoning effort.

          current_model: The provider's name for the model in use, one the models list says
              `canBeCurrent`. Each prompt is compared with the model its requests were
              recorded on; this one stands in where they name none Roark knows.

          name: Up to 200 characters.

          no_caller_details_confirmed: You confirm that the recorded requests hold no caller details. They are sent to
              the models exactly as uploaded. Must be true: refused with
              `model_migration_caller_details_not_confirmed` otherwise.

          platform_answers: What you know about the platform your agents run on. NOT_KNOWN is an answer: a
              finding that rests on it becomes an open question of the result.

          replay_set_id: A set of recorded requests whose status is READY.

          spend_cap_usd_micros: The most the migration may cost you, in millionths of a dollar: a whole number
              above zero and at most 10,000 dollars. The migration stops at it with what it
              has. Take it from the estimate: `totalHighUsdMicros` is the top of the estimate,
              and `creditCap.capUsdMicros` the most your credit holds when that is less.

          named_models: The model each recorded name Roark does not know stands for: each name once, at
              most 50. A name left out runs as `currentModel` and is listed in the estimate's
              `unnamedRecordedNames`.

          simulation_answers: Your answers to the estimate's `simulationQuestions`, each at most once. A
              question not answered, or answered `NO`, leaves its guess untaken: a run that
              needs it plays no simulated conversations, and its verdicts rest on the recorded
              requests alone. An answer to a question the estimate does not ask is refused
              with `invalid_parameter` on `simulationAnswers`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/model-migration",
            body=maybe_transform(
                {
                    "candidates": candidates,
                    "current_model": current_model,
                    "name": name,
                    "no_caller_details_confirmed": no_caller_details_confirmed,
                    "platform_answers": platform_answers,
                    "replay_set_id": replay_set_id,
                    "spend_cap_usd_micros": spend_cap_usd_micros,
                    "named_models": named_models,
                    "simulation_answers": simulation_answers,
                },
                model_migration_create_params.ModelMigrationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationCreateResponse,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationListResponse:
        """
        The project's model migrations, newest first: those Roark ran and results it
        imported. Each has its status, the models compared and its verdict once it has
        one. Pass the previous page's `nextCursor` as `after` for the next page. Read
        one with `GET /v1/model-migration/{migrationId}` for its progress and result.

        Args:
          after: The `nextCursor` of the previous page. A cursor whose migration has since been
              deleted gives an empty page: list again from the first page.

          limit: How many migrations to return (default 20, at most 50).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/model-migration",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "limit": limit,
                    },
                    model_migration_list_params.ModelMigrationListParams,
                ),
            ),
            cast_to=ModelMigrationListResponse,
        )

    def answer_question(
        self,
        question_id: str,
        *,
        migration_id: str,
        result_version: str,
        answer_id: Optional[str] | Omit = omit,
        confirmed_rerun_usd_micros: Optional[float] | Omit = omit,
        note: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationAnswerQuestionResponse:
        """
        Saves an answer to one of `result.openQuestions` as the current one; the one
        before it stays in `decisions.questions[].history`. Send one of the question's
        `answers[].id`, or leave `answerId` out and say what instead in `note`. Send the
        `result.resultVersion` the answer was chosen on. An answer the result has
        measured changes `decisions.effectiveVerdict` at once. One that needs new runs
        waits on a re-run: without a cost Roark re-runs it by hand. For an answer in
        `run.answerRerunAnswers`, send its `rerun.highUsdMicros` as
        `confirmedRerunUsdMicros` to start the re-run now. Credit is held for it as for
        a start, it is charged like a run, and its result replaces this one when it
        finishes. Read the migration until its status is COMPLETED again, then check
        `result.resultVersion`: a new version is the result of the re-run. If it is
        unchanged and `decisions.questions[].answer.rerun.notKeptReason` is set, the
        result of the re-run was not kept and the earlier result stands. Needs a
        credential that acts as a person: a personal API key with write access, made in
        Settings, or the key an MCP connector received when someone signed it in. Any
        other project API key is refused with
        `model_migration_personal_credential_required`, and so is a person who may no
        longer change agents in the project.

        Args:
          result_version: The `result.resultVersion` the answer was chosen on. Refused with
              `model_migration_result_changed` once the result has been replaced.

          answer_id: One of the question's `answers[].id`. Leave it out and say what instead in
              `note` for none of them.

          confirmed_rerun_usd_micros: Starts the re-run the answer needs, for an answer in `run.answerRerunAnswers`:
              the answer's `rerun.highUsdMicros`, which the person confirmed. Credit is held
              for it as for a start, and it is charged like a run. Left out, the answer is
              saved and Roark re-runs it by hand.

          note: Up to 2,000 characters, read by a person at Roark. Needed when `answerId` is
              left out. It is never run or sent anywhere automatically.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not question_id:
            raise ValueError(f"Expected a non-empty value for `question_id` but received {question_id!r}")
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return self._post(
            f"/v1/model-migration/{migration_id}/question/{question_id}/answer",
            body=maybe_transform(
                {
                    "result_version": result_version,
                    "answer_id": answer_id,
                    "confirmed_rerun_usd_micros": confirmed_rerun_usd_micros,
                    "note": note,
                },
                model_migration_answer_question_params.ModelMigrationAnswerQuestionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationAnswerQuestionResponse,
        )

    def cancel(
        self,
        migration_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationCancelResponse:
        """Stops a model migration Roark is running.

        No further call is paid for once this
        returns. It can be continued later (`run.canContinue`), or finished with what it
        has (`run.canFinish`). A migration that has already ended is returned as it is.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return self._post(
            f"/v1/model-migration/{migration_id}/cancel",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationCancelResponse,
        )

    def clear_answer(
        self,
        question_id: str,
        *,
        migration_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationClearAnswerResponse:
        """
        Takes back the current answer to one of `result.openQuestions`. It stays in
        `decisions.questions[].history`. Changes nothing when the question has no
        current answer. A re-run already started with the answer carries on. Needs a
        credential that acts as a person: a personal API key with write access, made in
        Settings, or the key an MCP connector received when someone signed it in. Any
        other project API key is refused with
        `model_migration_personal_credential_required`, and so is a person who may no
        longer change agents in the project.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not question_id:
            raise ValueError(f"Expected a non-empty value for `question_id` but received {question_id!r}")
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return self._delete(
            f"/v1/model-migration/{migration_id}/question/{question_id}/answer",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationClearAnswerResponse,
        )

    def continue_run(
        self,
        migration_id: str,
        *,
        spend_cap_usd_micros: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationContinueRunResponse:
        """
        Carries on a migration that stopped at its spending cap or at its time limit,
        that was stopped, or that failed, when `run.canContinue` is true. What it has
        done is kept: calls that had answered are not sent again, only calls the
        provider had failed. Send the cap: the same, or higher to carry on one that
        stopped at its cap. When `run.resultOnlyFrom` is set, the run only writes its
        result again from the answers it has: it makes no call, charges nothing and
        keeps its cap, so send no cap. `POST /v1/model-migration/{migrationId}/finish`
        does the same. Needs a credential that acts as a person: a personal API key with
        write access, made in Settings, or the key an MCP connector received when
        someone signed it in. Any other project API key is refused with
        `model_migration_personal_credential_required`, and so is a person who may no
        longer change agents in the project.

        Args:
          spend_cap_usd_micros: The cap in millionths of a dollar: a whole number above zero and at most 10,000
              dollars. Needed unless `run.resultOnlyFrom` is set: a run that only writes its
              result makes no call and keeps its cap, and ignores one sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return self._post(
            f"/v1/model-migration/{migration_id}/continue",
            body=maybe_transform(
                {"spend_cap_usd_micros": spend_cap_usd_micros},
                model_migration_continue_run_params.ModelMigrationContinueRunParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationContinueRunResponse,
        )

    def estimate(
        self,
        *,
        candidates: Iterable[model_migration_estimate_params.Candidate],
        current_model: str,
        platform_answers: model_migration_estimate_params.PlatformAnswer,
        replay_set_id: str,
        named_models: Iterable[model_migration_estimate_params.NamedModel] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationEstimateResponse:
        """
        What a model migration would cost with these choices, and what would stop its
        start. Takes the same choices as a start, minus the name, the confirmation and
        the cap. Reads what the check of the set kept: no model is called and nothing is
        stored. `problems` lists what stops a start; empty means it can start. Use
        `totalHighUsdMicros`, the top of the estimate, as the spending cap unless you
        want it to stop sooner. A run never spends more than its cap: one that reaches
        it stops as `STOPPED_AT_SPEND_CAP`, and carries on from where it stopped when
        the cap is raised.

        Args:
          candidates: One to 13 settings, each a different model or a different reasoning effort.

          current_model: The provider's name for the model in use, one the models list says
              `canBeCurrent`. Each prompt is compared with the model its requests were
              recorded on; this one stands in where they name none Roark knows.

          platform_answers: What you know about the platform your agents run on. NOT_KNOWN is an answer: a
              finding that rests on it becomes an open question of the result.

          replay_set_id: A set of recorded requests whose status is READY.

          named_models: The model each recorded name Roark does not know stands for: each name once, at
              most 50. A name left out runs as `currentModel` and is listed in the estimate's
              `unnamedRecordedNames`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/model-migration/estimate",
            body=maybe_transform(
                {
                    "candidates": candidates,
                    "current_model": current_model,
                    "platform_answers": platform_answers,
                    "replay_set_id": replay_set_id,
                    "named_models": named_models,
                },
                model_migration_estimate_params.ModelMigrationEstimateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationEstimateResponse,
        )

    def finish(
        self,
        migration_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationFinishResponse:
        """
        Writes the result of a stopped migration from what it has done, when
        `run.canFinish` is true, and makes no more calls: it charges nothing. The
        migration ends COMPLETED; a setting that did not answer every request is shown
        as not run. Read it until its status is COMPLETED. A RUNNING migration is
        finished as soon as it can be. Once the model in use has answered every request,
        it stops sending at once and writes its result, as one a member stopped. Before
        that, it keeps running until the model in use has answered (spending under its
        cap meanwhile) and `run.finishRequestedAt` says it was asked; it then writes its
        result, or stops as CANCELLED when no setting has answered every request.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return self._post(
            f"/v1/model-migration/{migration_id}/finish",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationFinishResponse,
        )

    def get_by_id(
        self,
        migration_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationGetByIDResponse:
        """One model migration with its run and its result.

        While the status is PENDING or
        RUNNING, `run` says where it is: its `stage`, calls started and ended per stage
        and per model, what it has spent against `spendCapUsdMicros`, and the sides that
        stopped on a prompt (`stops`). Ask again every minute or so until it ends. Once
        COMPLETED, `result` is the whole report the result page shows: the verdict and
        the question it answers, the takeaways and highlights, each part of the pipeline
        and each prompt with its figures, speed, simulated conversations, prompt
        changes, coverage gaps, next steps, method notes, spend, and the open questions
        only you can answer. The requests one by one are on the result page. A run goes
        on by itself after each 9-hour stretch, with the same cap. A run that stopped at
        its cap or at its time limit can be continued (`run.canContinue`) or finished
        with what it has (`run.canFinish`); for the time limit, `run.timeLimitStop` says
        why it stopped, what is done and what continuing costs at most. An imported
        result has `run` null.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return self._get(
            f"/v1/model-migration/{migration_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationGetByIDResponse,
        )

    def get_download(
        self,
        kind: str,
        *,
        migration_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationGetDownloadResponse:
        """
        A link to one of the files the result offers, as `result.downloads` lists them:
        the rewritten prompts, the list of prompt changes, the kit to run it again, or
        the simulated conversations. Each download's `url` is this route. The link needs
        no credential and works for five minutes, so ask for it when the file is wanted.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not kind:
            raise ValueError(f"Expected a non-empty value for `kind` but received {kind!r}")
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return self._get(
            f"/v1/model-migration/{migration_id}/download/{kind}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationGetDownloadResponse,
        )

    def list_models(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationListModelsResponse:
        """The models a model migration can be started with.

        Needs no uploaded file: read
        it first. Name the model in use from those with `canBeCurrent`, and the models
        to compare from those with `canBeTested`, at most `maxSettingCount` of them.
        Send `model` (the provider name), never `name`. A reasoning effort is one of the
        model's `reasoningEfforts`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/model-migration/models",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationListModelsResponse,
        )

    def update_spend_cap(
        self,
        migration_id: str,
        *,
        spend_cap_usd_micros: float,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationUpdateSpendCapResponse:
        """Changes the cap of a migration that has not ended, up or down.

        The next call it
        makes is held to the new cap. To carry on one that stopped at its cap, continue
        it with a higher cap instead. Needs a credential that acts as a person: a
        personal API key with write access, made in Settings, or the key an MCP
        connector received when someone signed it in. Any other project API key is
        refused with `model_migration_personal_credential_required`, and so is a person
        who may no longer change agents in the project.

        Args:
          spend_cap_usd_micros: The cap in millionths of a dollar: a whole number above zero and at most 10,000
              dollars.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return self._put(
            f"/v1/model-migration/{migration_id}/spend-cap",
            body=maybe_transform(
                {"spend_cap_usd_micros": spend_cap_usd_micros},
                model_migration_update_spend_cap_params.ModelMigrationUpdateSpendCapParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationUpdateSpendCapResponse,
        )


class AsyncModelMigrationResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncModelMigrationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncModelMigrationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncModelMigrationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncModelMigrationResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        candidates: Iterable[model_migration_create_params.Candidate],
        current_model: str,
        name: str,
        no_caller_details_confirmed: bool,
        platform_answers: model_migration_create_params.PlatformAnswer,
        replay_set_id: str,
        spend_cap_usd_micros: float,
        named_models: Iterable[model_migration_create_params.NamedModel] | Omit = omit,
        simulation_answers: Iterable[model_migration_create_params.SimulationAnswer] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationCreateResponse:
        """
        Starts a model migration: Roark replays a READY set of recorded requests on the
        model in use and on each candidate, compares what they do, and writes a result.
        It costs money: model cost plus Roark's charge, never more than the cap. Before
        it: list the models (`GET /v1/model-migration/models`), upload and submit a set
        until it is READY, and estimate (`POST /v1/model-migration/estimate`) with the
        same choices. A start is refused for whatever the estimate lists in `problems`.
        The migration is PENDING, then RUNNING; read it with `GET
        /v1/model-migration/{migrationId}` for its stage, calls and spend, and again
        until it ends. A project has one migration running at a time; when another has
        not ended, the refusal names it in `details.migrationId`. Needs a credential
        that acts as a person: a personal API key with write access, made in Settings,
        or the key an MCP connector received when someone signed it in. Any other
        project API key is refused with `model_migration_personal_credential_required`,
        and so is a person who may no longer change agents in the project. The migration
        records that person as the one who confirmed that the file holds no caller
        details.

        Args:
          candidates: One to 13 settings, each a different model or a different reasoning effort.

          current_model: The provider's name for the model in use, one the models list says
              `canBeCurrent`. Each prompt is compared with the model its requests were
              recorded on; this one stands in where they name none Roark knows.

          name: Up to 200 characters.

          no_caller_details_confirmed: You confirm that the recorded requests hold no caller details. They are sent to
              the models exactly as uploaded. Must be true: refused with
              `model_migration_caller_details_not_confirmed` otherwise.

          platform_answers: What you know about the platform your agents run on. NOT_KNOWN is an answer: a
              finding that rests on it becomes an open question of the result.

          replay_set_id: A set of recorded requests whose status is READY.

          spend_cap_usd_micros: The most the migration may cost you, in millionths of a dollar: a whole number
              above zero and at most 10,000 dollars. The migration stops at it with what it
              has. Take it from the estimate: `totalHighUsdMicros` is the top of the estimate,
              and `creditCap.capUsdMicros` the most your credit holds when that is less.

          named_models: The model each recorded name Roark does not know stands for: each name once, at
              most 50. A name left out runs as `currentModel` and is listed in the estimate's
              `unnamedRecordedNames`.

          simulation_answers: Your answers to the estimate's `simulationQuestions`, each at most once. A
              question not answered, or answered `NO`, leaves its guess untaken: a run that
              needs it plays no simulated conversations, and its verdicts rest on the recorded
              requests alone. An answer to a question the estimate does not ask is refused
              with `invalid_parameter` on `simulationAnswers`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/model-migration",
            body=await async_maybe_transform(
                {
                    "candidates": candidates,
                    "current_model": current_model,
                    "name": name,
                    "no_caller_details_confirmed": no_caller_details_confirmed,
                    "platform_answers": platform_answers,
                    "replay_set_id": replay_set_id,
                    "spend_cap_usd_micros": spend_cap_usd_micros,
                    "named_models": named_models,
                    "simulation_answers": simulation_answers,
                },
                model_migration_create_params.ModelMigrationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationCreateResponse,
        )

    async def list(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationListResponse:
        """
        The project's model migrations, newest first: those Roark ran and results it
        imported. Each has its status, the models compared and its verdict once it has
        one. Pass the previous page's `nextCursor` as `after` for the next page. Read
        one with `GET /v1/model-migration/{migrationId}` for its progress and result.

        Args:
          after: The `nextCursor` of the previous page. A cursor whose migration has since been
              deleted gives an empty page: list again from the first page.

          limit: How many migrations to return (default 20, at most 50).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/model-migration",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "limit": limit,
                    },
                    model_migration_list_params.ModelMigrationListParams,
                ),
            ),
            cast_to=ModelMigrationListResponse,
        )

    async def answer_question(
        self,
        question_id: str,
        *,
        migration_id: str,
        result_version: str,
        answer_id: Optional[str] | Omit = omit,
        confirmed_rerun_usd_micros: Optional[float] | Omit = omit,
        note: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationAnswerQuestionResponse:
        """
        Saves an answer to one of `result.openQuestions` as the current one; the one
        before it stays in `decisions.questions[].history`. Send one of the question's
        `answers[].id`, or leave `answerId` out and say what instead in `note`. Send the
        `result.resultVersion` the answer was chosen on. An answer the result has
        measured changes `decisions.effectiveVerdict` at once. One that needs new runs
        waits on a re-run: without a cost Roark re-runs it by hand. For an answer in
        `run.answerRerunAnswers`, send its `rerun.highUsdMicros` as
        `confirmedRerunUsdMicros` to start the re-run now. Credit is held for it as for
        a start, it is charged like a run, and its result replaces this one when it
        finishes. Read the migration until its status is COMPLETED again, then check
        `result.resultVersion`: a new version is the result of the re-run. If it is
        unchanged and `decisions.questions[].answer.rerun.notKeptReason` is set, the
        result of the re-run was not kept and the earlier result stands. Needs a
        credential that acts as a person: a personal API key with write access, made in
        Settings, or the key an MCP connector received when someone signed it in. Any
        other project API key is refused with
        `model_migration_personal_credential_required`, and so is a person who may no
        longer change agents in the project.

        Args:
          result_version: The `result.resultVersion` the answer was chosen on. Refused with
              `model_migration_result_changed` once the result has been replaced.

          answer_id: One of the question's `answers[].id`. Leave it out and say what instead in
              `note` for none of them.

          confirmed_rerun_usd_micros: Starts the re-run the answer needs, for an answer in `run.answerRerunAnswers`:
              the answer's `rerun.highUsdMicros`, which the person confirmed. Credit is held
              for it as for a start, and it is charged like a run. Left out, the answer is
              saved and Roark re-runs it by hand.

          note: Up to 2,000 characters, read by a person at Roark. Needed when `answerId` is
              left out. It is never run or sent anywhere automatically.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not question_id:
            raise ValueError(f"Expected a non-empty value for `question_id` but received {question_id!r}")
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return await self._post(
            f"/v1/model-migration/{migration_id}/question/{question_id}/answer",
            body=await async_maybe_transform(
                {
                    "result_version": result_version,
                    "answer_id": answer_id,
                    "confirmed_rerun_usd_micros": confirmed_rerun_usd_micros,
                    "note": note,
                },
                model_migration_answer_question_params.ModelMigrationAnswerQuestionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationAnswerQuestionResponse,
        )

    async def cancel(
        self,
        migration_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationCancelResponse:
        """Stops a model migration Roark is running.

        No further call is paid for once this
        returns. It can be continued later (`run.canContinue`), or finished with what it
        has (`run.canFinish`). A migration that has already ended is returned as it is.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return await self._post(
            f"/v1/model-migration/{migration_id}/cancel",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationCancelResponse,
        )

    async def clear_answer(
        self,
        question_id: str,
        *,
        migration_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationClearAnswerResponse:
        """
        Takes back the current answer to one of `result.openQuestions`. It stays in
        `decisions.questions[].history`. Changes nothing when the question has no
        current answer. A re-run already started with the answer carries on. Needs a
        credential that acts as a person: a personal API key with write access, made in
        Settings, or the key an MCP connector received when someone signed it in. Any
        other project API key is refused with
        `model_migration_personal_credential_required`, and so is a person who may no
        longer change agents in the project.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not question_id:
            raise ValueError(f"Expected a non-empty value for `question_id` but received {question_id!r}")
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return await self._delete(
            f"/v1/model-migration/{migration_id}/question/{question_id}/answer",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationClearAnswerResponse,
        )

    async def continue_run(
        self,
        migration_id: str,
        *,
        spend_cap_usd_micros: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationContinueRunResponse:
        """
        Carries on a migration that stopped at its spending cap or at its time limit,
        that was stopped, or that failed, when `run.canContinue` is true. What it has
        done is kept: calls that had answered are not sent again, only calls the
        provider had failed. Send the cap: the same, or higher to carry on one that
        stopped at its cap. When `run.resultOnlyFrom` is set, the run only writes its
        result again from the answers it has: it makes no call, charges nothing and
        keeps its cap, so send no cap. `POST /v1/model-migration/{migrationId}/finish`
        does the same. Needs a credential that acts as a person: a personal API key with
        write access, made in Settings, or the key an MCP connector received when
        someone signed it in. Any other project API key is refused with
        `model_migration_personal_credential_required`, and so is a person who may no
        longer change agents in the project.

        Args:
          spend_cap_usd_micros: The cap in millionths of a dollar: a whole number above zero and at most 10,000
              dollars. Needed unless `run.resultOnlyFrom` is set: a run that only writes its
              result makes no call and keeps its cap, and ignores one sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return await self._post(
            f"/v1/model-migration/{migration_id}/continue",
            body=await async_maybe_transform(
                {"spend_cap_usd_micros": spend_cap_usd_micros},
                model_migration_continue_run_params.ModelMigrationContinueRunParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationContinueRunResponse,
        )

    async def estimate(
        self,
        *,
        candidates: Iterable[model_migration_estimate_params.Candidate],
        current_model: str,
        platform_answers: model_migration_estimate_params.PlatformAnswer,
        replay_set_id: str,
        named_models: Iterable[model_migration_estimate_params.NamedModel] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationEstimateResponse:
        """
        What a model migration would cost with these choices, and what would stop its
        start. Takes the same choices as a start, minus the name, the confirmation and
        the cap. Reads what the check of the set kept: no model is called and nothing is
        stored. `problems` lists what stops a start; empty means it can start. Use
        `totalHighUsdMicros`, the top of the estimate, as the spending cap unless you
        want it to stop sooner. A run never spends more than its cap: one that reaches
        it stops as `STOPPED_AT_SPEND_CAP`, and carries on from where it stopped when
        the cap is raised.

        Args:
          candidates: One to 13 settings, each a different model or a different reasoning effort.

          current_model: The provider's name for the model in use, one the models list says
              `canBeCurrent`. Each prompt is compared with the model its requests were
              recorded on; this one stands in where they name none Roark knows.

          platform_answers: What you know about the platform your agents run on. NOT_KNOWN is an answer: a
              finding that rests on it becomes an open question of the result.

          replay_set_id: A set of recorded requests whose status is READY.

          named_models: The model each recorded name Roark does not know stands for: each name once, at
              most 50. A name left out runs as `currentModel` and is listed in the estimate's
              `unnamedRecordedNames`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/model-migration/estimate",
            body=await async_maybe_transform(
                {
                    "candidates": candidates,
                    "current_model": current_model,
                    "platform_answers": platform_answers,
                    "replay_set_id": replay_set_id,
                    "named_models": named_models,
                },
                model_migration_estimate_params.ModelMigrationEstimateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationEstimateResponse,
        )

    async def finish(
        self,
        migration_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationFinishResponse:
        """
        Writes the result of a stopped migration from what it has done, when
        `run.canFinish` is true, and makes no more calls: it charges nothing. The
        migration ends COMPLETED; a setting that did not answer every request is shown
        as not run. Read it until its status is COMPLETED. A RUNNING migration is
        finished as soon as it can be. Once the model in use has answered every request,
        it stops sending at once and writes its result, as one a member stopped. Before
        that, it keeps running until the model in use has answered (spending under its
        cap meanwhile) and `run.finishRequestedAt` says it was asked; it then writes its
        result, or stops as CANCELLED when no setting has answered every request.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return await self._post(
            f"/v1/model-migration/{migration_id}/finish",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationFinishResponse,
        )

    async def get_by_id(
        self,
        migration_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationGetByIDResponse:
        """One model migration with its run and its result.

        While the status is PENDING or
        RUNNING, `run` says where it is: its `stage`, calls started and ended per stage
        and per model, what it has spent against `spendCapUsdMicros`, and the sides that
        stopped on a prompt (`stops`). Ask again every minute or so until it ends. Once
        COMPLETED, `result` is the whole report the result page shows: the verdict and
        the question it answers, the takeaways and highlights, each part of the pipeline
        and each prompt with its figures, speed, simulated conversations, prompt
        changes, coverage gaps, next steps, method notes, spend, and the open questions
        only you can answer. The requests one by one are on the result page. A run goes
        on by itself after each 9-hour stretch, with the same cap. A run that stopped at
        its cap or at its time limit can be continued (`run.canContinue`) or finished
        with what it has (`run.canFinish`); for the time limit, `run.timeLimitStop` says
        why it stopped, what is done and what continuing costs at most. An imported
        result has `run` null.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return await self._get(
            f"/v1/model-migration/{migration_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationGetByIDResponse,
        )

    async def get_download(
        self,
        kind: str,
        *,
        migration_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationGetDownloadResponse:
        """
        A link to one of the files the result offers, as `result.downloads` lists them:
        the rewritten prompts, the list of prompt changes, the kit to run it again, or
        the simulated conversations. Each download's `url` is this route. The link needs
        no credential and works for five minutes, so ask for it when the file is wanted.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not kind:
            raise ValueError(f"Expected a non-empty value for `kind` but received {kind!r}")
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return await self._get(
            f"/v1/model-migration/{migration_id}/download/{kind}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationGetDownloadResponse,
        )

    async def list_models(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationListModelsResponse:
        """The models a model migration can be started with.

        Needs no uploaded file: read
        it first. Name the model in use from those with `canBeCurrent`, and the models
        to compare from those with `canBeTested`, at most `maxSettingCount` of them.
        Send `model` (the provider name), never `name`. A reasoning effort is one of the
        model's `reasoningEfforts`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/model-migration/models",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationListModelsResponse,
        )

    async def update_spend_cap(
        self,
        migration_id: str,
        *,
        spend_cap_usd_micros: float,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationUpdateSpendCapResponse:
        """Changes the cap of a migration that has not ended, up or down.

        The next call it
        makes is held to the new cap. To carry on one that stopped at its cap, continue
        it with a higher cap instead. Needs a credential that acts as a person: a
        personal API key with write access, made in Settings, or the key an MCP
        connector received when someone signed it in. Any other project API key is
        refused with `model_migration_personal_credential_required`, and so is a person
        who may no longer change agents in the project.

        Args:
          spend_cap_usd_micros: The cap in millionths of a dollar: a whole number above zero and at most 10,000
              dollars.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not migration_id:
            raise ValueError(f"Expected a non-empty value for `migration_id` but received {migration_id!r}")
        return await self._put(
            f"/v1/model-migration/{migration_id}/spend-cap",
            body=await async_maybe_transform(
                {"spend_cap_usd_micros": spend_cap_usd_micros},
                model_migration_update_spend_cap_params.ModelMigrationUpdateSpendCapParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationUpdateSpendCapResponse,
        )


class ModelMigrationResourceWithRawResponse:
    def __init__(self, model_migration: ModelMigrationResource) -> None:
        self._model_migration = model_migration

        self.create = to_raw_response_wrapper(
            model_migration.create,
        )
        self.list = to_raw_response_wrapper(
            model_migration.list,
        )
        self.answer_question = to_raw_response_wrapper(
            model_migration.answer_question,
        )
        self.cancel = to_raw_response_wrapper(
            model_migration.cancel,
        )
        self.clear_answer = to_raw_response_wrapper(
            model_migration.clear_answer,
        )
        self.continue_run = to_raw_response_wrapper(
            model_migration.continue_run,
        )
        self.estimate = to_raw_response_wrapper(
            model_migration.estimate,
        )
        self.finish = to_raw_response_wrapper(
            model_migration.finish,
        )
        self.get_by_id = to_raw_response_wrapper(
            model_migration.get_by_id,
        )
        self.get_download = to_raw_response_wrapper(
            model_migration.get_download,
        )
        self.list_models = to_raw_response_wrapper(
            model_migration.list_models,
        )
        self.update_spend_cap = to_raw_response_wrapper(
            model_migration.update_spend_cap,
        )


class AsyncModelMigrationResourceWithRawResponse:
    def __init__(self, model_migration: AsyncModelMigrationResource) -> None:
        self._model_migration = model_migration

        self.create = async_to_raw_response_wrapper(
            model_migration.create,
        )
        self.list = async_to_raw_response_wrapper(
            model_migration.list,
        )
        self.answer_question = async_to_raw_response_wrapper(
            model_migration.answer_question,
        )
        self.cancel = async_to_raw_response_wrapper(
            model_migration.cancel,
        )
        self.clear_answer = async_to_raw_response_wrapper(
            model_migration.clear_answer,
        )
        self.continue_run = async_to_raw_response_wrapper(
            model_migration.continue_run,
        )
        self.estimate = async_to_raw_response_wrapper(
            model_migration.estimate,
        )
        self.finish = async_to_raw_response_wrapper(
            model_migration.finish,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            model_migration.get_by_id,
        )
        self.get_download = async_to_raw_response_wrapper(
            model_migration.get_download,
        )
        self.list_models = async_to_raw_response_wrapper(
            model_migration.list_models,
        )
        self.update_spend_cap = async_to_raw_response_wrapper(
            model_migration.update_spend_cap,
        )


class ModelMigrationResourceWithStreamingResponse:
    def __init__(self, model_migration: ModelMigrationResource) -> None:
        self._model_migration = model_migration

        self.create = to_streamed_response_wrapper(
            model_migration.create,
        )
        self.list = to_streamed_response_wrapper(
            model_migration.list,
        )
        self.answer_question = to_streamed_response_wrapper(
            model_migration.answer_question,
        )
        self.cancel = to_streamed_response_wrapper(
            model_migration.cancel,
        )
        self.clear_answer = to_streamed_response_wrapper(
            model_migration.clear_answer,
        )
        self.continue_run = to_streamed_response_wrapper(
            model_migration.continue_run,
        )
        self.estimate = to_streamed_response_wrapper(
            model_migration.estimate,
        )
        self.finish = to_streamed_response_wrapper(
            model_migration.finish,
        )
        self.get_by_id = to_streamed_response_wrapper(
            model_migration.get_by_id,
        )
        self.get_download = to_streamed_response_wrapper(
            model_migration.get_download,
        )
        self.list_models = to_streamed_response_wrapper(
            model_migration.list_models,
        )
        self.update_spend_cap = to_streamed_response_wrapper(
            model_migration.update_spend_cap,
        )


class AsyncModelMigrationResourceWithStreamingResponse:
    def __init__(self, model_migration: AsyncModelMigrationResource) -> None:
        self._model_migration = model_migration

        self.create = async_to_streamed_response_wrapper(
            model_migration.create,
        )
        self.list = async_to_streamed_response_wrapper(
            model_migration.list,
        )
        self.answer_question = async_to_streamed_response_wrapper(
            model_migration.answer_question,
        )
        self.cancel = async_to_streamed_response_wrapper(
            model_migration.cancel,
        )
        self.clear_answer = async_to_streamed_response_wrapper(
            model_migration.clear_answer,
        )
        self.continue_run = async_to_streamed_response_wrapper(
            model_migration.continue_run,
        )
        self.estimate = async_to_streamed_response_wrapper(
            model_migration.estimate,
        )
        self.finish = async_to_streamed_response_wrapper(
            model_migration.finish,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            model_migration.get_by_id,
        )
        self.get_download = async_to_streamed_response_wrapper(
            model_migration.get_download,
        )
        self.list_models = async_to_streamed_response_wrapper(
            model_migration.list_models,
        )
        self.update_spend_cap = async_to_streamed_response_wrapper(
            model_migration.update_spend_cap,
        )

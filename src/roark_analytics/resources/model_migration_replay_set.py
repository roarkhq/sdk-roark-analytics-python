# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..types import model_migration_replay_set_create_params
from .._types import Body, Query, Headers, NotGiven, not_given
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
from ..types.model_migration_replay_set_list_response import ModelMigrationReplaySetListResponse
from ..types.model_migration_replay_set_create_response import ModelMigrationReplaySetCreateResponse
from ..types.model_migration_replay_set_submit_response import ModelMigrationReplaySetSubmitResponse
from ..types.model_migration_replay_set_get_by_id_response import ModelMigrationReplaySetGetByIDResponse

__all__ = ["ModelMigrationReplaySetResource", "AsyncModelMigrationReplaySetResource"]


class ModelMigrationReplaySetResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ModelMigrationReplaySetResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return ModelMigrationReplaySetResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ModelMigrationReplaySetResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return ModelMigrationReplaySetResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        byte_count: int,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationReplaySetCreateResponse:
        """
        Makes a set of recorded requests and returns a signed link to send its file to.
        A migration replays these requests on the models you compare. The file is JSON
        Lines (one record a line), one JSON document (an array of records, or one
        record), or a zip of `.json`, `.jsonl` and `.ndjson` files. A record can be: -
        Roark's own recorded request: an object with `conversationId` (the call or chat
        it was made on) and `request` (the body as it was sent to the model provider,
        `messages` for Chat Completions or `input` for Responses, with its `model`). Add
        `response` (the provider's whole answer, with its usage), `turn`, `kind`,
        `promptKey` and `timings` where you have them: a file without them is used with
        warnings. - A batch API input line. Its answer is the output line with the same
        `custom_id`; in a zip, input and output files pair by name, such as
        `input/b1.jsonl` and `output/b1.jsonl`. - A logged request with its answer
        beside it. - In a zip, a call-trace package: a `manifest.json` naming the
        documents that hold the system prompts and tools, with the traces of the calls.
        The set's `format` and `shapes` say how the file was read. The requests are sent
        to the models exactly as they are in the file, so it must hold no caller
        details. Then: send the whole file as the body of one PUT to `upload.url`, with
        exactly the headers in `upload.headers`, before `upload.expiresAt` (15 minutes).
        Then call `POST /v1/model-migration/replay-set/{replaySetId}/submit`, and read
        the set until its status is READY or REFUSED. Needs a credential that acts as a
        person: a personal API key with write access, made in Settings, or the key an
        MCP connector received when someone signed it in. Any other project API key is
        refused with `model_migration_personal_credential_required`, and so is a person
        who may no longer change agents in the project. A set whose file is not
        submitted within an hour is removed.

        Args:
          byte_count: The size of the file in bytes, at most 250 MB. The upload link takes exactly
              this many bytes.

          name: What to call the set, such as the file name. Up to 200 characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/model-migration/replay-set",
            body=maybe_transform(
                {
                    "byte_count": byte_count,
                    "name": name,
                },
                model_migration_replay_set_create_params.ModelMigrationReplaySetCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationReplaySetCreateResponse,
        )

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationReplaySetListResponse:
        """
        The project's submitted sets of recorded requests, newest first, whatever their
        status. A READY one can start any number of migrations. Sets whose file was
        never submitted are left out.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/model-migration/replay-set",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationReplaySetListResponse,
        )

    def get_by_id(
        self,
        replay_set_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationReplaySetGetByIDResponse:
        """One set of recorded requests and what the check of its file found.

        While its
        status is CHECKING, ask again: a check can wait its turn behind other files and
        has no set time. A set always ends READY or REFUSED. READY: start a migration
        with it, or estimate one first. REFUSED: `refusedReason` and `issues` say why;
        fix the file, make a new set and upload again. A set whose file was never
        submitted is removed after an hour and then answers 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not replay_set_id:
            raise ValueError(f"Expected a non-empty value for `replay_set_id` but received {replay_set_id!r}")
        return self._get(
            f"/v1/model-migration/replay-set/{replay_set_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationReplaySetGetByIDResponse,
        )

    def submit(
        self,
        replay_set_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationReplaySetSubmitResponse:
        """
        Says the file has been sent to the upload link and asks for it to be checked,
        once. The set goes to CHECKING; read it with `GET
        /v1/model-migration/replay-set/{replaySetId}` until it is READY or REFUSED.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not replay_set_id:
            raise ValueError(f"Expected a non-empty value for `replay_set_id` but received {replay_set_id!r}")
        return self._post(
            f"/v1/model-migration/replay-set/{replay_set_id}/submit",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationReplaySetSubmitResponse,
        )


class AsyncModelMigrationReplaySetResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncModelMigrationReplaySetResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncModelMigrationReplaySetResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncModelMigrationReplaySetResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncModelMigrationReplaySetResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        byte_count: int,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationReplaySetCreateResponse:
        """
        Makes a set of recorded requests and returns a signed link to send its file to.
        A migration replays these requests on the models you compare. The file is JSON
        Lines (one record a line), one JSON document (an array of records, or one
        record), or a zip of `.json`, `.jsonl` and `.ndjson` files. A record can be: -
        Roark's own recorded request: an object with `conversationId` (the call or chat
        it was made on) and `request` (the body as it was sent to the model provider,
        `messages` for Chat Completions or `input` for Responses, with its `model`). Add
        `response` (the provider's whole answer, with its usage), `turn`, `kind`,
        `promptKey` and `timings` where you have them: a file without them is used with
        warnings. - A batch API input line. Its answer is the output line with the same
        `custom_id`; in a zip, input and output files pair by name, such as
        `input/b1.jsonl` and `output/b1.jsonl`. - A logged request with its answer
        beside it. - In a zip, a call-trace package: a `manifest.json` naming the
        documents that hold the system prompts and tools, with the traces of the calls.
        The set's `format` and `shapes` say how the file was read. The requests are sent
        to the models exactly as they are in the file, so it must hold no caller
        details. Then: send the whole file as the body of one PUT to `upload.url`, with
        exactly the headers in `upload.headers`, before `upload.expiresAt` (15 minutes).
        Then call `POST /v1/model-migration/replay-set/{replaySetId}/submit`, and read
        the set until its status is READY or REFUSED. Needs a credential that acts as a
        person: a personal API key with write access, made in Settings, or the key an
        MCP connector received when someone signed it in. Any other project API key is
        refused with `model_migration_personal_credential_required`, and so is a person
        who may no longer change agents in the project. A set whose file is not
        submitted within an hour is removed.

        Args:
          byte_count: The size of the file in bytes, at most 250 MB. The upload link takes exactly
              this many bytes.

          name: What to call the set, such as the file name. Up to 200 characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/model-migration/replay-set",
            body=await async_maybe_transform(
                {
                    "byte_count": byte_count,
                    "name": name,
                },
                model_migration_replay_set_create_params.ModelMigrationReplaySetCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationReplaySetCreateResponse,
        )

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationReplaySetListResponse:
        """
        The project's submitted sets of recorded requests, newest first, whatever their
        status. A READY one can start any number of migrations. Sets whose file was
        never submitted are left out.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/model-migration/replay-set",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationReplaySetListResponse,
        )

    async def get_by_id(
        self,
        replay_set_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationReplaySetGetByIDResponse:
        """One set of recorded requests and what the check of its file found.

        While its
        status is CHECKING, ask again: a check can wait its turn behind other files and
        has no set time. A set always ends READY or REFUSED. READY: start a migration
        with it, or estimate one first. REFUSED: `refusedReason` and `issues` say why;
        fix the file, make a new set and upload again. A set whose file was never
        submitted is removed after an hour and then answers 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not replay_set_id:
            raise ValueError(f"Expected a non-empty value for `replay_set_id` but received {replay_set_id!r}")
        return await self._get(
            f"/v1/model-migration/replay-set/{replay_set_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationReplaySetGetByIDResponse,
        )

    async def submit(
        self,
        replay_set_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelMigrationReplaySetSubmitResponse:
        """
        Says the file has been sent to the upload link and asks for it to be checked,
        once. The set goes to CHECKING; read it with `GET
        /v1/model-migration/replay-set/{replaySetId}` until it is READY or REFUSED.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not replay_set_id:
            raise ValueError(f"Expected a non-empty value for `replay_set_id` but received {replay_set_id!r}")
        return await self._post(
            f"/v1/model-migration/replay-set/{replay_set_id}/submit",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelMigrationReplaySetSubmitResponse,
        )


class ModelMigrationReplaySetResourceWithRawResponse:
    def __init__(self, model_migration_replay_set: ModelMigrationReplaySetResource) -> None:
        self._model_migration_replay_set = model_migration_replay_set

        self.create = to_raw_response_wrapper(
            model_migration_replay_set.create,
        )
        self.list = to_raw_response_wrapper(
            model_migration_replay_set.list,
        )
        self.get_by_id = to_raw_response_wrapper(
            model_migration_replay_set.get_by_id,
        )
        self.submit = to_raw_response_wrapper(
            model_migration_replay_set.submit,
        )


class AsyncModelMigrationReplaySetResourceWithRawResponse:
    def __init__(self, model_migration_replay_set: AsyncModelMigrationReplaySetResource) -> None:
        self._model_migration_replay_set = model_migration_replay_set

        self.create = async_to_raw_response_wrapper(
            model_migration_replay_set.create,
        )
        self.list = async_to_raw_response_wrapper(
            model_migration_replay_set.list,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            model_migration_replay_set.get_by_id,
        )
        self.submit = async_to_raw_response_wrapper(
            model_migration_replay_set.submit,
        )


class ModelMigrationReplaySetResourceWithStreamingResponse:
    def __init__(self, model_migration_replay_set: ModelMigrationReplaySetResource) -> None:
        self._model_migration_replay_set = model_migration_replay_set

        self.create = to_streamed_response_wrapper(
            model_migration_replay_set.create,
        )
        self.list = to_streamed_response_wrapper(
            model_migration_replay_set.list,
        )
        self.get_by_id = to_streamed_response_wrapper(
            model_migration_replay_set.get_by_id,
        )
        self.submit = to_streamed_response_wrapper(
            model_migration_replay_set.submit,
        )


class AsyncModelMigrationReplaySetResourceWithStreamingResponse:
    def __init__(self, model_migration_replay_set: AsyncModelMigrationReplaySetResource) -> None:
        self._model_migration_replay_set = model_migration_replay_set

        self.create = async_to_streamed_response_wrapper(
            model_migration_replay_set.create,
        )
        self.list = async_to_streamed_response_wrapper(
            model_migration_replay_set.list,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            model_migration_replay_set.get_by_id,
        )
        self.submit = async_to_streamed_response_wrapper(
            model_migration_replay_set.submit,
        )

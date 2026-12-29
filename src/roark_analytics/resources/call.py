# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable
from typing_extensions import Literal

import httpx

from ..types import (
    call_list_params,
    call_create_params,
    call_batch_delete_params,
    call_list_metrics_params,
    call_get_transcript_params,
    call_update_properties_params,
    call_append_tool_invocations_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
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
from ..types.call_list_response import CallListResponse
from ..types.call_create_response import CallCreateResponse
from ..types.call_delete_response import CallDeleteResponse
from ..types.call_get_cost_response import CallGetCostResponse
from ..types.call_get_by_id_response import CallGetByIDResponse
from ..types.call_batch_delete_response import CallBatchDeleteResponse
from ..types.call_list_metrics_response import CallListMetricsResponse
from ..types.call_get_transcript_response import CallGetTranscriptResponse
from ..types.call_update_properties_response import CallUpdatePropertiesResponse
from ..types.call_list_sentiment_runs_response import CallListSentimentRunsResponse
from ..types.call_append_tool_invocations_response import CallAppendToolInvocationsResponse

__all__ = ["CallResource", "AsyncCallResource"]


class CallResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CallResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return CallResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CallResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return CallResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        call_direction: Literal["INBOUND", "OUTBOUND"],
        interface_type: Literal["PHONE", "WEB"],
        recording_url: str,
        started_at: str,
        agent: Union[
            call_create_params.AgentIdentificationByRoarkID,
            call_create_params.AgentIdentificationByName,
            call_create_params.AgentIdentificationByCustomID,
        ]
        | Omit = omit,
        agents: List[
            Union[
                call_create_params.AgentIdentificationByRoarkID,
                call_create_params.AgentIdentificationByName,
                call_create_params.AgentIdentificationByCustomID,
            ]
        ]
        | Omit = omit,
        customer: call_create_params.Customer | Omit = omit,
        customers: Iterable[call_create_params.Customer] | Omit = omit,
        ended_status: Literal[
            "PARTICIPANTS_DID_NOT_SPEAK",
            "AGENT_DID_NOT_ANSWER",
            "AGENT_DID_NOT_SPEAK",
            "AGENT_STOPPED_SPEAKING",
            "AGENT_ENDED_CALL",
            "AGENT_SAID_END_CALL_PHRASE",
            "AGENT_TRANSFERRED_CALL",
            "AGENT_BUSY",
            "AGENT_ERROR",
            "CUSTOMER_ENDED_CALL",
            "VOICE_MAIL_REACHED",
            "SILENCE_TIME_OUT",
            "PHONE_CALL_PROVIDER_CONNECTION_ERROR",
            "CUSTOMER_DID_NOT_ANSWER",
            "CUSTOMER_DID_NOT_SPEAK",
            "CUSTOMER_STOPPED_SPEAKING",
            "CUSTOMER_BUSY",
            "DIAL_ERROR",
            "MAX_DURATION_REACHED",
            "UNKNOWN",
        ]
        | Omit = omit,
        external_id: str | Omit = omit,
        livekit_room_id: str | Omit = omit,
        properties: Dict[str, object] | Omit = omit,
        stereo_recording_url: str | Omit = omit,
        tool_invocations: Iterable[call_create_params.ToolInvocation] | Omit = omit,
        transcript: List[Union[call_create_params.TranscriptEntryAgent, call_create_params.TranscriptEntryCustomer]]
        | Omit = omit,
        vapi_call_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallCreateResponse:
        """
        Create a new call with recording, transcript, agents, and customers

        Args:
          call_direction: Direction of the call (INBOUND or OUTBOUND)

          interface_type: Interface type of the call (PHONE or WEB)

          recording_url: URL of source recording (must be an accessible WAV, MP3, MP4, or OGG file). Can
              be a signed URL.

          started_at: When the call started (ISO 8601 format)

          agent: Single agent participating in the call. Use this for simpler API when you have
              only one agent.

          agents: Agents participating in the call. Each agent requires identification and prompt
              information.

          customer: Single customer participating in the call. Use this for simpler API when you
              have only one customer.

          customers: Customers participating in the call.

          ended_status: High-level call end status, indicating how the call terminated

          external_id: A stable identifier from your own system (e.g. session ID, conversation ID) used
              to correlate this call with OpenTelemetry traces. Set the same value as a
              `roark.external_id` span or resource attribute on your traces and the matching
              trace will be linked automatically. Must be unique within a project.

          livekit_room_id: The LiveKit Cloud room ID to link this call with OpenTelemetry trace data from
              LiveKit. Used for matching calls with OTEL traces.

          properties: Custom properties to include with the call. These can be used for filtering and
              will show in the call details page

          stereo_recording_url: URL of source stereo recording. Must be accessible. Can be a signed URL.
              Supported formats: WAV, MP3, MP4, OGG.

          tool_invocations: List of tool invocations made during the call

          transcript: List of transcript entries made during the call

          vapi_call_id: The Vapi call ID (UUID) to link this call with OpenTelemetry trace data from
              Vapi. Used for matching calls with OTEL traces.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/call",
            body=maybe_transform(
                {
                    "call_direction": call_direction,
                    "interface_type": interface_type,
                    "recording_url": recording_url,
                    "started_at": started_at,
                    "agent": agent,
                    "agents": agents,
                    "customer": customer,
                    "customers": customers,
                    "ended_status": ended_status,
                    "external_id": external_id,
                    "livekit_room_id": livekit_room_id,
                    "properties": properties,
                    "stereo_recording_url": stereo_recording_url,
                    "tool_invocations": tool_invocations,
                    "transcript": transcript,
                    "vapi_call_id": vapi_call_id,
                },
                call_create_params.CallCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallCreateResponse,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        agent_id: str | Omit = omit,
        counted_in_results: Literal["true", "false"] | Omit = omit,
        exclude_hidden_runs: Literal["true", "false"] | Omit = omit,
        interface_type: str | Omit = omit,
        limit: int | Omit = omit,
        properties: Dict[str, call_list_params.Property] | Omit = omit,
        search_text: str | Omit = omit,
        simulation_run_plan_ids: str | Omit = omit,
        simulation_run_plan_job_id: str | Omit = omit,
        simulation_run_plan_job_ids: str | Omit = omit,
        sort_by: Literal["createdAt", "startedAt", "endedAt", "duration", "title", "status"] | Omit = omit,
        sort_direction: Literal["asc", "desc"] | Omit = omit,
        status: Literal["RINGING", "IN_PROGRESS", "ENDED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallListResponse:
        """Returns a paginated list of calls for the authenticated project.

        Pass agentId to
        keep calls for specific agents, or properties[agent_name][eq] when you only have
        the agent name. sortBy and sortDirection apply together with those filters.

        Args:
          after: Cursor for pagination - use the nextCursor value from a previous response

          agent_id: Calls that include any of these agents. One id, or several separated by commas,
              at most 100. A call with more than one agent matches when any of them is listed.
              An id that is not an agent on a call in this project matches nothing. Combines
              with the other filters, including sortBy and sortDirection.

          counted_in_results: true: only simulated calls their run's results count (not invalidated, for
              example because the agent never spoke). false: only the simulated calls the
              results leave out, each invalidated. Live calls, and calls removed from their
              run, match neither.

          exclude_hidden_runs: true: leave out calls from runs hidden from the runs list. Live calls stay in.
              false is the same as leaving it out.

          interface_type: Calls that came through any of these: PHONE, WEB or DEVICE, comma-separated

          limit: Maximum number of calls to return (default: 20, max: 100)

          properties: Filter on properties, one entry per property name.
              properties[<name>][exists]=true keeps calls that have the property set (whatever
              the value), properties[<name>][exists]=false keeps calls missing it (never sent,
              sent as null, or removed). properties[<name>][eq]=<value> keeps calls whose
              value equals it, ignoring case. agent_name and agent_id are built in and read
              the agents linked to the call, not a stored snapshot: agent_name matches an
              agent name, agent_id matches an agent id (a UUID). A call with several agents
              matches when any of them does. A custom property the project has never stored
              matches no calls under eq. Names match the way properties are stored, so
              planTier and plan_tier are one property, and agentName is agent_name. At most 20
              properties. A name taken by a built-in call filter, such as status, is rejected
              with 400. One operator per property.

          search_text: Search text to filter calls by title, summary, transcript, notes or call id. A
              phone number in any common format, such as (608) 813-8733 or +16088138733,
              matches the customer phone number on the call instead of the transcript. A
              search that takes too long returns 400 with code search_timeout: narrow the
              search text or add filters and try again.

          simulation_run_plan_ids: Calls from every run of any of these run plans, comma-separated, at most 100

          simulation_run_plan_job_id: Filter by simulation run plan job ID to get all calls from a specific simulation
              batch

          simulation_run_plan_job_ids: Calls from any of these simulation runs (run plan job ids), comma-separated, at
              most 100

          sort_by: Field to sort by (default: createdAt)

          sort_direction: Sort direction (default: desc)

          status: Filter by call status

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/call",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "agent_id": agent_id,
                        "counted_in_results": counted_in_results,
                        "exclude_hidden_runs": exclude_hidden_runs,
                        "interface_type": interface_type,
                        "limit": limit,
                        "properties": properties,
                        "search_text": search_text,
                        "simulation_run_plan_ids": simulation_run_plan_ids,
                        "simulation_run_plan_job_id": simulation_run_plan_job_id,
                        "simulation_run_plan_job_ids": simulation_run_plan_job_ids,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
                        "status": status,
                    },
                    call_list_params.CallListParams,
                ),
            ),
            cast_to=CallListResponse,
        )

    def delete(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallDeleteResponse:
        """Deletes a call by its ID.

        The call, its metrics and its analysis are hidden from
        every read, and any analysis still running on it is cancelled. Returns 404 when
        the call does not exist in this project or was already deleted.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._delete(
            f"/v1/call/{call_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallDeleteResponse,
        )

    def append_tool_invocations(
        self,
        call_id: str,
        *,
        tool_invocations: Iterable[call_append_tool_invocations_params.ToolInvocation],
        metrics: Iterable[call_append_tool_invocations_params.Metric] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallAppendToolInvocationsResponse:
        """
        Attach tool invocations that fired during a call to an already-existing call,
        asynchronously after the call was created. Use this when the tool-call data
        becomes available later than the call itself (e.g. a Roark simulation, or a call
        submitted via POST /v1/call before its tools were ready). Writes are idempotent:
        re-sending an invocation already present on the call (same tool name and timing)
        is skipped, so retries converge instead of double-counting. Optionally pass
        `metrics` to (re)score metrics over the newly attached tools, which triggers a
        billed metric collection job and requires the `metric:create` permission.

        Args:
          tool_invocations: Tool invocations that fired during the call, to attach to it. Max 500 per
              request. Re-sending an invocation already present on the call (same tool name
              and timing) is skipped, so retries are safe.

          metrics: Optional. Metric definitions to (re)score on this call after the tool
              invocations are attached, e.g. the Tool Invocation Analysis metrics. Triggers a
              metric collection job (billed, credit-gated) and requires the 'metric:create'
              permission. Omit to attach tools without scoring. Max 20.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._post(
            f"/v1/call/{call_id}/tool-invocations",
            body=maybe_transform(
                {
                    "tool_invocations": tool_invocations,
                    "metrics": metrics,
                },
                call_append_tool_invocations_params.CallAppendToolInvocationsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallAppendToolInvocationsResponse,
        )

    def batch_delete(
        self,
        *,
        call_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallBatchDeleteResponse:
        """Deletes up to 100 calls by ID in one request.

        Each deleted call, its metrics and
        its analysis are hidden from every read, and any analysis still running on it is
        cancelled. IDs that do not exist in this project, or were already deleted, are
        returned in notFoundCallIds and left untouched. The request succeeds even when
        none of the calls are found. IDs are returned lowercase, each once.

        Args:
          call_ids: IDs of the calls to delete, at most 100. Repeated IDs are counted once.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/call/batch-delete",
            body=maybe_transform({"call_ids": call_ids}, call_batch_delete_params.CallBatchDeleteParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallBatchDeleteResponse,
        )

    def get_by_id(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallGetByIDResponse:
        """
        Retrieve an existing call by its unique identifier

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._get(
            f"/v1/call/{call_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallGetByIDResponse,
        )

    def get_cost(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallGetCostResponse:
        """
        The billable spend attributed to one call, split by cost type, with every cost
        line behind it. Simulated calls include the costs their simulation incurred
        before the call connected. Amounts are billable spend only, in exact
        micro-dollars (`*UsdMicros`) and dollars (`*Usd`, for display). A simulated call
        invalidated because nobody spoke on it, or by an issue on Roark's side, is not
        charged: its total is 0 and it has no lines. Requires an API key with the
        `billing:read` permission.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._get(
            f"/v1/call/{call_id}/cost",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallGetCostResponse,
        )

    def get_transcript(
        self,
        call_id: str,
        *,
        source: Literal["ROARK_POST_CALL", "SIMULATION_AGENT_REALTIME", "CUSTOMER_AGENT_REALTIME"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallGetTranscriptResponse:
        """Fetch the full transcript for a specific call.

        Optionally specify a
        transcription source; otherwise the best available source is used automatically.

        Args:
          source: Transcription source to fetch. When omitted, uses the preferred source based on
              availability: CUSTOMER_AGENT_REALTIME > SIMULATION_AGENT_REALTIME >
              ROARK_POST_CALL

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._get(
            f"/v1/call/{call_id}/transcript",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"source": source}, call_get_transcript_params.CallGetTranscriptParams),
            ),
            cast_to=CallGetTranscriptResponse,
        )

    def list_metrics(
        self,
        call_id: str,
        *,
        flatten: str | Omit = omit,
        status: Literal["success", "all"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallListMetricsResponse:
        """
        Fetch all call-level metrics for a specific call, including both
        system-generated and custom metrics. Only returns rows from the **latest**
        metric-collection job per metric — if the same metric has been recomputed, prior
        runs are excluded and remain in the metric history. By default returns only
        successfully computed metrics; pass `?status=all` to also include rows that
        resolved as NOT_APPLICABLE / DATA_MISSING / ERROR (the `value` field is omitted
        on those entries — check `captureStatus`).

        Args:
          flatten: Whether to return a flat list instead of grouped by metric definition (default:
              false)

          status: Filter metrics by capture status. `success` (default) returns only successfully
              computed metrics — backwards-compatible with the historical behavior. `all` also
              returns NOT_APPLICABLE / DATA_MISSING / ERROR rows (with `value` omitted), so
              clients can distinguish "still computing" from "computed but no value" and exit
              retry loops correctly.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._get(
            f"/v1/call/{call_id}/metrics",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "flatten": flatten,
                        "status": status,
                    },
                    call_list_metrics_params.CallListMetricsParams,
                ),
            ),
            cast_to=CallListMetricsResponse,
        )

    def list_sentiment_runs(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallListSentimentRunsResponse:
        """
        Fetch detailed sentiment analysis results for a specific call, including
        emotional tone, key phrases, and sentiment scores.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._get(
            f"/v1/call/{call_id}/sentiment-run",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallListSentimentRunsResponse,
        )

    def update_properties(
        self,
        call_id: str,
        *,
        properties: Dict[str, Union[str, float, bool, None]],
        metrics: Iterable[call_update_properties_params.Metric] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallUpdatePropertiesResponse:
        """Add, overwrite or remove custom properties on an already-existing call.

        Use this
        for data that becomes available after the call was created, e.g. an outcome your
        system validates a few minutes later. Merge semantics: a value adds or
        overwrites the property, null removes it, and properties left out are untouched.
        The patch is applied whole or not at all: a property Roark sets itself, or a
        value whose type differs from the type the project already stores that property
        as, rejects the request with a 400 and nothing is written. A 409 means another
        request created one of the properties with a different value type at the same
        moment; nothing was written. Optionally pass `metrics` to (re)score metrics over
        the updated properties, which triggers a billed metric collection job and
        requires the `metric:create` permission.

        Args:
          properties: Properties to change on the call. A string, number or boolean value adds the
              property or overwrites it; null removes it. Properties left out are untouched.
              Keys are stored in snake_case, as on POST /v1/call. A property keeps the value
              type it was first stored with in the project, so a value of another type is
              rejected. Properties Roark sets itself (direction, duration_seconds, agent_id,
              ...) can't be changed. Max 100 per request.

          metrics: Optional. Metric definitions to (re)score on this call once the properties are
              written, e.g. metrics that read the call's properties. Triggers a metric
              collection job (billed, credit-gated) and requires the 'metric:create'
              permission. Omit to update properties without scoring. Max 20.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._patch(
            f"/v1/call/{call_id}/properties",
            body=maybe_transform(
                {
                    "properties": properties,
                    "metrics": metrics,
                },
                call_update_properties_params.CallUpdatePropertiesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallUpdatePropertiesResponse,
        )


class AsyncCallResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCallResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCallResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCallResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncCallResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        call_direction: Literal["INBOUND", "OUTBOUND"],
        interface_type: Literal["PHONE", "WEB"],
        recording_url: str,
        started_at: str,
        agent: Union[
            call_create_params.AgentIdentificationByRoarkID,
            call_create_params.AgentIdentificationByName,
            call_create_params.AgentIdentificationByCustomID,
        ]
        | Omit = omit,
        agents: List[
            Union[
                call_create_params.AgentIdentificationByRoarkID,
                call_create_params.AgentIdentificationByName,
                call_create_params.AgentIdentificationByCustomID,
            ]
        ]
        | Omit = omit,
        customer: call_create_params.Customer | Omit = omit,
        customers: Iterable[call_create_params.Customer] | Omit = omit,
        ended_status: Literal[
            "PARTICIPANTS_DID_NOT_SPEAK",
            "AGENT_DID_NOT_ANSWER",
            "AGENT_DID_NOT_SPEAK",
            "AGENT_STOPPED_SPEAKING",
            "AGENT_ENDED_CALL",
            "AGENT_SAID_END_CALL_PHRASE",
            "AGENT_TRANSFERRED_CALL",
            "AGENT_BUSY",
            "AGENT_ERROR",
            "CUSTOMER_ENDED_CALL",
            "VOICE_MAIL_REACHED",
            "SILENCE_TIME_OUT",
            "PHONE_CALL_PROVIDER_CONNECTION_ERROR",
            "CUSTOMER_DID_NOT_ANSWER",
            "CUSTOMER_DID_NOT_SPEAK",
            "CUSTOMER_STOPPED_SPEAKING",
            "CUSTOMER_BUSY",
            "DIAL_ERROR",
            "MAX_DURATION_REACHED",
            "UNKNOWN",
        ]
        | Omit = omit,
        external_id: str | Omit = omit,
        livekit_room_id: str | Omit = omit,
        properties: Dict[str, object] | Omit = omit,
        stereo_recording_url: str | Omit = omit,
        tool_invocations: Iterable[call_create_params.ToolInvocation] | Omit = omit,
        transcript: List[Union[call_create_params.TranscriptEntryAgent, call_create_params.TranscriptEntryCustomer]]
        | Omit = omit,
        vapi_call_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallCreateResponse:
        """
        Create a new call with recording, transcript, agents, and customers

        Args:
          call_direction: Direction of the call (INBOUND or OUTBOUND)

          interface_type: Interface type of the call (PHONE or WEB)

          recording_url: URL of source recording (must be an accessible WAV, MP3, MP4, or OGG file). Can
              be a signed URL.

          started_at: When the call started (ISO 8601 format)

          agent: Single agent participating in the call. Use this for simpler API when you have
              only one agent.

          agents: Agents participating in the call. Each agent requires identification and prompt
              information.

          customer: Single customer participating in the call. Use this for simpler API when you
              have only one customer.

          customers: Customers participating in the call.

          ended_status: High-level call end status, indicating how the call terminated

          external_id: A stable identifier from your own system (e.g. session ID, conversation ID) used
              to correlate this call with OpenTelemetry traces. Set the same value as a
              `roark.external_id` span or resource attribute on your traces and the matching
              trace will be linked automatically. Must be unique within a project.

          livekit_room_id: The LiveKit Cloud room ID to link this call with OpenTelemetry trace data from
              LiveKit. Used for matching calls with OTEL traces.

          properties: Custom properties to include with the call. These can be used for filtering and
              will show in the call details page

          stereo_recording_url: URL of source stereo recording. Must be accessible. Can be a signed URL.
              Supported formats: WAV, MP3, MP4, OGG.

          tool_invocations: List of tool invocations made during the call

          transcript: List of transcript entries made during the call

          vapi_call_id: The Vapi call ID (UUID) to link this call with OpenTelemetry trace data from
              Vapi. Used for matching calls with OTEL traces.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/call",
            body=await async_maybe_transform(
                {
                    "call_direction": call_direction,
                    "interface_type": interface_type,
                    "recording_url": recording_url,
                    "started_at": started_at,
                    "agent": agent,
                    "agents": agents,
                    "customer": customer,
                    "customers": customers,
                    "ended_status": ended_status,
                    "external_id": external_id,
                    "livekit_room_id": livekit_room_id,
                    "properties": properties,
                    "stereo_recording_url": stereo_recording_url,
                    "tool_invocations": tool_invocations,
                    "transcript": transcript,
                    "vapi_call_id": vapi_call_id,
                },
                call_create_params.CallCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallCreateResponse,
        )

    async def list(
        self,
        *,
        after: str | Omit = omit,
        agent_id: str | Omit = omit,
        counted_in_results: Literal["true", "false"] | Omit = omit,
        exclude_hidden_runs: Literal["true", "false"] | Omit = omit,
        interface_type: str | Omit = omit,
        limit: int | Omit = omit,
        properties: Dict[str, call_list_params.Property] | Omit = omit,
        search_text: str | Omit = omit,
        simulation_run_plan_ids: str | Omit = omit,
        simulation_run_plan_job_id: str | Omit = omit,
        simulation_run_plan_job_ids: str | Omit = omit,
        sort_by: Literal["createdAt", "startedAt", "endedAt", "duration", "title", "status"] | Omit = omit,
        sort_direction: Literal["asc", "desc"] | Omit = omit,
        status: Literal["RINGING", "IN_PROGRESS", "ENDED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallListResponse:
        """Returns a paginated list of calls for the authenticated project.

        Pass agentId to
        keep calls for specific agents, or properties[agent_name][eq] when you only have
        the agent name. sortBy and sortDirection apply together with those filters.

        Args:
          after: Cursor for pagination - use the nextCursor value from a previous response

          agent_id: Calls that include any of these agents. One id, or several separated by commas,
              at most 100. A call with more than one agent matches when any of them is listed.
              An id that is not an agent on a call in this project matches nothing. Combines
              with the other filters, including sortBy and sortDirection.

          counted_in_results: true: only simulated calls their run's results count (not invalidated, for
              example because the agent never spoke). false: only the simulated calls the
              results leave out, each invalidated. Live calls, and calls removed from their
              run, match neither.

          exclude_hidden_runs: true: leave out calls from runs hidden from the runs list. Live calls stay in.
              false is the same as leaving it out.

          interface_type: Calls that came through any of these: PHONE, WEB or DEVICE, comma-separated

          limit: Maximum number of calls to return (default: 20, max: 100)

          properties: Filter on properties, one entry per property name.
              properties[<name>][exists]=true keeps calls that have the property set (whatever
              the value), properties[<name>][exists]=false keeps calls missing it (never sent,
              sent as null, or removed). properties[<name>][eq]=<value> keeps calls whose
              value equals it, ignoring case. agent_name and agent_id are built in and read
              the agents linked to the call, not a stored snapshot: agent_name matches an
              agent name, agent_id matches an agent id (a UUID). A call with several agents
              matches when any of them does. A custom property the project has never stored
              matches no calls under eq. Names match the way properties are stored, so
              planTier and plan_tier are one property, and agentName is agent_name. At most 20
              properties. A name taken by a built-in call filter, such as status, is rejected
              with 400. One operator per property.

          search_text: Search text to filter calls by title, summary, transcript, notes or call id. A
              phone number in any common format, such as (608) 813-8733 or +16088138733,
              matches the customer phone number on the call instead of the transcript. A
              search that takes too long returns 400 with code search_timeout: narrow the
              search text or add filters and try again.

          simulation_run_plan_ids: Calls from every run of any of these run plans, comma-separated, at most 100

          simulation_run_plan_job_id: Filter by simulation run plan job ID to get all calls from a specific simulation
              batch

          simulation_run_plan_job_ids: Calls from any of these simulation runs (run plan job ids), comma-separated, at
              most 100

          sort_by: Field to sort by (default: createdAt)

          sort_direction: Sort direction (default: desc)

          status: Filter by call status

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/call",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "agent_id": agent_id,
                        "counted_in_results": counted_in_results,
                        "exclude_hidden_runs": exclude_hidden_runs,
                        "interface_type": interface_type,
                        "limit": limit,
                        "properties": properties,
                        "search_text": search_text,
                        "simulation_run_plan_ids": simulation_run_plan_ids,
                        "simulation_run_plan_job_id": simulation_run_plan_job_id,
                        "simulation_run_plan_job_ids": simulation_run_plan_job_ids,
                        "sort_by": sort_by,
                        "sort_direction": sort_direction,
                        "status": status,
                    },
                    call_list_params.CallListParams,
                ),
            ),
            cast_to=CallListResponse,
        )

    async def delete(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallDeleteResponse:
        """Deletes a call by its ID.

        The call, its metrics and its analysis are hidden from
        every read, and any analysis still running on it is cancelled. Returns 404 when
        the call does not exist in this project or was already deleted.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._delete(
            f"/v1/call/{call_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallDeleteResponse,
        )

    async def append_tool_invocations(
        self,
        call_id: str,
        *,
        tool_invocations: Iterable[call_append_tool_invocations_params.ToolInvocation],
        metrics: Iterable[call_append_tool_invocations_params.Metric] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallAppendToolInvocationsResponse:
        """
        Attach tool invocations that fired during a call to an already-existing call,
        asynchronously after the call was created. Use this when the tool-call data
        becomes available later than the call itself (e.g. a Roark simulation, or a call
        submitted via POST /v1/call before its tools were ready). Writes are idempotent:
        re-sending an invocation already present on the call (same tool name and timing)
        is skipped, so retries converge instead of double-counting. Optionally pass
        `metrics` to (re)score metrics over the newly attached tools, which triggers a
        billed metric collection job and requires the `metric:create` permission.

        Args:
          tool_invocations: Tool invocations that fired during the call, to attach to it. Max 500 per
              request. Re-sending an invocation already present on the call (same tool name
              and timing) is skipped, so retries are safe.

          metrics: Optional. Metric definitions to (re)score on this call after the tool
              invocations are attached, e.g. the Tool Invocation Analysis metrics. Triggers a
              metric collection job (billed, credit-gated) and requires the 'metric:create'
              permission. Omit to attach tools without scoring. Max 20.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._post(
            f"/v1/call/{call_id}/tool-invocations",
            body=await async_maybe_transform(
                {
                    "tool_invocations": tool_invocations,
                    "metrics": metrics,
                },
                call_append_tool_invocations_params.CallAppendToolInvocationsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallAppendToolInvocationsResponse,
        )

    async def batch_delete(
        self,
        *,
        call_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallBatchDeleteResponse:
        """Deletes up to 100 calls by ID in one request.

        Each deleted call, its metrics and
        its analysis are hidden from every read, and any analysis still running on it is
        cancelled. IDs that do not exist in this project, or were already deleted, are
        returned in notFoundCallIds and left untouched. The request succeeds even when
        none of the calls are found. IDs are returned lowercase, each once.

        Args:
          call_ids: IDs of the calls to delete, at most 100. Repeated IDs are counted once.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/call/batch-delete",
            body=await async_maybe_transform({"call_ids": call_ids}, call_batch_delete_params.CallBatchDeleteParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallBatchDeleteResponse,
        )

    async def get_by_id(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallGetByIDResponse:
        """
        Retrieve an existing call by its unique identifier

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._get(
            f"/v1/call/{call_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallGetByIDResponse,
        )

    async def get_cost(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallGetCostResponse:
        """
        The billable spend attributed to one call, split by cost type, with every cost
        line behind it. Simulated calls include the costs their simulation incurred
        before the call connected. Amounts are billable spend only, in exact
        micro-dollars (`*UsdMicros`) and dollars (`*Usd`, for display). A simulated call
        invalidated because nobody spoke on it, or by an issue on Roark's side, is not
        charged: its total is 0 and it has no lines. Requires an API key with the
        `billing:read` permission.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._get(
            f"/v1/call/{call_id}/cost",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallGetCostResponse,
        )

    async def get_transcript(
        self,
        call_id: str,
        *,
        source: Literal["ROARK_POST_CALL", "SIMULATION_AGENT_REALTIME", "CUSTOMER_AGENT_REALTIME"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallGetTranscriptResponse:
        """Fetch the full transcript for a specific call.

        Optionally specify a
        transcription source; otherwise the best available source is used automatically.

        Args:
          source: Transcription source to fetch. When omitted, uses the preferred source based on
              availability: CUSTOMER_AGENT_REALTIME > SIMULATION_AGENT_REALTIME >
              ROARK_POST_CALL

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._get(
            f"/v1/call/{call_id}/transcript",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"source": source}, call_get_transcript_params.CallGetTranscriptParams
                ),
            ),
            cast_to=CallGetTranscriptResponse,
        )

    async def list_metrics(
        self,
        call_id: str,
        *,
        flatten: str | Omit = omit,
        status: Literal["success", "all"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallListMetricsResponse:
        """
        Fetch all call-level metrics for a specific call, including both
        system-generated and custom metrics. Only returns rows from the **latest**
        metric-collection job per metric — if the same metric has been recomputed, prior
        runs are excluded and remain in the metric history. By default returns only
        successfully computed metrics; pass `?status=all` to also include rows that
        resolved as NOT_APPLICABLE / DATA_MISSING / ERROR (the `value` field is omitted
        on those entries — check `captureStatus`).

        Args:
          flatten: Whether to return a flat list instead of grouped by metric definition (default:
              false)

          status: Filter metrics by capture status. `success` (default) returns only successfully
              computed metrics — backwards-compatible with the historical behavior. `all` also
              returns NOT_APPLICABLE / DATA_MISSING / ERROR rows (with `value` omitted), so
              clients can distinguish "still computing" from "computed but no value" and exit
              retry loops correctly.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._get(
            f"/v1/call/{call_id}/metrics",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "flatten": flatten,
                        "status": status,
                    },
                    call_list_metrics_params.CallListMetricsParams,
                ),
            ),
            cast_to=CallListMetricsResponse,
        )

    async def list_sentiment_runs(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallListSentimentRunsResponse:
        """
        Fetch detailed sentiment analysis results for a specific call, including
        emotional tone, key phrases, and sentiment scores.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._get(
            f"/v1/call/{call_id}/sentiment-run",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallListSentimentRunsResponse,
        )

    async def update_properties(
        self,
        call_id: str,
        *,
        properties: Dict[str, Union[str, float, bool, None]],
        metrics: Iterable[call_update_properties_params.Metric] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CallUpdatePropertiesResponse:
        """Add, overwrite or remove custom properties on an already-existing call.

        Use this
        for data that becomes available after the call was created, e.g. an outcome your
        system validates a few minutes later. Merge semantics: a value adds or
        overwrites the property, null removes it, and properties left out are untouched.
        The patch is applied whole or not at all: a property Roark sets itself, or a
        value whose type differs from the type the project already stores that property
        as, rejects the request with a 400 and nothing is written. A 409 means another
        request created one of the properties with a different value type at the same
        moment; nothing was written. Optionally pass `metrics` to (re)score metrics over
        the updated properties, which triggers a billed metric collection job and
        requires the `metric:create` permission.

        Args:
          properties: Properties to change on the call. A string, number or boolean value adds the
              property or overwrites it; null removes it. Properties left out are untouched.
              Keys are stored in snake_case, as on POST /v1/call. A property keeps the value
              type it was first stored with in the project, so a value of another type is
              rejected. Properties Roark sets itself (direction, duration_seconds, agent_id,
              ...) can't be changed. Max 100 per request.

          metrics: Optional. Metric definitions to (re)score on this call once the properties are
              written, e.g. metrics that read the call's properties. Triggers a metric
              collection job (billed, credit-gated) and requires the 'metric:create'
              permission. Omit to update properties without scoring. Max 20.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._patch(
            f"/v1/call/{call_id}/properties",
            body=await async_maybe_transform(
                {
                    "properties": properties,
                    "metrics": metrics,
                },
                call_update_properties_params.CallUpdatePropertiesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CallUpdatePropertiesResponse,
        )


class CallResourceWithRawResponse:
    def __init__(self, call: CallResource) -> None:
        self._call = call

        self.create = to_raw_response_wrapper(
            call.create,
        )
        self.list = to_raw_response_wrapper(
            call.list,
        )
        self.delete = to_raw_response_wrapper(
            call.delete,
        )
        self.append_tool_invocations = to_raw_response_wrapper(
            call.append_tool_invocations,
        )
        self.batch_delete = to_raw_response_wrapper(
            call.batch_delete,
        )
        self.get_by_id = to_raw_response_wrapper(
            call.get_by_id,
        )
        self.get_cost = to_raw_response_wrapper(
            call.get_cost,
        )
        self.get_transcript = to_raw_response_wrapper(
            call.get_transcript,
        )
        self.list_metrics = to_raw_response_wrapper(
            call.list_metrics,
        )
        self.list_sentiment_runs = to_raw_response_wrapper(
            call.list_sentiment_runs,
        )
        self.update_properties = to_raw_response_wrapper(
            call.update_properties,
        )


class AsyncCallResourceWithRawResponse:
    def __init__(self, call: AsyncCallResource) -> None:
        self._call = call

        self.create = async_to_raw_response_wrapper(
            call.create,
        )
        self.list = async_to_raw_response_wrapper(
            call.list,
        )
        self.delete = async_to_raw_response_wrapper(
            call.delete,
        )
        self.append_tool_invocations = async_to_raw_response_wrapper(
            call.append_tool_invocations,
        )
        self.batch_delete = async_to_raw_response_wrapper(
            call.batch_delete,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            call.get_by_id,
        )
        self.get_cost = async_to_raw_response_wrapper(
            call.get_cost,
        )
        self.get_transcript = async_to_raw_response_wrapper(
            call.get_transcript,
        )
        self.list_metrics = async_to_raw_response_wrapper(
            call.list_metrics,
        )
        self.list_sentiment_runs = async_to_raw_response_wrapper(
            call.list_sentiment_runs,
        )
        self.update_properties = async_to_raw_response_wrapper(
            call.update_properties,
        )


class CallResourceWithStreamingResponse:
    def __init__(self, call: CallResource) -> None:
        self._call = call

        self.create = to_streamed_response_wrapper(
            call.create,
        )
        self.list = to_streamed_response_wrapper(
            call.list,
        )
        self.delete = to_streamed_response_wrapper(
            call.delete,
        )
        self.append_tool_invocations = to_streamed_response_wrapper(
            call.append_tool_invocations,
        )
        self.batch_delete = to_streamed_response_wrapper(
            call.batch_delete,
        )
        self.get_by_id = to_streamed_response_wrapper(
            call.get_by_id,
        )
        self.get_cost = to_streamed_response_wrapper(
            call.get_cost,
        )
        self.get_transcript = to_streamed_response_wrapper(
            call.get_transcript,
        )
        self.list_metrics = to_streamed_response_wrapper(
            call.list_metrics,
        )
        self.list_sentiment_runs = to_streamed_response_wrapper(
            call.list_sentiment_runs,
        )
        self.update_properties = to_streamed_response_wrapper(
            call.update_properties,
        )


class AsyncCallResourceWithStreamingResponse:
    def __init__(self, call: AsyncCallResource) -> None:
        self._call = call

        self.create = async_to_streamed_response_wrapper(
            call.create,
        )
        self.list = async_to_streamed_response_wrapper(
            call.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            call.delete,
        )
        self.append_tool_invocations = async_to_streamed_response_wrapper(
            call.append_tool_invocations,
        )
        self.batch_delete = async_to_streamed_response_wrapper(
            call.batch_delete,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            call.get_by_id,
        )
        self.get_cost = async_to_streamed_response_wrapper(
            call.get_cost,
        )
        self.get_transcript = async_to_streamed_response_wrapper(
            call.get_transcript,
        )
        self.list_metrics = async_to_streamed_response_wrapper(
            call.list_metrics,
        )
        self.list_sentiment_runs = async_to_streamed_response_wrapper(
            call.list_sentiment_runs,
        )
        self.update_properties = async_to_streamed_response_wrapper(
            call.update_properties,
        )

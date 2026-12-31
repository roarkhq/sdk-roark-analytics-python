# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Optional
from typing_extensions import Literal

import httpx

from ..types import (
    simulation_tool_fixture_list_params,
    simulation_tool_fixture_create_params,
    simulation_tool_fixture_update_params,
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
from ..types.simulation_tool_fixture_list_response import SimulationToolFixtureListResponse
from ..types.simulation_tool_fixture_create_response import SimulationToolFixtureCreateResponse
from ..types.simulation_tool_fixture_delete_response import SimulationToolFixtureDeleteResponse
from ..types.simulation_tool_fixture_update_response import SimulationToolFixtureUpdateResponse

__all__ = ["SimulationToolFixtureResource", "AsyncSimulationToolFixtureResource"]


class SimulationToolFixtureResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SimulationToolFixtureResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return SimulationToolFixtureResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SimulationToolFixtureResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return SimulationToolFixtureResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        tool_name: str,
        agent_id: str | Omit = omit,
        argument_match: Dict[str, Union[str, float, bool, None]] | Omit = omit,
        customer_flow_id: str | Omit = omit,
        customer_flow_variant_id: str | Omit = omit,
        description: str | Omit = omit,
        enabled: bool | Omit = omit,
        message: str | Omit = omit,
        outcome: Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"] | Omit = omit,
        response: object | Omit = omit,
        responses: List[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationToolFixtureCreateResponse:
        """
        Create-or-replace by scope: one fixture per (tool, argument match) for every
        test, plus one per (tool, argument match) for a flow variant, for a flow, and
        for an agent whose device brings the tool. Setting the same scope twice replaces
        the response, so CI can apply fixtures idempotently. During Roark test calls the
        tool answers with the fixture verbatim instead of generating a response; real
        callers are never affected. The narrower scope is tried first: variant, flow,
        agent, then the tool itself, and within a scope the fixture whose
        `argumentMatch` names the most arguments wins. With `responses`, the fixture
        answers its calls within one simulation in order. With an `outcome` other than
        ANSWERS the tool fails, says nothing in time, or cannot be reached. An agent
        hosted on Roark uses the fixtures of a tool that is mocked in tests (`inTests`
        on the tool).

        Args:
          tool_name: The tool this fixture answers for.

          agent_id: Answer for a tool the device of this agent brings (see
              `/v1/agent/{agentId}/device-tool-list`). `toolName` is the name the device
              sends.

          argument_match: Answer only calls carrying these argument values. Part of the fixture identity:
              one tool can have a fixture per match, and the one naming the most arguments
              wins. Omit to answer any call.

          customer_flow_id: Answer in every variant of one flow. An agent hosted on Roark never really calls
              a tool the flow has an answer for, whatever the tool does in other tests.

          customer_flow_variant_id: Pin the fixture to one flow variant (scenario). Set at most one of
              `customerFlowVariantId`, `customerFlowId` and `agentId`; with none of them it
              answers in every test. The narrower one is tried first: variant, flow, agent,
              then the tool itself.

          description: Why this fixture exists.

          enabled: Defaults to true.

          message: Why the tool failed, as the agent is told. Only with the outcome FAILS.

          outcome: Defaults to ANSWERS.

          response: The exact JSON to return: on every call, or after `responses` is used up.
              Defaults to the last of `responses`. One of the two is required, unless
              `outcome` is something other than ANSWERS: then neither is allowed.

          responses: Answers for the fixture's 1st, 2nd, ... call within one simulation, in order, to
              test a retry or a changed state (no slot, then a slot). Calls answered this way
              are never treated as retries.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/simulation/tool-fixture",
            body=maybe_transform(
                {
                    "tool_name": tool_name,
                    "agent_id": agent_id,
                    "argument_match": argument_match,
                    "customer_flow_id": customer_flow_id,
                    "customer_flow_variant_id": customer_flow_variant_id,
                    "description": description,
                    "enabled": enabled,
                    "message": message,
                    "outcome": outcome,
                    "response": response,
                    "responses": responses,
                },
                simulation_tool_fixture_create_params.SimulationToolFixtureCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationToolFixtureCreateResponse,
        )

    def update(
        self,
        fixture_id: str,
        *,
        description: Optional[str] | Omit = omit,
        enabled: bool | Omit = omit,
        message: Optional[str] | Omit = omit,
        outcome: Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"] | Omit = omit,
        response: object | Omit = omit,
        responses: Optional[List[object]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationToolFixtureUpdateResponse:
        """
        Change the response, the answers in order, the outcome and its message, the
        description, or the enabled state of an existing fixture.

        Args:
          message: Why the tool failed, as the agent is told. Only with the outcome FAILS.

          outcome: Anything other than ANSWERS removes the response and the answers in order. Going
              back to ANSWERS needs a `response` or `responses`.

          responses: Answers in order; null removes them so `response` answers every call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not fixture_id:
            raise ValueError(f"Expected a non-empty value for `fixture_id` but received {fixture_id!r}")
        return self._put(
            f"/v1/simulation/tool-fixture/{fixture_id}",
            body=maybe_transform(
                {
                    "description": description,
                    "enabled": enabled,
                    "message": message,
                    "outcome": outcome,
                    "response": response,
                    "responses": responses,
                },
                simulation_tool_fixture_update_params.SimulationToolFixtureUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationToolFixtureUpdateResponse,
        )

    def list(
        self,
        *,
        tool_name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationToolFixtureListResponse:
        """
        All deterministic tool responses configured for this project, optionally
        filtered by tool.

        Args:
          tool_name: Only fixtures for this tool.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/simulation/tool-fixture",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"tool_name": tool_name}, simulation_tool_fixture_list_params.SimulationToolFixtureListParams
                ),
            ),
            cast_to=SimulationToolFixtureListResponse,
        )

    def delete(
        self,
        fixture_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationToolFixtureDeleteResponse:
        """The tool goes back to its other fixtures in test calls.

        With none left, an agent
        you host gets scenario-aware generated responses, and a mocked tool of an agent
        hosted on Roark answers 'Done.'.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not fixture_id:
            raise ValueError(f"Expected a non-empty value for `fixture_id` but received {fixture_id!r}")
        return self._delete(
            f"/v1/simulation/tool-fixture/{fixture_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationToolFixtureDeleteResponse,
        )


class AsyncSimulationToolFixtureResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSimulationToolFixtureResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSimulationToolFixtureResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSimulationToolFixtureResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncSimulationToolFixtureResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        tool_name: str,
        agent_id: str | Omit = omit,
        argument_match: Dict[str, Union[str, float, bool, None]] | Omit = omit,
        customer_flow_id: str | Omit = omit,
        customer_flow_variant_id: str | Omit = omit,
        description: str | Omit = omit,
        enabled: bool | Omit = omit,
        message: str | Omit = omit,
        outcome: Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"] | Omit = omit,
        response: object | Omit = omit,
        responses: List[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationToolFixtureCreateResponse:
        """
        Create-or-replace by scope: one fixture per (tool, argument match) for every
        test, plus one per (tool, argument match) for a flow variant, for a flow, and
        for an agent whose device brings the tool. Setting the same scope twice replaces
        the response, so CI can apply fixtures idempotently. During Roark test calls the
        tool answers with the fixture verbatim instead of generating a response; real
        callers are never affected. The narrower scope is tried first: variant, flow,
        agent, then the tool itself, and within a scope the fixture whose
        `argumentMatch` names the most arguments wins. With `responses`, the fixture
        answers its calls within one simulation in order. With an `outcome` other than
        ANSWERS the tool fails, says nothing in time, or cannot be reached. An agent
        hosted on Roark uses the fixtures of a tool that is mocked in tests (`inTests`
        on the tool).

        Args:
          tool_name: The tool this fixture answers for.

          agent_id: Answer for a tool the device of this agent brings (see
              `/v1/agent/{agentId}/device-tool-list`). `toolName` is the name the device
              sends.

          argument_match: Answer only calls carrying these argument values. Part of the fixture identity:
              one tool can have a fixture per match, and the one naming the most arguments
              wins. Omit to answer any call.

          customer_flow_id: Answer in every variant of one flow. An agent hosted on Roark never really calls
              a tool the flow has an answer for, whatever the tool does in other tests.

          customer_flow_variant_id: Pin the fixture to one flow variant (scenario). Set at most one of
              `customerFlowVariantId`, `customerFlowId` and `agentId`; with none of them it
              answers in every test. The narrower one is tried first: variant, flow, agent,
              then the tool itself.

          description: Why this fixture exists.

          enabled: Defaults to true.

          message: Why the tool failed, as the agent is told. Only with the outcome FAILS.

          outcome: Defaults to ANSWERS.

          response: The exact JSON to return: on every call, or after `responses` is used up.
              Defaults to the last of `responses`. One of the two is required, unless
              `outcome` is something other than ANSWERS: then neither is allowed.

          responses: Answers for the fixture's 1st, 2nd, ... call within one simulation, in order, to
              test a retry or a changed state (no slot, then a slot). Calls answered this way
              are never treated as retries.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/simulation/tool-fixture",
            body=await async_maybe_transform(
                {
                    "tool_name": tool_name,
                    "agent_id": agent_id,
                    "argument_match": argument_match,
                    "customer_flow_id": customer_flow_id,
                    "customer_flow_variant_id": customer_flow_variant_id,
                    "description": description,
                    "enabled": enabled,
                    "message": message,
                    "outcome": outcome,
                    "response": response,
                    "responses": responses,
                },
                simulation_tool_fixture_create_params.SimulationToolFixtureCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationToolFixtureCreateResponse,
        )

    async def update(
        self,
        fixture_id: str,
        *,
        description: Optional[str] | Omit = omit,
        enabled: bool | Omit = omit,
        message: Optional[str] | Omit = omit,
        outcome: Literal["ANSWERS", "FAILS", "NO_ANSWER", "NOT_CONNECTED"] | Omit = omit,
        response: object | Omit = omit,
        responses: Optional[List[object]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationToolFixtureUpdateResponse:
        """
        Change the response, the answers in order, the outcome and its message, the
        description, or the enabled state of an existing fixture.

        Args:
          message: Why the tool failed, as the agent is told. Only with the outcome FAILS.

          outcome: Anything other than ANSWERS removes the response and the answers in order. Going
              back to ANSWERS needs a `response` or `responses`.

          responses: Answers in order; null removes them so `response` answers every call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not fixture_id:
            raise ValueError(f"Expected a non-empty value for `fixture_id` but received {fixture_id!r}")
        return await self._put(
            f"/v1/simulation/tool-fixture/{fixture_id}",
            body=await async_maybe_transform(
                {
                    "description": description,
                    "enabled": enabled,
                    "message": message,
                    "outcome": outcome,
                    "response": response,
                    "responses": responses,
                },
                simulation_tool_fixture_update_params.SimulationToolFixtureUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationToolFixtureUpdateResponse,
        )

    async def list(
        self,
        *,
        tool_name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationToolFixtureListResponse:
        """
        All deterministic tool responses configured for this project, optionally
        filtered by tool.

        Args:
          tool_name: Only fixtures for this tool.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/simulation/tool-fixture",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"tool_name": tool_name}, simulation_tool_fixture_list_params.SimulationToolFixtureListParams
                ),
            ),
            cast_to=SimulationToolFixtureListResponse,
        )

    async def delete(
        self,
        fixture_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationToolFixtureDeleteResponse:
        """The tool goes back to its other fixtures in test calls.

        With none left, an agent
        you host gets scenario-aware generated responses, and a mocked tool of an agent
        hosted on Roark answers 'Done.'.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not fixture_id:
            raise ValueError(f"Expected a non-empty value for `fixture_id` but received {fixture_id!r}")
        return await self._delete(
            f"/v1/simulation/tool-fixture/{fixture_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationToolFixtureDeleteResponse,
        )


class SimulationToolFixtureResourceWithRawResponse:
    def __init__(self, simulation_tool_fixture: SimulationToolFixtureResource) -> None:
        self._simulation_tool_fixture = simulation_tool_fixture

        self.create = to_raw_response_wrapper(
            simulation_tool_fixture.create,
        )
        self.update = to_raw_response_wrapper(
            simulation_tool_fixture.update,
        )
        self.list = to_raw_response_wrapper(
            simulation_tool_fixture.list,
        )
        self.delete = to_raw_response_wrapper(
            simulation_tool_fixture.delete,
        )


class AsyncSimulationToolFixtureResourceWithRawResponse:
    def __init__(self, simulation_tool_fixture: AsyncSimulationToolFixtureResource) -> None:
        self._simulation_tool_fixture = simulation_tool_fixture

        self.create = async_to_raw_response_wrapper(
            simulation_tool_fixture.create,
        )
        self.update = async_to_raw_response_wrapper(
            simulation_tool_fixture.update,
        )
        self.list = async_to_raw_response_wrapper(
            simulation_tool_fixture.list,
        )
        self.delete = async_to_raw_response_wrapper(
            simulation_tool_fixture.delete,
        )


class SimulationToolFixtureResourceWithStreamingResponse:
    def __init__(self, simulation_tool_fixture: SimulationToolFixtureResource) -> None:
        self._simulation_tool_fixture = simulation_tool_fixture

        self.create = to_streamed_response_wrapper(
            simulation_tool_fixture.create,
        )
        self.update = to_streamed_response_wrapper(
            simulation_tool_fixture.update,
        )
        self.list = to_streamed_response_wrapper(
            simulation_tool_fixture.list,
        )
        self.delete = to_streamed_response_wrapper(
            simulation_tool_fixture.delete,
        )


class AsyncSimulationToolFixtureResourceWithStreamingResponse:
    def __init__(self, simulation_tool_fixture: AsyncSimulationToolFixtureResource) -> None:
        self._simulation_tool_fixture = simulation_tool_fixture

        self.create = async_to_streamed_response_wrapper(
            simulation_tool_fixture.create,
        )
        self.update = async_to_streamed_response_wrapper(
            simulation_tool_fixture.update,
        )
        self.list = async_to_streamed_response_wrapper(
            simulation_tool_fixture.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            simulation_tool_fixture.delete,
        )

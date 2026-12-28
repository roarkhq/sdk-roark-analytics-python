# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from .._types import Body, Query, Headers, NotGiven, not_given
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.agent_autoimprove_suite_get_response import AgentAutoimproveSuiteGetResponse

__all__ = ["AgentAutoimproveSuiteResource", "AsyncAgentAutoimproveSuiteResource"]


class AgentAutoimproveSuiteResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AgentAutoimproveSuiteResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AgentAutoimproveSuiteResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentAutoimproveSuiteResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AgentAutoimproveSuiteResourceWithStreamingResponse(self)

    def get(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentAutoimproveSuiteGetResponse:
        """
        The test cases Roark runs before it offers an Autoimprove job, so a job cannot
        break what earlier jobs repaired: each case with its checks, its issue's
        severity and its last result, and the suite's latest changes with the reason for
        each. Roark keeps the suite; it cannot be changed through the API. Needs the
        `agent:read`, `issue:read`, `metric:read` and `simulation:read` permissions.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            f"/v1/agent/{agent_id}/autoimprove-suite",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentAutoimproveSuiteGetResponse,
        )


class AsyncAgentAutoimproveSuiteResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAgentAutoimproveSuiteResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentAutoimproveSuiteResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentAutoimproveSuiteResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncAgentAutoimproveSuiteResourceWithStreamingResponse(self)

    async def get(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentAutoimproveSuiteGetResponse:
        """
        The test cases Roark runs before it offers an Autoimprove job, so a job cannot
        break what earlier jobs repaired: each case with its checks, its issue's
        severity and its last result, and the suite's latest changes with the reason for
        each. Roark keeps the suite; it cannot be changed through the API. Needs the
        `agent:read`, `issue:read`, `metric:read` and `simulation:read` permissions.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            f"/v1/agent/{agent_id}/autoimprove-suite",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentAutoimproveSuiteGetResponse,
        )


class AgentAutoimproveSuiteResourceWithRawResponse:
    def __init__(self, agent_autoimprove_suite: AgentAutoimproveSuiteResource) -> None:
        self._agent_autoimprove_suite = agent_autoimprove_suite

        self.get = to_raw_response_wrapper(
            agent_autoimprove_suite.get,
        )


class AsyncAgentAutoimproveSuiteResourceWithRawResponse:
    def __init__(self, agent_autoimprove_suite: AsyncAgentAutoimproveSuiteResource) -> None:
        self._agent_autoimprove_suite = agent_autoimprove_suite

        self.get = async_to_raw_response_wrapper(
            agent_autoimprove_suite.get,
        )


class AgentAutoimproveSuiteResourceWithStreamingResponse:
    def __init__(self, agent_autoimprove_suite: AgentAutoimproveSuiteResource) -> None:
        self._agent_autoimprove_suite = agent_autoimprove_suite

        self.get = to_streamed_response_wrapper(
            agent_autoimprove_suite.get,
        )


class AsyncAgentAutoimproveSuiteResourceWithStreamingResponse:
    def __init__(self, agent_autoimprove_suite: AsyncAgentAutoimproveSuiteResource) -> None:
        self._agent_autoimprove_suite = agent_autoimprove_suite

        self.get = async_to_streamed_response_wrapper(
            agent_autoimprove_suite.get,
        )

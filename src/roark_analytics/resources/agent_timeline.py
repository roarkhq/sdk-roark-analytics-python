# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..types import agent_timeline_get_params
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
from ..types.agent_timeline_get_response import AgentTimelineGetResponse

__all__ = ["AgentTimelineResource", "AsyncAgentTimelineResource"]


class AgentTimelineResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AgentTimelineResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AgentTimelineResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentTimelineResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AgentTimelineResourceWithStreamingResponse(self)

    def get(
        self,
        agent_id: str,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentTimelineGetResponse:
        """
        What is running on an agent, what is planned and what has finished: test setups,
        fixes, simulation runs, reports, issues, published versions and metric policies.
        `limit` and `after` page through `recent`; `nowAndNext` is returned whole. Needs
        the `agent:read`, `issue:read`, `metric:read` and `simulation:read` permissions.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            f"/v1/agent/{agent_id}/timeline",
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
                    agent_timeline_get_params.AgentTimelineGetParams,
                ),
            ),
            cast_to=AgentTimelineGetResponse,
        )


class AsyncAgentTimelineResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAgentTimelineResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentTimelineResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentTimelineResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncAgentTimelineResourceWithStreamingResponse(self)

    async def get(
        self,
        agent_id: str,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentTimelineGetResponse:
        """
        What is running on an agent, what is planned and what has finished: test setups,
        fixes, simulation runs, reports, issues, published versions and metric policies.
        `limit` and `after` page through `recent`; `nowAndNext` is returned whole. Needs
        the `agent:read`, `issue:read`, `metric:read` and `simulation:read` permissions.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            f"/v1/agent/{agent_id}/timeline",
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
                    agent_timeline_get_params.AgentTimelineGetParams,
                ),
            ),
            cast_to=AgentTimelineGetResponse,
        )


class AgentTimelineResourceWithRawResponse:
    def __init__(self, agent_timeline: AgentTimelineResource) -> None:
        self._agent_timeline = agent_timeline

        self.get = to_raw_response_wrapper(
            agent_timeline.get,
        )


class AsyncAgentTimelineResourceWithRawResponse:
    def __init__(self, agent_timeline: AsyncAgentTimelineResource) -> None:
        self._agent_timeline = agent_timeline

        self.get = async_to_raw_response_wrapper(
            agent_timeline.get,
        )


class AgentTimelineResourceWithStreamingResponse:
    def __init__(self, agent_timeline: AgentTimelineResource) -> None:
        self._agent_timeline = agent_timeline

        self.get = to_streamed_response_wrapper(
            agent_timeline.get,
        )


class AsyncAgentTimelineResourceWithStreamingResponse:
    def __init__(self, agent_timeline: AsyncAgentTimelineResource) -> None:
        self._agent_timeline = agent_timeline

        self.get = async_to_streamed_response_wrapper(
            agent_timeline.get,
        )

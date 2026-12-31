# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional

import httpx

from ..types import agent_device_tool_list_update_params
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
from ..types.agent_device_tool_list_get_response import AgentDeviceToolListGetResponse
from ..types.agent_device_tool_list_delete_response import AgentDeviceToolListDeleteResponse
from ..types.agent_device_tool_list_update_response import AgentDeviceToolListUpdateResponse

__all__ = ["AgentDeviceToolListResource", "AsyncAgentDeviceToolListResource"]


class AgentDeviceToolListResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AgentDeviceToolListResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AgentDeviceToolListResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentDeviceToolListResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AgentDeviceToolListResourceWithStreamingResponse(self)

    def update(
        self,
        agent_id: str,
        *,
        tools: Iterable[agent_device_tool_list_update_params.Tool],
        name: Optional[str] | Omit = omit,
        place: Optional[str] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentDeviceToolListUpdateResponse:
        """
        Gives the agent a list, or replaces the one it has as a whole: a field you leave
        out is not kept. An agent has one list, whatever version is tested, so this
        publishes nothing. An agent managed by config as code is refused with 409
        (`agent_config_managed`): change it in your config and apply.

        Args:
          tools: The tools the device brings, at most 64, and 64 KB as JSON. A name may not be a
              built-in tool's, be used twice, or start with `handoff_to_`.

          name: A name for the device, shown where a test used it.

          place: What a device would tell the agent about where it is, such as the rooms and what
              is in them, at most 8192 bytes.

          timezone: The IANA timezone of the place. The agent is told the current time there when a
              test starts.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._put(
            f"/v1/agent/{agent_id}/device-tool-list",
            body=maybe_transform(
                {
                    "tools": tools,
                    "name": name,
                    "place": place,
                    "timezone": timezone,
                },
                agent_device_tool_list_update_params.AgentDeviceToolListUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentDeviceToolListUpdateResponse,
        )

    def delete(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentDeviceToolListDeleteResponse:
        """Removes the list and returns it.

        Tests of the agent then run without the tools
        of a device. The answers written for them stay. Fails with 404 when the agent
        has none. An agent managed by config as code is refused with 409
        (`agent_config_managed`): change it in your config and apply.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._delete(
            f"/v1/agent/{agent_id}/device-tool-list",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentDeviceToolListDeleteResponse,
        )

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
    ) -> AgentDeviceToolListGetResponse:
        """
        Returns what the device the agent runs on brings to a call, as its tests have
        it: the tools, and what the device says about where it is. Tests use it when the
        agent's `deviceToolSource` is `DEVICE`, and always mock these tools. What a tool
        answers is a tool fixture with this agent's `agentId`. Fails with 404 when the
        agent has no list.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            f"/v1/agent/{agent_id}/device-tool-list",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentDeviceToolListGetResponse,
        )


class AsyncAgentDeviceToolListResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAgentDeviceToolListResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentDeviceToolListResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentDeviceToolListResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncAgentDeviceToolListResourceWithStreamingResponse(self)

    async def update(
        self,
        agent_id: str,
        *,
        tools: Iterable[agent_device_tool_list_update_params.Tool],
        name: Optional[str] | Omit = omit,
        place: Optional[str] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentDeviceToolListUpdateResponse:
        """
        Gives the agent a list, or replaces the one it has as a whole: a field you leave
        out is not kept. An agent has one list, whatever version is tested, so this
        publishes nothing. An agent managed by config as code is refused with 409
        (`agent_config_managed`): change it in your config and apply.

        Args:
          tools: The tools the device brings, at most 64, and 64 KB as JSON. A name may not be a
              built-in tool's, be used twice, or start with `handoff_to_`.

          name: A name for the device, shown where a test used it.

          place: What a device would tell the agent about where it is, such as the rooms and what
              is in them, at most 8192 bytes.

          timezone: The IANA timezone of the place. The agent is told the current time there when a
              test starts.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._put(
            f"/v1/agent/{agent_id}/device-tool-list",
            body=await async_maybe_transform(
                {
                    "tools": tools,
                    "name": name,
                    "place": place,
                    "timezone": timezone,
                },
                agent_device_tool_list_update_params.AgentDeviceToolListUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentDeviceToolListUpdateResponse,
        )

    async def delete(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentDeviceToolListDeleteResponse:
        """Removes the list and returns it.

        Tests of the agent then run without the tools
        of a device. The answers written for them stay. Fails with 404 when the agent
        has none. An agent managed by config as code is refused with 409
        (`agent_config_managed`): change it in your config and apply.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._delete(
            f"/v1/agent/{agent_id}/device-tool-list",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentDeviceToolListDeleteResponse,
        )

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
    ) -> AgentDeviceToolListGetResponse:
        """
        Returns what the device the agent runs on brings to a call, as its tests have
        it: the tools, and what the device says about where it is. Tests use it when the
        agent's `deviceToolSource` is `DEVICE`, and always mock these tools. What a tool
        answers is a tool fixture with this agent's `agentId`. Fails with 404 when the
        agent has no list.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            f"/v1/agent/{agent_id}/device-tool-list",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentDeviceToolListGetResponse,
        )


class AgentDeviceToolListResourceWithRawResponse:
    def __init__(self, agent_device_tool_list: AgentDeviceToolListResource) -> None:
        self._agent_device_tool_list = agent_device_tool_list

        self.update = to_raw_response_wrapper(
            agent_device_tool_list.update,
        )
        self.delete = to_raw_response_wrapper(
            agent_device_tool_list.delete,
        )
        self.get = to_raw_response_wrapper(
            agent_device_tool_list.get,
        )


class AsyncAgentDeviceToolListResourceWithRawResponse:
    def __init__(self, agent_device_tool_list: AsyncAgentDeviceToolListResource) -> None:
        self._agent_device_tool_list = agent_device_tool_list

        self.update = async_to_raw_response_wrapper(
            agent_device_tool_list.update,
        )
        self.delete = async_to_raw_response_wrapper(
            agent_device_tool_list.delete,
        )
        self.get = async_to_raw_response_wrapper(
            agent_device_tool_list.get,
        )


class AgentDeviceToolListResourceWithStreamingResponse:
    def __init__(self, agent_device_tool_list: AgentDeviceToolListResource) -> None:
        self._agent_device_tool_list = agent_device_tool_list

        self.update = to_streamed_response_wrapper(
            agent_device_tool_list.update,
        )
        self.delete = to_streamed_response_wrapper(
            agent_device_tool_list.delete,
        )
        self.get = to_streamed_response_wrapper(
            agent_device_tool_list.get,
        )


class AsyncAgentDeviceToolListResourceWithStreamingResponse:
    def __init__(self, agent_device_tool_list: AsyncAgentDeviceToolListResource) -> None:
        self._agent_device_tool_list = agent_device_tool_list

        self.update = async_to_streamed_response_wrapper(
            agent_device_tool_list.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            agent_device_tool_list.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            agent_device_tool_list.get,
        )

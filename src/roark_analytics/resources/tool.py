# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal

import httpx

from ..types import tool_list_params, tool_create_params, tool_update_params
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
from ..types.tool_list_response import ToolListResponse
from ..types.tool_create_response import ToolCreateResponse
from ..types.tool_delete_response import ToolDeleteResponse
from ..types.tool_update_response import ToolUpdateResponse
from ..types.tool_get_by_id_response import ToolGetByIDResponse

__all__ = ["ToolResource", "AsyncToolResource"]


class ToolResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ToolResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return ToolResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ToolResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return ToolResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        description: str,
        name: str,
        agent_id: Optional[str] | Omit = omit,
        calendar: Optional[tool_create_params.Calendar] | Omit = omit,
        device: Optional[tool_create_params.Device] | Omit = omit,
        expected_result: Optional[str] | Omit = omit,
        in_tests: Optional[Literal["REAL", "MOCK"]] | Omit = omit,
        inputs: Iterable[tool_create_params.Input] | Omit = omit,
        invocation_criteria: Optional[str] | Omit = omit,
        mcp: Optional[tool_create_params.Mcp] | Omit = omit,
        runtime: Optional[tool_create_params.Runtime] | Omit = omit,
        transfer: Optional[tool_create_params.Transfer] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolCreateResponse:
        """Creates a tool and declares its first version.

        A tool only recorded from calls
        under the same name is adopted; one already declared returns 409. Give it a
        `runtime` for a hosted agent to call your endpoint, a `calendar` for it to book
        on a calendar connected to the project, `mcp` for it to call a tool on an MCP
        server connected to the project, `transfer` for it to put the caller through to
        a person: a fixed number or SIP address, or `LOOKUP` to ask your server where
        each call goes, or `device` for the device the conversation is on to run it.
        Header values are returned on read, so keep secrets out of them.

        Args:
          description: When the agent should use the tool

          calendar: Makes this a calendar tool, which Roark runs against a connected calendar: it
              takes no runtime and no inputs. Omit or null for any other tool; on update,
              omitting it makes the tool an ordinary one.

          device: Makes this a device tool: the device the conversation is on runs it, with the
              inputs the agent fills in. It takes no runtime, no calendar, no MCP server and
              no transfer. Only a conversation started with channel device can use it. On
              update, omitting it makes the tool an ordinary one.

          in_tests: What the tool does in tests: `REAL` really calls it, `MOCK` never does, and
              `null` takes the choice back. Only for a tool with `runtime` or `mcp`: a choice
              is refused with 400 on any other. Leave it out on an update to keep what is
              chosen. Leave it out on a new tool and it starts as `MOCK` when a real call
              could change data (`runtime.changesData`, or an `mcp` tool whose server does not
              say that it only reads), and with no choice otherwise, which really calls it.
              Send `null` to start one with no choice.

          mcp: Makes this a tool on one of the project's MCP servers: it takes no runtime, no
              inputs and no calendar, and the description replaces the server's own. On
              update, omitting it makes the tool an ordinary one.

          runtime: Omit or null for a tool that is only graded

          transfer: Makes this a transfer tool: the agent puts the caller through to a person. It
              takes no runtime, no calendar and no MCP server, and inputs only with a LOOKUP
              destination (the inputs are sent in its request). Use only a number, SIP address
              or URL the user gave: never make one up, since a wrong destination puts real
              callers through to a stranger. On update, omitting it makes the tool an ordinary
              one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/tool",
            body=maybe_transform(
                {
                    "description": description,
                    "name": name,
                    "agent_id": agent_id,
                    "calendar": calendar,
                    "device": device,
                    "expected_result": expected_result,
                    "in_tests": in_tests,
                    "inputs": inputs,
                    "invocation_criteria": invocation_criteria,
                    "mcp": mcp,
                    "runtime": runtime,
                    "transfer": transfer,
                },
                tool_create_params.ToolCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ToolCreateResponse,
        )

    def update(
        self,
        tool_id: str,
        *,
        description: str,
        name: str,
        agent_id: Optional[str] | Omit = omit,
        calendar: Optional[tool_update_params.Calendar] | Omit = omit,
        device: Optional[tool_update_params.Device] | Omit = omit,
        expected_result: Optional[str] | Omit = omit,
        in_tests: Optional[Literal["REAL", "MOCK"]] | Omit = omit,
        inputs: Iterable[tool_update_params.Input] | Omit = omit,
        invocation_criteria: Optional[str] | Omit = omit,
        mcp: Optional[tool_update_params.Mcp] | Omit = omit,
        runtime: Optional[tool_update_params.Runtime] | Omit = omit,
        transfer: Optional[tool_update_params.Transfer] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolUpdateResponse:
        """
        Replaces the tool: its name, scope, inputs, description, grading hints, runtime,
        calendar, MCP tool, transfer and device. A field left out is cleared, so
        omitting agentId makes the tool project-wide and omitting calendar, mcp,
        transfer or device makes it an ordinary tool. Only `inTests` stays as it is when
        left out: it is not part of a version. A change declares a new version; agent
        versions pinned to an older one keep it. A tool managed by config-as-code
        returns 409.

        Args:
          description: When the agent should use the tool

          calendar: Makes this a calendar tool, which Roark runs against a connected calendar: it
              takes no runtime and no inputs. Omit or null for any other tool; on update,
              omitting it makes the tool an ordinary one.

          device: Makes this a device tool: the device the conversation is on runs it, with the
              inputs the agent fills in. It takes no runtime, no calendar, no MCP server and
              no transfer. Only a conversation started with channel device can use it. On
              update, omitting it makes the tool an ordinary one.

          in_tests: What the tool does in tests: `REAL` really calls it, `MOCK` never does, and
              `null` takes the choice back. Only for a tool with `runtime` or `mcp`: a choice
              is refused with 400 on any other. Leave it out on an update to keep what is
              chosen. Leave it out on a new tool and it starts as `MOCK` when a real call
              could change data (`runtime.changesData`, or an `mcp` tool whose server does not
              say that it only reads), and with no choice otherwise, which really calls it.
              Send `null` to start one with no choice.

          mcp: Makes this a tool on one of the project's MCP servers: it takes no runtime, no
              inputs and no calendar, and the description replaces the server's own. On
              update, omitting it makes the tool an ordinary one.

          runtime: Omit or null for a tool that is only graded

          transfer: Makes this a transfer tool: the agent puts the caller through to a person. It
              takes no runtime, no calendar and no MCP server, and inputs only with a LOOKUP
              destination (the inputs are sent in its request). Use only a number, SIP address
              or URL the user gave: never make one up, since a wrong destination puts real
              callers through to a stranger. On update, omitting it makes the tool an ordinary
              one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not tool_id:
            raise ValueError(f"Expected a non-empty value for `tool_id` but received {tool_id!r}")
        return self._put(
            f"/v1/tool/{tool_id}",
            body=maybe_transform(
                {
                    "description": description,
                    "name": name,
                    "agent_id": agent_id,
                    "calendar": calendar,
                    "device": device,
                    "expected_result": expected_result,
                    "in_tests": in_tests,
                    "inputs": inputs,
                    "invocation_criteria": invocation_criteria,
                    "mcp": mcp,
                    "runtime": runtime,
                    "transfer": transfer,
                },
                tool_update_params.ToolUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ToolUpdateResponse,
        )

    def list(
        self,
        *,
        agent_id: str | Omit = omit,
        include_built_in: Literal["true", "false"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolListResponse:
        """
        The project's tools and the built-in ones, each with its latest version: inputs,
        description and, for a tool a hosted agent runs, its request. Attach one to an
        agent draft by id.

        Args:
          agent_id: Only tools scoped to this agent

          include_built_in: Include the built-in tools (default true)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/tool",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent_id": agent_id,
                        "include_built_in": include_built_in,
                    },
                    tool_list_params.ToolListParams,
                ),
            ),
            cast_to=ToolListResponse,
        )

    def delete(
        self,
        tool_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolDeleteResponse:
        """Deletes a tool.

        Past calls keep its name and results, and its name can be used
        again. Returns 409 while an agent that can still run the tool uses it: the
        agent's draft, live or earlier published versions, or a version still finishing
        calls. A deleted agent or a discarded draft does not count.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not tool_id:
            raise ValueError(f"Expected a non-empty value for `tool_id` but received {tool_id!r}")
        return self._delete(
            f"/v1/tool/{tool_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ToolDeleteResponse,
        )

    def get_by_id(
        self,
        tool_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolGetByIDResponse:
        """
        Get a tool

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not tool_id:
            raise ValueError(f"Expected a non-empty value for `tool_id` but received {tool_id!r}")
        return self._get(
            f"/v1/tool/{tool_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ToolGetByIDResponse,
        )


class AsyncToolResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncToolResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncToolResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncToolResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncToolResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        description: str,
        name: str,
        agent_id: Optional[str] | Omit = omit,
        calendar: Optional[tool_create_params.Calendar] | Omit = omit,
        device: Optional[tool_create_params.Device] | Omit = omit,
        expected_result: Optional[str] | Omit = omit,
        in_tests: Optional[Literal["REAL", "MOCK"]] | Omit = omit,
        inputs: Iterable[tool_create_params.Input] | Omit = omit,
        invocation_criteria: Optional[str] | Omit = omit,
        mcp: Optional[tool_create_params.Mcp] | Omit = omit,
        runtime: Optional[tool_create_params.Runtime] | Omit = omit,
        transfer: Optional[tool_create_params.Transfer] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolCreateResponse:
        """Creates a tool and declares its first version.

        A tool only recorded from calls
        under the same name is adopted; one already declared returns 409. Give it a
        `runtime` for a hosted agent to call your endpoint, a `calendar` for it to book
        on a calendar connected to the project, `mcp` for it to call a tool on an MCP
        server connected to the project, `transfer` for it to put the caller through to
        a person: a fixed number or SIP address, or `LOOKUP` to ask your server where
        each call goes, or `device` for the device the conversation is on to run it.
        Header values are returned on read, so keep secrets out of them.

        Args:
          description: When the agent should use the tool

          calendar: Makes this a calendar tool, which Roark runs against a connected calendar: it
              takes no runtime and no inputs. Omit or null for any other tool; on update,
              omitting it makes the tool an ordinary one.

          device: Makes this a device tool: the device the conversation is on runs it, with the
              inputs the agent fills in. It takes no runtime, no calendar, no MCP server and
              no transfer. Only a conversation started with channel device can use it. On
              update, omitting it makes the tool an ordinary one.

          in_tests: What the tool does in tests: `REAL` really calls it, `MOCK` never does, and
              `null` takes the choice back. Only for a tool with `runtime` or `mcp`: a choice
              is refused with 400 on any other. Leave it out on an update to keep what is
              chosen. Leave it out on a new tool and it starts as `MOCK` when a real call
              could change data (`runtime.changesData`, or an `mcp` tool whose server does not
              say that it only reads), and with no choice otherwise, which really calls it.
              Send `null` to start one with no choice.

          mcp: Makes this a tool on one of the project's MCP servers: it takes no runtime, no
              inputs and no calendar, and the description replaces the server's own. On
              update, omitting it makes the tool an ordinary one.

          runtime: Omit or null for a tool that is only graded

          transfer: Makes this a transfer tool: the agent puts the caller through to a person. It
              takes no runtime, no calendar and no MCP server, and inputs only with a LOOKUP
              destination (the inputs are sent in its request). Use only a number, SIP address
              or URL the user gave: never make one up, since a wrong destination puts real
              callers through to a stranger. On update, omitting it makes the tool an ordinary
              one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/tool",
            body=await async_maybe_transform(
                {
                    "description": description,
                    "name": name,
                    "agent_id": agent_id,
                    "calendar": calendar,
                    "device": device,
                    "expected_result": expected_result,
                    "in_tests": in_tests,
                    "inputs": inputs,
                    "invocation_criteria": invocation_criteria,
                    "mcp": mcp,
                    "runtime": runtime,
                    "transfer": transfer,
                },
                tool_create_params.ToolCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ToolCreateResponse,
        )

    async def update(
        self,
        tool_id: str,
        *,
        description: str,
        name: str,
        agent_id: Optional[str] | Omit = omit,
        calendar: Optional[tool_update_params.Calendar] | Omit = omit,
        device: Optional[tool_update_params.Device] | Omit = omit,
        expected_result: Optional[str] | Omit = omit,
        in_tests: Optional[Literal["REAL", "MOCK"]] | Omit = omit,
        inputs: Iterable[tool_update_params.Input] | Omit = omit,
        invocation_criteria: Optional[str] | Omit = omit,
        mcp: Optional[tool_update_params.Mcp] | Omit = omit,
        runtime: Optional[tool_update_params.Runtime] | Omit = omit,
        transfer: Optional[tool_update_params.Transfer] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolUpdateResponse:
        """
        Replaces the tool: its name, scope, inputs, description, grading hints, runtime,
        calendar, MCP tool, transfer and device. A field left out is cleared, so
        omitting agentId makes the tool project-wide and omitting calendar, mcp,
        transfer or device makes it an ordinary tool. Only `inTests` stays as it is when
        left out: it is not part of a version. A change declares a new version; agent
        versions pinned to an older one keep it. A tool managed by config-as-code
        returns 409.

        Args:
          description: When the agent should use the tool

          calendar: Makes this a calendar tool, which Roark runs against a connected calendar: it
              takes no runtime and no inputs. Omit or null for any other tool; on update,
              omitting it makes the tool an ordinary one.

          device: Makes this a device tool: the device the conversation is on runs it, with the
              inputs the agent fills in. It takes no runtime, no calendar, no MCP server and
              no transfer. Only a conversation started with channel device can use it. On
              update, omitting it makes the tool an ordinary one.

          in_tests: What the tool does in tests: `REAL` really calls it, `MOCK` never does, and
              `null` takes the choice back. Only for a tool with `runtime` or `mcp`: a choice
              is refused with 400 on any other. Leave it out on an update to keep what is
              chosen. Leave it out on a new tool and it starts as `MOCK` when a real call
              could change data (`runtime.changesData`, or an `mcp` tool whose server does not
              say that it only reads), and with no choice otherwise, which really calls it.
              Send `null` to start one with no choice.

          mcp: Makes this a tool on one of the project's MCP servers: it takes no runtime, no
              inputs and no calendar, and the description replaces the server's own. On
              update, omitting it makes the tool an ordinary one.

          runtime: Omit or null for a tool that is only graded

          transfer: Makes this a transfer tool: the agent puts the caller through to a person. It
              takes no runtime, no calendar and no MCP server, and inputs only with a LOOKUP
              destination (the inputs are sent in its request). Use only a number, SIP address
              or URL the user gave: never make one up, since a wrong destination puts real
              callers through to a stranger. On update, omitting it makes the tool an ordinary
              one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not tool_id:
            raise ValueError(f"Expected a non-empty value for `tool_id` but received {tool_id!r}")
        return await self._put(
            f"/v1/tool/{tool_id}",
            body=await async_maybe_transform(
                {
                    "description": description,
                    "name": name,
                    "agent_id": agent_id,
                    "calendar": calendar,
                    "device": device,
                    "expected_result": expected_result,
                    "in_tests": in_tests,
                    "inputs": inputs,
                    "invocation_criteria": invocation_criteria,
                    "mcp": mcp,
                    "runtime": runtime,
                    "transfer": transfer,
                },
                tool_update_params.ToolUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ToolUpdateResponse,
        )

    async def list(
        self,
        *,
        agent_id: str | Omit = omit,
        include_built_in: Literal["true", "false"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolListResponse:
        """
        The project's tools and the built-in ones, each with its latest version: inputs,
        description and, for a tool a hosted agent runs, its request. Attach one to an
        agent draft by id.

        Args:
          agent_id: Only tools scoped to this agent

          include_built_in: Include the built-in tools (default true)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/tool",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "agent_id": agent_id,
                        "include_built_in": include_built_in,
                    },
                    tool_list_params.ToolListParams,
                ),
            ),
            cast_to=ToolListResponse,
        )

    async def delete(
        self,
        tool_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolDeleteResponse:
        """Deletes a tool.

        Past calls keep its name and results, and its name can be used
        again. Returns 409 while an agent that can still run the tool uses it: the
        agent's draft, live or earlier published versions, or a version still finishing
        calls. A deleted agent or a discarded draft does not count.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not tool_id:
            raise ValueError(f"Expected a non-empty value for `tool_id` but received {tool_id!r}")
        return await self._delete(
            f"/v1/tool/{tool_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ToolDeleteResponse,
        )

    async def get_by_id(
        self,
        tool_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ToolGetByIDResponse:
        """
        Get a tool

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not tool_id:
            raise ValueError(f"Expected a non-empty value for `tool_id` but received {tool_id!r}")
        return await self._get(
            f"/v1/tool/{tool_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ToolGetByIDResponse,
        )


class ToolResourceWithRawResponse:
    def __init__(self, tool: ToolResource) -> None:
        self._tool = tool

        self.create = to_raw_response_wrapper(
            tool.create,
        )
        self.update = to_raw_response_wrapper(
            tool.update,
        )
        self.list = to_raw_response_wrapper(
            tool.list,
        )
        self.delete = to_raw_response_wrapper(
            tool.delete,
        )
        self.get_by_id = to_raw_response_wrapper(
            tool.get_by_id,
        )


class AsyncToolResourceWithRawResponse:
    def __init__(self, tool: AsyncToolResource) -> None:
        self._tool = tool

        self.create = async_to_raw_response_wrapper(
            tool.create,
        )
        self.update = async_to_raw_response_wrapper(
            tool.update,
        )
        self.list = async_to_raw_response_wrapper(
            tool.list,
        )
        self.delete = async_to_raw_response_wrapper(
            tool.delete,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            tool.get_by_id,
        )


class ToolResourceWithStreamingResponse:
    def __init__(self, tool: ToolResource) -> None:
        self._tool = tool

        self.create = to_streamed_response_wrapper(
            tool.create,
        )
        self.update = to_streamed_response_wrapper(
            tool.update,
        )
        self.list = to_streamed_response_wrapper(
            tool.list,
        )
        self.delete = to_streamed_response_wrapper(
            tool.delete,
        )
        self.get_by_id = to_streamed_response_wrapper(
            tool.get_by_id,
        )


class AsyncToolResourceWithStreamingResponse:
    def __init__(self, tool: AsyncToolResource) -> None:
        self._tool = tool

        self.create = async_to_streamed_response_wrapper(
            tool.create,
        )
        self.update = async_to_streamed_response_wrapper(
            tool.update,
        )
        self.list = async_to_streamed_response_wrapper(
            tool.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            tool.delete,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            tool.get_by_id,
        )

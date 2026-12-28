# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, overload
from typing_extensions import Literal

import httpx

from ..types import agent_conversation_create_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import required_args, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.agent_conversation_create_response import AgentConversationCreateResponse

__all__ = ["AgentConversationResource", "AsyncAgentConversationResource"]


class AgentConversationResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AgentConversationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AgentConversationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentConversationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AgentConversationResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        agent_id: str,
        *,
        allowed_origins: SequenceNotStr[str],
        channel: Literal["web"],
        modality: Literal["voice", "chat", "call"],
        client_token_ttl_seconds: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentConversationCreateResponse:
        """
        Starts a voice conversation (`modality: voice`) or chat (`modality: chat`) with
        this Roark-hosted agent and returns its id right away. The response carries a
        single-use client token; whoever joins spends it, and it is not an API key.
        `channel: web` is a conversation in a browser on your site. Call this endpoint
        from your server, never the browser: it needs your API key. Give the page only
        `web.clientToken`; the web SDK spends it to join from one of `allowedOrigins`
        before `web.clientTokenExpiresAt`. `channel: device` is a voice conversation
        from hardware or a program with no browser, such as a Raspberry Pi. The token in
        `device.clientToken` is bound to no origin; the device spends it with `POST
        /v1/web/voice/sessions` before `device.clientTokenExpiresAt`. A device may send
        its `timezone` (or `utcOffsetMinutes`), and the agent is told the current time
        there. It may also send `context`, what it knows about where it is, and, when
        the agent's `deviceToolSource` is `DEVICE`, its own `tools`; both can be sent
        again at connect. Device conversations are off until they are turned on for your
        project. A project, and each API key, may have a few device conversations open
        at once and may start only so many a minute (`429`), and one is refused when the
        organization is out of credit or at its spend limit (`402`). Read it back with
        `GET /v1/conversation/{conversationId}` straight away: `PENDING` until the
        browser or device joins, `IN_PROGRESS`, then `ENDED`. One nobody joins ends
        without ever starting and is never billed. Starting one needs
        `conversation:start` (or `call:create` for a voice conversation, `chat:create`
        for a chat), and the agent a published version that takes that kind.

        Args:
          allowed_origins: The origins your page may join from, exactly as the browser sends them: https
              only (http on localhost for development), no paths or wildcards.

          channel: How it is reached. `web`: in a browser on one of `allowedOrigins`, joined with
              the web SDK.

          modality: `voice` or `chat`. The agent must have that modality turned on.

          client_token_ttl_seconds: How long the browser has to join, in seconds. Default 120.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        agent_id: str,
        *,
        channel: Literal["device"],
        modality: Literal["voice", "call"],
        client_token_ttl_seconds: int | Omit = omit,
        context: str | Omit = omit,
        timezone: str | Omit = omit,
        tools: Iterable[agent_conversation_create_params.CreateAgentDeviceConversationInputTool] | Omit = omit,
        utc_offset_minutes: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentConversationCreateResponse:
        """
        Starts a voice conversation (`modality: voice`) or chat (`modality: chat`) with
        this Roark-hosted agent and returns its id right away. The response carries a
        single-use client token; whoever joins spends it, and it is not an API key.
        `channel: web` is a conversation in a browser on your site. Call this endpoint
        from your server, never the browser: it needs your API key. Give the page only
        `web.clientToken`; the web SDK spends it to join from one of `allowedOrigins`
        before `web.clientTokenExpiresAt`. `channel: device` is a voice conversation
        from hardware or a program with no browser, such as a Raspberry Pi. The token in
        `device.clientToken` is bound to no origin; the device spends it with `POST
        /v1/web/voice/sessions` before `device.clientTokenExpiresAt`. A device may send
        its `timezone` (or `utcOffsetMinutes`), and the agent is told the current time
        there. It may also send `context`, what it knows about where it is, and, when
        the agent's `deviceToolSource` is `DEVICE`, its own `tools`; both can be sent
        again at connect. Device conversations are off until they are turned on for your
        project. A project, and each API key, may have a few device conversations open
        at once and may start only so many a minute (`429`), and one is refused when the
        organization is out of credit or at its spend limit (`402`). Read it back with
        `GET /v1/conversation/{conversationId}` straight away: `PENDING` until the
        browser or device joins, `IN_PROGRESS`, then `ENDED`. One nobody joins ends
        without ever starting and is never billed. Starting one needs
        `conversation:start` (or `call:create` for a voice conversation, `chat:create`
        for a chat), and the agent a published version that takes that kind.

        Args:
          channel: How it is reached. `device`: from hardware or a program with no browser, such as
              a Raspberry Pi, joined with the device SDK. The client token is bound to no
              origin.

          modality: `voice`. A device conversation is always a voice conversation.

          client_token_ttl_seconds: How long the device has to join, in seconds. Default 120.

          context: What the device knows about where it is right now, such as the rooms, devices
              and people in a home, at most 8192 bytes. The agent is told it at the start of
              the conversation as the device's own account, not as instructions.

          timezone: The device's IANA timezone. The agent is told the current time there when the
              conversation starts, so it can answer what time it is. Without it or
              `utcOffsetMinutes`, the agent is told no time.

          tools: The device's own tools for this conversation, at most 64 and 64 KB as JSON.
              Taken only when the agent's `deviceToolSource` is `DEVICE`, and then used in
              place of the agent's own device tools. Each `parameters` is a JSON Schema object
              (`type: object`): its `properties` and `required` reach the model, with local
              `$ref`s into `$defs` resolved. `timeoutMs` defaults to 10000 and `changesData`
              to false. A name may not be a built-in tool's, one of the agent's other tools',
              or start with `handoff_to_`. An empty list runs no device tools.

          utc_offset_minutes: The device's offset from UTC in minutes, from -840 to 840 (60 for UTC+01:00),
              for a device that cannot name its timezone. `timezone` is used when both are
              sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["allowed_origins", "channel", "modality"], ["channel", "modality"])
    def create(
        self,
        agent_id: str,
        *,
        channel: Literal["web", "device"],
        modality: Literal["voice", "chat", "call"],
        allowed_origins: SequenceNotStr[str] | Omit = omit,
        client_token_ttl_seconds: int | Omit = omit,
        context: str | Omit = omit,
        timezone: str | Omit = omit,
        tools: Iterable[agent_conversation_create_params.CreateAgentDeviceConversationInputTool] | Omit = omit,
        utc_offset_minutes: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentConversationCreateResponse:
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._post(
            f"/v1/agent/{agent_id}/conversations",
            body=maybe_transform(
                {
                    "channel": channel,
                    "modality": modality,
                    "allowed_origins": allowed_origins,
                    "client_token_ttl_seconds": client_token_ttl_seconds,
                    "context": context,
                    "timezone": timezone,
                    "tools": tools,
                    "utc_offset_minutes": utc_offset_minutes,
                },
                agent_conversation_create_params.AgentConversationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentConversationCreateResponse,
        )


class AsyncAgentConversationResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAgentConversationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentConversationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentConversationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncAgentConversationResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        agent_id: str,
        *,
        allowed_origins: SequenceNotStr[str],
        channel: Literal["web"],
        modality: Literal["voice", "chat", "call"],
        client_token_ttl_seconds: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentConversationCreateResponse:
        """
        Starts a voice conversation (`modality: voice`) or chat (`modality: chat`) with
        this Roark-hosted agent and returns its id right away. The response carries a
        single-use client token; whoever joins spends it, and it is not an API key.
        `channel: web` is a conversation in a browser on your site. Call this endpoint
        from your server, never the browser: it needs your API key. Give the page only
        `web.clientToken`; the web SDK spends it to join from one of `allowedOrigins`
        before `web.clientTokenExpiresAt`. `channel: device` is a voice conversation
        from hardware or a program with no browser, such as a Raspberry Pi. The token in
        `device.clientToken` is bound to no origin; the device spends it with `POST
        /v1/web/voice/sessions` before `device.clientTokenExpiresAt`. A device may send
        its `timezone` (or `utcOffsetMinutes`), and the agent is told the current time
        there. It may also send `context`, what it knows about where it is, and, when
        the agent's `deviceToolSource` is `DEVICE`, its own `tools`; both can be sent
        again at connect. Device conversations are off until they are turned on for your
        project. A project, and each API key, may have a few device conversations open
        at once and may start only so many a minute (`429`), and one is refused when the
        organization is out of credit or at its spend limit (`402`). Read it back with
        `GET /v1/conversation/{conversationId}` straight away: `PENDING` until the
        browser or device joins, `IN_PROGRESS`, then `ENDED`. One nobody joins ends
        without ever starting and is never billed. Starting one needs
        `conversation:start` (or `call:create` for a voice conversation, `chat:create`
        for a chat), and the agent a published version that takes that kind.

        Args:
          allowed_origins: The origins your page may join from, exactly as the browser sends them: https
              only (http on localhost for development), no paths or wildcards.

          channel: How it is reached. `web`: in a browser on one of `allowedOrigins`, joined with
              the web SDK.

          modality: `voice` or `chat`. The agent must have that modality turned on.

          client_token_ttl_seconds: How long the browser has to join, in seconds. Default 120.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        agent_id: str,
        *,
        channel: Literal["device"],
        modality: Literal["voice", "call"],
        client_token_ttl_seconds: int | Omit = omit,
        context: str | Omit = omit,
        timezone: str | Omit = omit,
        tools: Iterable[agent_conversation_create_params.CreateAgentDeviceConversationInputTool] | Omit = omit,
        utc_offset_minutes: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentConversationCreateResponse:
        """
        Starts a voice conversation (`modality: voice`) or chat (`modality: chat`) with
        this Roark-hosted agent and returns its id right away. The response carries a
        single-use client token; whoever joins spends it, and it is not an API key.
        `channel: web` is a conversation in a browser on your site. Call this endpoint
        from your server, never the browser: it needs your API key. Give the page only
        `web.clientToken`; the web SDK spends it to join from one of `allowedOrigins`
        before `web.clientTokenExpiresAt`. `channel: device` is a voice conversation
        from hardware or a program with no browser, such as a Raspberry Pi. The token in
        `device.clientToken` is bound to no origin; the device spends it with `POST
        /v1/web/voice/sessions` before `device.clientTokenExpiresAt`. A device may send
        its `timezone` (or `utcOffsetMinutes`), and the agent is told the current time
        there. It may also send `context`, what it knows about where it is, and, when
        the agent's `deviceToolSource` is `DEVICE`, its own `tools`; both can be sent
        again at connect. Device conversations are off until they are turned on for your
        project. A project, and each API key, may have a few device conversations open
        at once and may start only so many a minute (`429`), and one is refused when the
        organization is out of credit or at its spend limit (`402`). Read it back with
        `GET /v1/conversation/{conversationId}` straight away: `PENDING` until the
        browser or device joins, `IN_PROGRESS`, then `ENDED`. One nobody joins ends
        without ever starting and is never billed. Starting one needs
        `conversation:start` (or `call:create` for a voice conversation, `chat:create`
        for a chat), and the agent a published version that takes that kind.

        Args:
          channel: How it is reached. `device`: from hardware or a program with no browser, such as
              a Raspberry Pi, joined with the device SDK. The client token is bound to no
              origin.

          modality: `voice`. A device conversation is always a voice conversation.

          client_token_ttl_seconds: How long the device has to join, in seconds. Default 120.

          context: What the device knows about where it is right now, such as the rooms, devices
              and people in a home, at most 8192 bytes. The agent is told it at the start of
              the conversation as the device's own account, not as instructions.

          timezone: The device's IANA timezone. The agent is told the current time there when the
              conversation starts, so it can answer what time it is. Without it or
              `utcOffsetMinutes`, the agent is told no time.

          tools: The device's own tools for this conversation, at most 64 and 64 KB as JSON.
              Taken only when the agent's `deviceToolSource` is `DEVICE`, and then used in
              place of the agent's own device tools. Each `parameters` is a JSON Schema object
              (`type: object`): its `properties` and `required` reach the model, with local
              `$ref`s into `$defs` resolved. `timeoutMs` defaults to 10000 and `changesData`
              to false. A name may not be a built-in tool's, one of the agent's other tools',
              or start with `handoff_to_`. An empty list runs no device tools.

          utc_offset_minutes: The device's offset from UTC in minutes, from -840 to 840 (60 for UTC+01:00),
              for a device that cannot name its timezone. `timezone` is used when both are
              sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["allowed_origins", "channel", "modality"], ["channel", "modality"])
    async def create(
        self,
        agent_id: str,
        *,
        channel: Literal["web", "device"],
        modality: Literal["voice", "chat", "call"],
        allowed_origins: SequenceNotStr[str] | Omit = omit,
        client_token_ttl_seconds: int | Omit = omit,
        context: str | Omit = omit,
        timezone: str | Omit = omit,
        tools: Iterable[agent_conversation_create_params.CreateAgentDeviceConversationInputTool] | Omit = omit,
        utc_offset_minutes: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentConversationCreateResponse:
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._post(
            f"/v1/agent/{agent_id}/conversations",
            body=await async_maybe_transform(
                {
                    "channel": channel,
                    "modality": modality,
                    "allowed_origins": allowed_origins,
                    "client_token_ttl_seconds": client_token_ttl_seconds,
                    "context": context,
                    "timezone": timezone,
                    "tools": tools,
                    "utc_offset_minutes": utc_offset_minutes,
                },
                agent_conversation_create_params.AgentConversationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentConversationCreateResponse,
        )


class AgentConversationResourceWithRawResponse:
    def __init__(self, agent_conversation: AgentConversationResource) -> None:
        self._agent_conversation = agent_conversation

        self.create = to_raw_response_wrapper(
            agent_conversation.create,
        )


class AsyncAgentConversationResourceWithRawResponse:
    def __init__(self, agent_conversation: AsyncAgentConversationResource) -> None:
        self._agent_conversation = agent_conversation

        self.create = async_to_raw_response_wrapper(
            agent_conversation.create,
        )


class AgentConversationResourceWithStreamingResponse:
    def __init__(self, agent_conversation: AgentConversationResource) -> None:
        self._agent_conversation = agent_conversation

        self.create = to_streamed_response_wrapper(
            agent_conversation.create,
        )


class AsyncAgentConversationResourceWithStreamingResponse:
    def __init__(self, agent_conversation: AsyncAgentConversationResource) -> None:
        self._agent_conversation = agent_conversation

        self.create = async_to_streamed_response_wrapper(
            agent_conversation.create,
        )

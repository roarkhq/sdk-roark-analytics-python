# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

import httpx

from ..types import agent_list_params, agent_build_params, agent_create_params, agent_update_params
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
from ..types.agent_list_response import AgentListResponse
from ..types.agent_build_response import AgentBuildResponse
from ..types.agent_create_response import AgentCreateResponse
from ..types.agent_update_response import AgentUpdateResponse
from ..types.agent_get_by_id_response import AgentGetByIDResponse

__all__ = ["AgentResource", "AsyncAgentResource"]


class AgentResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AgentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AgentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AgentResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        capabilities: Optional[
            List[
                Literal[
                    "APPOINTMENT_BOOKING",
                    "FAQ",
                    "IDENTITY_VERIFICATION",
                    "ACCOUNT_MANAGEMENT",
                    "BILLING_AND_PAYMENTS",
                    "ORDER_MANAGEMENT",
                    "TROUBLESHOOTING",
                    "CALL_ROUTING",
                    "LEAD_QUALIFICATION",
                    "COLLECTIONS",
                    "OUTBOUND_CALLING",
                ]
            ]
        ]
        | Omit = omit,
        custom_id: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        endpoint: Optional[agent_create_params.Endpoint] | Omit = omit,
        industry: Optional[
            Literal[
                "HEALTHCARE",
                "FINANCIAL_SERVICES",
                "INSURANCE",
                "DEBT_COLLECTION",
                "RETAIL",
                "TRAVEL_AND_HOSPITALITY",
                "TELECOMMUNICATIONS",
                "TECHNOLOGY",
                "PUBLIC_SECTOR",
                "UTILITIES",
                "LOGISTICS",
                "AUTOMOTIVE",
                "HOME_SERVICES",
                "RESTAURANTS",
                "EDUCATION",
                "RECRUITING_AND_STAFFING",
                "OTHER",
            ]
        ]
        | Omit = omit,
        industry_description: Optional[str] | Omit = omit,
        prompt: Optional[str] | Omit = omit,
        set_up_tests: bool | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentCreateResponse:
        """Creates a new agent for the authenticated project.

        Roark sets up its tests only
        when `setUpTests` is true, in the background and with no calls to it: follow it
        with `GET /v1/simulation/generations/resources?agentIds={agentId}`.

        Args:
          name: Name of the agent

          capabilities: What the agent handles. Simulation setup tests each one.

          custom_id: Custom identifier for the agent. Must be unique in the project.

          description: Description of the agent

          endpoint: The phone number Roark calls to test the agent.

          industry: The industry the agent serves.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          prompt: The agent's system prompt.

          set_up_tests: Set up the agent's tests once it is created. Off by default. Roark reads the
              agent's prompt, description and website and writes flows, checks and a run plan,
              usually within a few minutes. It places no calls to the agent, so nothing is
              billed per minute. To have Roark call the agent to explore it afterwards,
              request a resource generation (POST /v1/simulation/generations/resources) with
              explore enabled. Setup needs the 'simulation:create' and 'metric:create'
              permissions and is left out for keys without them.

          website_url: The business's website. Simulation setup reads it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/agent",
            body=maybe_transform(
                {
                    "name": name,
                    "capabilities": capabilities,
                    "custom_id": custom_id,
                    "description": description,
                    "endpoint": endpoint,
                    "industry": industry,
                    "industry_description": industry_description,
                    "prompt": prompt,
                    "set_up_tests": set_up_tests,
                    "website_url": website_url,
                },
                agent_create_params.AgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentCreateResponse,
        )

    def update(
        self,
        agent_id: str,
        *,
        autoimprove: agent_update_params.Autoimprove | Omit = omit,
        capabilities: Optional[
            List[
                Literal[
                    "APPOINTMENT_BOOKING",
                    "FAQ",
                    "IDENTITY_VERIFICATION",
                    "ACCOUNT_MANAGEMENT",
                    "BILLING_AND_PAYMENTS",
                    "ORDER_MANAGEMENT",
                    "TROUBLESHOOTING",
                    "CALL_ROUTING",
                    "LEAD_QUALIFICATION",
                    "COLLECTIONS",
                    "OUTBOUND_CALLING",
                ]
            ]
        ]
        | Omit = omit,
        description: Optional[str] | Omit = omit,
        industry: Optional[
            Literal[
                "HEALTHCARE",
                "FINANCIAL_SERVICES",
                "INSURANCE",
                "DEBT_COLLECTION",
                "RETAIL",
                "TRAVEL_AND_HOSPITALITY",
                "TELECOMMUNICATIONS",
                "TECHNOLOGY",
                "PUBLIC_SECTOR",
                "UTILITIES",
                "LOGISTICS",
                "AUTOMOTIVE",
                "HOME_SERVICES",
                "RESTAURANTS",
                "EDUCATION",
                "RECRUITING_AND_STAFFING",
                "OTHER",
            ]
        ]
        | Omit = omit,
        industry_description: Optional[str] | Omit = omit,
        name: str | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentUpdateResponse:
        """Updates an existing agent by its ID.

        Fields left out keep their values,
        `autoimprove` included.

        Args:
          autoimprove: What Roarky may change on the agent, and how far it takes a fix by itself. A
              field left out stays as it is.

          capabilities: What the agent handles. Simulation setup tests each one.

          description: Description of the agent

          industry: The industry the agent serves.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          name: Name of the agent

          website_url: The business's website. Simulation setup reads it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._put(
            f"/v1/agent/{agent_id}",
            body=maybe_transform(
                {
                    "autoimprove": autoimprove,
                    "capabilities": capabilities,
                    "description": description,
                    "industry": industry,
                    "industry_description": industry_description,
                    "name": name,
                    "website_url": website_url,
                },
                agent_update_params.AgentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentUpdateResponse,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        search_text: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentListResponse:
        """
        Returns a paginated list of agents for the authenticated project.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/agent",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "limit": limit,
                        "search_text": search_text,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            cast_to=AgentListResponse,
        )

    def build(
        self,
        *,
        job_description: str,
        name: str,
        capabilities: Optional[
            List[
                Literal[
                    "APPOINTMENT_BOOKING",
                    "FAQ",
                    "IDENTITY_VERIFICATION",
                    "ACCOUNT_MANAGEMENT",
                    "BILLING_AND_PAYMENTS",
                    "ORDER_MANAGEMENT",
                    "TROUBLESHOOTING",
                    "CALL_ROUTING",
                    "LEAD_QUALIFICATION",
                    "COLLECTIONS",
                    "OUTBOUND_CALLING",
                ]
            ]
        ]
        | Omit = omit,
        industry: Optional[
            Literal[
                "HEALTHCARE",
                "FINANCIAL_SERVICES",
                "INSURANCE",
                "DEBT_COLLECTION",
                "RETAIL",
                "TRAVEL_AND_HOSPITALITY",
                "TELECOMMUNICATIONS",
                "TECHNOLOGY",
                "PUBLIC_SECTOR",
                "UTILITIES",
                "LOGISTICS",
                "AUTOMOTIVE",
                "HOME_SERVICES",
                "RESTAURANTS",
                "EDUCATION",
                "RECRUITING_AND_STAFFING",
                "OTHER",
            ]
        ]
        | Omit = omit,
        industry_description: Optional[str] | Omit = omit,
        llm: Optional[agent_build_params.Llm] | Omit = omit,
        skip_test_setup: bool | Omit = omit,
        stt: Optional[agent_build_params.Stt] | Omit = omit,
        template: Optional[Literal["HOME_ASSISTANT"]] | Omit = omit,
        tts: Optional[agent_build_params.Tt] | Omit = omit,
        voice: Optional[str] | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentBuildResponse:
        """Creates a new Roark-hosted agent from a one-line job description.

        Roark authors
        the system prompt and hosts the config, so the agent is live and self-improvable
        from creation. Its tests are then set up in the background unless
        `skipTestSetup` is true: follow it with `GET
        /v1/simulation/generations/resources?agentIds={agentId}`. The setup places no
        calls to the agent; to explore it with calls, request a resource generation with
        explore enabled.

        Args:
          job_description: One-line description of what the agent should do. Roark authors the system
              prompt from this.

          name: Name of the agent

          capabilities: What the agent handles. Recorded on the agent, so its simulation setup tests
              each.

          industry: The industry the agent serves. Recorded on the agent, so its simulation setup
              starts from that industry. It also picks the models recommended for whichever of
              `stt`, `llm` and `tts` you leave out.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          llm: Optional text model the hosted agent thinks with. The one recommended for the
              agent's industry when omitted

          skip_test_setup: Leave the agent without generated tests. By default Roark sets them up once the
              agent is live. Roark reads the agent's prompt, description and website and
              writes flows, checks and a run plan, usually within a few minutes. It places no
              calls to the agent, so nothing is billed per minute. To have Roark call the
              agent to explore it afterwards, request a resource generation (POST
              /v1/simulation/generations/resources) with explore enabled. Setup needs the
              'simulation:create' and 'metric:create' permissions and is left out for keys
              without them. Set it to true when you build agents in bulk.

          stt: Optional transcriber the hosted agent hears with. The one recommended for the
              agent's industry when omitted

          template: Build from a template. HOME_ASSISTANT: a voice assistant for a device at home,
              such as a Raspberry Pi with a wake word. The agent runs a fixed starter prompt
              with no opening line, in industry OTHER, with the device tools get_time and
              get_weather as its own tools. It replaces `industry` and `industryDescription`,
              and its prompt is not written from `jobDescription` or `websiteUrl`.

          tts: Optional provider voice the hosted agent speaks with. When omitted along with
              `voice`, a voice on the model recommended for the agent's industry

          voice: Optional display name of the agent's voice. The authored prompt matches its
              delivery to it.

          website_url: The business's website. The agent's prompt is written from the facts it states.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/agent/build",
            body=maybe_transform(
                {
                    "job_description": job_description,
                    "name": name,
                    "capabilities": capabilities,
                    "industry": industry,
                    "industry_description": industry_description,
                    "llm": llm,
                    "skip_test_setup": skip_test_setup,
                    "stt": stt,
                    "template": template,
                    "tts": tts,
                    "voice": voice,
                    "website_url": website_url,
                },
                agent_build_params.AgentBuildParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentBuildResponse,
        )

    def get_by_id(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGetByIDResponse:
        """
        Returns a specific agent by its ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            f"/v1/agent/{agent_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGetByIDResponse,
        )


class AsyncAgentResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAgentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncAgentResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        capabilities: Optional[
            List[
                Literal[
                    "APPOINTMENT_BOOKING",
                    "FAQ",
                    "IDENTITY_VERIFICATION",
                    "ACCOUNT_MANAGEMENT",
                    "BILLING_AND_PAYMENTS",
                    "ORDER_MANAGEMENT",
                    "TROUBLESHOOTING",
                    "CALL_ROUTING",
                    "LEAD_QUALIFICATION",
                    "COLLECTIONS",
                    "OUTBOUND_CALLING",
                ]
            ]
        ]
        | Omit = omit,
        custom_id: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        endpoint: Optional[agent_create_params.Endpoint] | Omit = omit,
        industry: Optional[
            Literal[
                "HEALTHCARE",
                "FINANCIAL_SERVICES",
                "INSURANCE",
                "DEBT_COLLECTION",
                "RETAIL",
                "TRAVEL_AND_HOSPITALITY",
                "TELECOMMUNICATIONS",
                "TECHNOLOGY",
                "PUBLIC_SECTOR",
                "UTILITIES",
                "LOGISTICS",
                "AUTOMOTIVE",
                "HOME_SERVICES",
                "RESTAURANTS",
                "EDUCATION",
                "RECRUITING_AND_STAFFING",
                "OTHER",
            ]
        ]
        | Omit = omit,
        industry_description: Optional[str] | Omit = omit,
        prompt: Optional[str] | Omit = omit,
        set_up_tests: bool | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentCreateResponse:
        """Creates a new agent for the authenticated project.

        Roark sets up its tests only
        when `setUpTests` is true, in the background and with no calls to it: follow it
        with `GET /v1/simulation/generations/resources?agentIds={agentId}`.

        Args:
          name: Name of the agent

          capabilities: What the agent handles. Simulation setup tests each one.

          custom_id: Custom identifier for the agent. Must be unique in the project.

          description: Description of the agent

          endpoint: The phone number Roark calls to test the agent.

          industry: The industry the agent serves.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          prompt: The agent's system prompt.

          set_up_tests: Set up the agent's tests once it is created. Off by default. Roark reads the
              agent's prompt, description and website and writes flows, checks and a run plan,
              usually within a few minutes. It places no calls to the agent, so nothing is
              billed per minute. To have Roark call the agent to explore it afterwards,
              request a resource generation (POST /v1/simulation/generations/resources) with
              explore enabled. Setup needs the 'simulation:create' and 'metric:create'
              permissions and is left out for keys without them.

          website_url: The business's website. Simulation setup reads it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/agent",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "capabilities": capabilities,
                    "custom_id": custom_id,
                    "description": description,
                    "endpoint": endpoint,
                    "industry": industry,
                    "industry_description": industry_description,
                    "prompt": prompt,
                    "set_up_tests": set_up_tests,
                    "website_url": website_url,
                },
                agent_create_params.AgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentCreateResponse,
        )

    async def update(
        self,
        agent_id: str,
        *,
        autoimprove: agent_update_params.Autoimprove | Omit = omit,
        capabilities: Optional[
            List[
                Literal[
                    "APPOINTMENT_BOOKING",
                    "FAQ",
                    "IDENTITY_VERIFICATION",
                    "ACCOUNT_MANAGEMENT",
                    "BILLING_AND_PAYMENTS",
                    "ORDER_MANAGEMENT",
                    "TROUBLESHOOTING",
                    "CALL_ROUTING",
                    "LEAD_QUALIFICATION",
                    "COLLECTIONS",
                    "OUTBOUND_CALLING",
                ]
            ]
        ]
        | Omit = omit,
        description: Optional[str] | Omit = omit,
        industry: Optional[
            Literal[
                "HEALTHCARE",
                "FINANCIAL_SERVICES",
                "INSURANCE",
                "DEBT_COLLECTION",
                "RETAIL",
                "TRAVEL_AND_HOSPITALITY",
                "TELECOMMUNICATIONS",
                "TECHNOLOGY",
                "PUBLIC_SECTOR",
                "UTILITIES",
                "LOGISTICS",
                "AUTOMOTIVE",
                "HOME_SERVICES",
                "RESTAURANTS",
                "EDUCATION",
                "RECRUITING_AND_STAFFING",
                "OTHER",
            ]
        ]
        | Omit = omit,
        industry_description: Optional[str] | Omit = omit,
        name: str | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentUpdateResponse:
        """Updates an existing agent by its ID.

        Fields left out keep their values,
        `autoimprove` included.

        Args:
          autoimprove: What Roarky may change on the agent, and how far it takes a fix by itself. A
              field left out stays as it is.

          capabilities: What the agent handles. Simulation setup tests each one.

          description: Description of the agent

          industry: The industry the agent serves.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          name: Name of the agent

          website_url: The business's website. Simulation setup reads it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._put(
            f"/v1/agent/{agent_id}",
            body=await async_maybe_transform(
                {
                    "autoimprove": autoimprove,
                    "capabilities": capabilities,
                    "description": description,
                    "industry": industry,
                    "industry_description": industry_description,
                    "name": name,
                    "website_url": website_url,
                },
                agent_update_params.AgentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentUpdateResponse,
        )

    async def list(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        search_text: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentListResponse:
        """
        Returns a paginated list of agents for the authenticated project.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/agent",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "limit": limit,
                        "search_text": search_text,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            cast_to=AgentListResponse,
        )

    async def build(
        self,
        *,
        job_description: str,
        name: str,
        capabilities: Optional[
            List[
                Literal[
                    "APPOINTMENT_BOOKING",
                    "FAQ",
                    "IDENTITY_VERIFICATION",
                    "ACCOUNT_MANAGEMENT",
                    "BILLING_AND_PAYMENTS",
                    "ORDER_MANAGEMENT",
                    "TROUBLESHOOTING",
                    "CALL_ROUTING",
                    "LEAD_QUALIFICATION",
                    "COLLECTIONS",
                    "OUTBOUND_CALLING",
                ]
            ]
        ]
        | Omit = omit,
        industry: Optional[
            Literal[
                "HEALTHCARE",
                "FINANCIAL_SERVICES",
                "INSURANCE",
                "DEBT_COLLECTION",
                "RETAIL",
                "TRAVEL_AND_HOSPITALITY",
                "TELECOMMUNICATIONS",
                "TECHNOLOGY",
                "PUBLIC_SECTOR",
                "UTILITIES",
                "LOGISTICS",
                "AUTOMOTIVE",
                "HOME_SERVICES",
                "RESTAURANTS",
                "EDUCATION",
                "RECRUITING_AND_STAFFING",
                "OTHER",
            ]
        ]
        | Omit = omit,
        industry_description: Optional[str] | Omit = omit,
        llm: Optional[agent_build_params.Llm] | Omit = omit,
        skip_test_setup: bool | Omit = omit,
        stt: Optional[agent_build_params.Stt] | Omit = omit,
        template: Optional[Literal["HOME_ASSISTANT"]] | Omit = omit,
        tts: Optional[agent_build_params.Tt] | Omit = omit,
        voice: Optional[str] | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentBuildResponse:
        """Creates a new Roark-hosted agent from a one-line job description.

        Roark authors
        the system prompt and hosts the config, so the agent is live and self-improvable
        from creation. Its tests are then set up in the background unless
        `skipTestSetup` is true: follow it with `GET
        /v1/simulation/generations/resources?agentIds={agentId}`. The setup places no
        calls to the agent; to explore it with calls, request a resource generation with
        explore enabled.

        Args:
          job_description: One-line description of what the agent should do. Roark authors the system
              prompt from this.

          name: Name of the agent

          capabilities: What the agent handles. Recorded on the agent, so its simulation setup tests
              each.

          industry: The industry the agent serves. Recorded on the agent, so its simulation setup
              starts from that industry. It also picks the models recommended for whichever of
              `stt`, `llm` and `tts` you leave out.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          llm: Optional text model the hosted agent thinks with. The one recommended for the
              agent's industry when omitted

          skip_test_setup: Leave the agent without generated tests. By default Roark sets them up once the
              agent is live. Roark reads the agent's prompt, description and website and
              writes flows, checks and a run plan, usually within a few minutes. It places no
              calls to the agent, so nothing is billed per minute. To have Roark call the
              agent to explore it afterwards, request a resource generation (POST
              /v1/simulation/generations/resources) with explore enabled. Setup needs the
              'simulation:create' and 'metric:create' permissions and is left out for keys
              without them. Set it to true when you build agents in bulk.

          stt: Optional transcriber the hosted agent hears with. The one recommended for the
              agent's industry when omitted

          template: Build from a template. HOME_ASSISTANT: a voice assistant for a device at home,
              such as a Raspberry Pi with a wake word. The agent runs a fixed starter prompt
              with no opening line, in industry OTHER, with the device tools get_time and
              get_weather as its own tools. It replaces `industry` and `industryDescription`,
              and its prompt is not written from `jobDescription` or `websiteUrl`.

          tts: Optional provider voice the hosted agent speaks with. When omitted along with
              `voice`, a voice on the model recommended for the agent's industry

          voice: Optional display name of the agent's voice. The authored prompt matches its
              delivery to it.

          website_url: The business's website. The agent's prompt is written from the facts it states.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/agent/build",
            body=await async_maybe_transform(
                {
                    "job_description": job_description,
                    "name": name,
                    "capabilities": capabilities,
                    "industry": industry,
                    "industry_description": industry_description,
                    "llm": llm,
                    "skip_test_setup": skip_test_setup,
                    "stt": stt,
                    "template": template,
                    "tts": tts,
                    "voice": voice,
                    "website_url": website_url,
                },
                agent_build_params.AgentBuildParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentBuildResponse,
        )

    async def get_by_id(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGetByIDResponse:
        """
        Returns a specific agent by its ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            f"/v1/agent/{agent_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGetByIDResponse,
        )


class AgentResourceWithRawResponse:
    def __init__(self, agent: AgentResource) -> None:
        self._agent = agent

        self.create = to_raw_response_wrapper(
            agent.create,
        )
        self.update = to_raw_response_wrapper(
            agent.update,
        )
        self.list = to_raw_response_wrapper(
            agent.list,
        )
        self.build = to_raw_response_wrapper(
            agent.build,
        )
        self.get_by_id = to_raw_response_wrapper(
            agent.get_by_id,
        )


class AsyncAgentResourceWithRawResponse:
    def __init__(self, agent: AsyncAgentResource) -> None:
        self._agent = agent

        self.create = async_to_raw_response_wrapper(
            agent.create,
        )
        self.update = async_to_raw_response_wrapper(
            agent.update,
        )
        self.list = async_to_raw_response_wrapper(
            agent.list,
        )
        self.build = async_to_raw_response_wrapper(
            agent.build,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            agent.get_by_id,
        )


class AgentResourceWithStreamingResponse:
    def __init__(self, agent: AgentResource) -> None:
        self._agent = agent

        self.create = to_streamed_response_wrapper(
            agent.create,
        )
        self.update = to_streamed_response_wrapper(
            agent.update,
        )
        self.list = to_streamed_response_wrapper(
            agent.list,
        )
        self.build = to_streamed_response_wrapper(
            agent.build,
        )
        self.get_by_id = to_streamed_response_wrapper(
            agent.get_by_id,
        )


class AsyncAgentResourceWithStreamingResponse:
    def __init__(self, agent: AsyncAgentResource) -> None:
        self._agent = agent

        self.create = async_to_streamed_response_wrapper(
            agent.create,
        )
        self.update = async_to_streamed_response_wrapper(
            agent.update,
        )
        self.list = async_to_streamed_response_wrapper(
            agent.list,
        )
        self.build = async_to_streamed_response_wrapper(
            agent.build,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            agent.get_by_id,
        )

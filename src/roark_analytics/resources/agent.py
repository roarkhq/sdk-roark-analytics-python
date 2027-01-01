# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Optional
from typing_extensions import Literal

import httpx

from ..types import agent_list_params, agent_create_params, agent_update_params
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
from ..types.agent_list_response import AgentListResponse
from ..types.agent_create_response import AgentCreateResponse
from ..types.agent_delete_response import AgentDeleteResponse
from ..types.agent_update_response import AgentUpdateResponse
from ..types.agent_get_by_id_response import AgentGetByIDResponse
from ..types.agent_list_options_response import AgentListOptionsResponse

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
        greeting: Optional[str] | Omit = omit,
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
        job_description: Optional[str] | Omit = omit,
        knowledge_bases: Optional[SequenceNotStr[str]] | Omit = omit,
        language: Optional[str] | Omit = omit,
        llm: Optional[agent_create_params.Llm] | Omit = omit,
        modalities: Optional[List[Literal["voice", "chat", "call"]]] | Omit = omit,
        prompt: Optional[str] | Omit = omit,
        provider: Literal["roark", "custom"] | Omit = omit,
        set_up_metrics: bool | Omit = omit,
        set_up_tests: bool | Omit = omit,
        settings: Optional[agent_create_params.Setting] | Omit = omit,
        stt: Optional[agent_create_params.Stt] | Omit = omit,
        template: Optional[Literal["HOME_ASSISTANT"]] | Omit = omit,
        tools: Optional[SequenceNotStr[str]] | Omit = omit,
        tts: Optional[agent_create_params.Tt] | Omit = omit,
        voice: Optional[str] | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentCreateResponse:
        """Creates a new agent for the authenticated project.

        With `provider: roark`, Roark
        runs the agent: send its `prompt`, a `template`, or a `jobDescription` for Roark
        to write a prompt from, and its first version is live when the request returns.
        It takes voice and chat, or voice alone when it cannot chat, unless `modalities`
        says otherwise. Nobody can reach it until you give it a phone number or start a
        conversation with it. Left out, you run the agent and Roark tests and monitors
        it. Roark sets up its tests only when `setUpTests` is true, in the background
        and with no calls to it: `setup.tests` in the response says which generation to
        follow. Send an `Idempotency-Key` header, so a retry gets the agent the first
        request created.

        Args:
          name: Name of the agent

          capabilities: What the agent handles. Simulation setup tests each one.

          custom_id: Custom identifier for the agent. Must be unique in the project.

          description: Description of the agent

          endpoint: The phone number Roark calls to test the agent. Not for `provider: roark`: Roark
              already reaches that agent.

          greeting: With `provider: roark` only. The line the agent opens a conversation with.

          industry: The industry the agent serves. With `provider: roark` it also picks the models
              recommended for whichever of `stt`, `llm` and `tts` you leave out.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          job_description: With `provider: roark` only. What the agent should do, in plain sentences. When
              you send no `prompt`, Roark writes the prompt and the greeting from it, which
              can take up to a minute. It is also the agent's description unless you send one.

          knowledge_bases: With `provider: roark` only. The ids of the project's knowledge bases the agent
              answers from.

          language: With `provider: roark` only. The language the agent speaks, as ISO 639-1, for
              example en.

          llm: With `provider: roark` only. The text model the agent thinks with. The one
              recommended for the agent's industry when omitted. `GET /v1/agent/options` lists
              them.

          modalities: With `provider: roark` only. Whether the agent talks by voice, in chats, or
              both: `voice`, `chat`. Left out, both, or voice alone when its `llm` cannot run
              a chat (chats run on OPENAI and ANTHROPIC models) or its `template` starts with
              voice.

          prompt: The agent's system prompt. With `provider: roark` it is the prompt the agent
              runs, word for word without the blank space around it, at most 100,000
              characters. Otherwise Roark keeps it for reference.

          provider: Who runs the agent. `roark`: Roark does, and its first version is live once it
              is created. `custom`, or left out: you do, and Roark tests and monitors it. To
              add agents from a voice platform you already use, connect that platform instead.

          set_up_metrics: With `provider: roark` only. Turn on Roark's starter metrics for the agent's
              live calls. Off by default, and billed for each call they run on. It creates a
              metric policy you can change or delete, for this agent, or for every agent when
              this is the project's first. A project gets one: when it already had it, nothing
              is added. It needs the 'metric:create' permission and is refused with 403
              without it.

          set_up_tests: Set up the agent's tests once it is created. Off by default. With `provider:
              roark` the tests run by voice, so an agent that takes only chats is refused with
              400. Roark reads the agent's prompt, description and website and writes flows,
              checks and a run plan, usually within a few minutes. It places no calls to the
              agent, so no call minutes are charged. Writing the tests uses a small amount of
              credit. To have Roark call the agent to explore it afterwards, request a
              resource generation (POST /v1/simulation/generations/resources) with explore
              enabled. It needs the 'simulation:create' and 'metric:create' permissions. For a
              key without them, a connected agent is created without its tests and `provider:
              roark` is refused with 403.

          settings: With `provider: roark` only. Every other setting of the agent's first version,
              such as sub-agents, handoffs, fallback models, turn taking and limits. A setting
              sent both here and in its own field above is refused. When `subAgents` is sent
              it must include `main`, and whatever `main` leaves empty comes from the fields
              above.

          stt: With `provider: roark` only. The transcriber the agent hears with. The one
              recommended for the agent's industry when omitted. `GET /v1/agent/options` lists
              them.

          template: With `provider: roark` only. Build from a template. HOME_ASSISTANT: a voice
              assistant for a device at home, such as a Raspberry Pi with a wake word. The
              agent runs a fixed starter prompt, or the `prompt` you send, with no opening
              line unless you send a `greeting`. It gets industry OTHER and the device tools
              get_time and get_weather as its own tools. It takes voice alone unless you send
              `modalities`, because device tools do not run in chats. It replaces `industry`
              and `industryDescription`, and its prompt is not written from `jobDescription`
              or `websiteUrl`.

          tools: With `provider: roark` only. The ids of the project's tools the agent can call.

          tts: With `provider: roark` only. The voice the agent speaks with. When omitted along
              with `voice`, a voice on the model recommended for the agent's industry. `GET
              /v1/agent/options` lists the voices.

          voice: With `provider: roark` only. The display name of the voice. A prompt Roark
              writes matches its delivery to it. Choose the voice itself with `tts`.

          website_url: The business's website. Simulation setup reads it, and so does Roark when it
              writes the agent's prompt.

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
                    "greeting": greeting,
                    "industry": industry,
                    "industry_description": industry_description,
                    "job_description": job_description,
                    "knowledge_bases": knowledge_bases,
                    "language": language,
                    "llm": llm,
                    "modalities": modalities,
                    "prompt": prompt,
                    "provider": provider,
                    "set_up_metrics": set_up_metrics,
                    "set_up_tests": set_up_tests,
                    "settings": settings,
                    "stt": stt,
                    "template": template,
                    "tools": tools,
                    "tts": tts,
                    "voice": voice,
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
        add_knowledge_bases: List[Union[str, agent_update_params.AgentKnowledgeBasePin]] | Omit = omit,
        add_tools: List[Union[str, agent_update_params.AgentToolPin]] | Omit = omit,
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
        custom_id: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        expected_live_version_id: Optional[str] | Omit = omit,
        greeting: Optional[str] | Omit = omit,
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
        knowledge_bases: Optional[List[Union[str, agent_update_params.AgentKnowledgeBasePin]]] | Omit = omit,
        language: Optional[str] | Omit = omit,
        llm: Optional[agent_update_params.Llm] | Omit = omit,
        modalities: Optional[List[Literal["voice", "chat", "call"]]] | Omit = omit,
        name: str | Omit = omit,
        prompt: Optional[str] | Omit = omit,
        provider: Literal[
            "roark",
            "custom",
            "vapi",
            "retell",
            "elevenlabs",
            "livekit",
            "livekit-self-hosted",
            "bland",
            "kore",
            "google-ces",
            "pipecat-cloud",
            "pipecat-self-hosted",
        ]
        | Omit = omit,
        remove_knowledge_bases: SequenceNotStr[str] | Omit = omit,
        remove_tools: SequenceNotStr[str] | Omit = omit,
        save_as_draft: Optional[bool] | Omit = omit,
        settings: Optional[agent_update_params.Setting] | Omit = omit,
        stt: Optional[agent_update_params.Stt] | Omit = omit,
        summary: Optional[str] | Omit = omit,
        tools: Optional[List[Union[str, agent_update_params.AgentToolPin]]] | Omit = omit,
        tts: Optional[agent_update_params.Tt] | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentUpdateResponse:
        """
        Changes an agent in one call: its prompt, greeting, voice, model, transcriber,
        language, turn taking, tools or knowledge base. Fields left out keep their
        values, `autoimprove` included, and a value the agent already has changes
        nothing, so a repeated request is safe. For an agent Roark runs, a change to its
        prompt, models, tools or other settings goes live as a new version within
        seconds, and conversations in progress finish on the version they started on.
        Send `saveAsDraft: true` to save it on the agent's draft instead. An open draft
        moves onto the new version with its own changes; when both changed the same
        setting, the draft is kept as it was and `update.draft` names what to review,
        which includes settings an earlier version changed. A person can bring that
        draft up to date in the Roark app; over the API, discard it and send its
        settings again with `saveAsDraft: true`. All of the request is saved or none of
        it. A field this update does not know is refused with 400. `PUT` changes only
        what is sent. An agent managed by config as code is refused with 409
        (`agent_config_managed`): change it in your config and apply.

        Args:
          add_knowledge_bases: For an agent Roark runs only. Knowledge bases to give the agent, keeping the
              ones it has. Not together with `knowledgeBases`. An id alone keeps the version
              the agent already has of it, and starts a new one on the latest.

          add_tools: For an agent Roark runs only. Tools to give the main agent, keeping the ones it
              has. Not together with `tools`. An id alone keeps the version the agent already
              has of it, and starts a new one on the latest.

          autoimprove: What Roarky may change on the agent, and how far it takes a fix by itself. A
              field left out stays as it is.

          capabilities: What the agent handles. Simulation setup tests each one.

          custom_id: Custom identifier for the agent. Must be unique in the project. Null clears it.

          description: Description of the agent

          expected_live_version_id: For an agent Roark runs only. The `liveVersion.id` you read. When sent, a change
              to the settings is refused with 409 `agent_live_version_changed` if another
              version went live since. A request that changes no setting is not refused.

          greeting: For an agent Roark runs only. The line the agent opens a conversation with. Null
              leaves the opening to the default.

          industry: The industry the agent serves.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          knowledge_bases: For an agent Roark runs only. The knowledge bases the agent answers from.
              Replaces the list: send [] to remove them all. An id alone keeps the version the
              agent already has of it, and starts a new one on the latest. Null is taken only
              where it is what you read.

          language: For an agent Roark runs only. The language the agent speaks, as ISO 639-1, for
              example en. Null uses the default.

          llm: For an agent Roark runs only. The text model the main agent thinks with, and the
              one chats run on. Another model keeps the tuning it supports: see
              `update.modelSwitch`. Null is taken only where it is what you read.

          modalities: For an agent Roark runs only. Whether the agent talks by voice, in chats, or
              both: `voice`, `chat`. Null is taken only where it is what you read.

          name: Name of the agent

          prompt: The agent's system prompt. For an agent Roark runs it is the main agent's, at
              most 100,000 characters. Otherwise Roark keeps it for reference. Null is taken
              only where it is what you read.

          provider: Who runs the agent. It cannot be changed: leave it out, or send it back as you
              read it.

          remove_knowledge_bases: For an agent Roark runs only. The ids of knowledge bases to take from the agent.
              One it does not have is ignored. Not together with `knowledgeBases`.

          remove_tools: For an agent Roark runs only. The ids of tools to take from the main agent. One
              it does not have is ignored. Not together with `tools`.

          save_as_draft: For an agent Roark runs only. Save the settings on the agent's draft instead of
              making them live. The name, the description and the other fields that have no
              versions are saved at once either way. A value the live version already has is
              not a change, so a draft that holds another one keeps it and `update.draft.kept`
              names it. Off by default.

          settings: For an agent Roark runs only. Any other setting, such as sub-agents, fallback
              models, turn taking and limits. Each one you send is replaced and the others
              stay; null uses the default. `subAgents` replaces every speaker, so send all of
              them, `main` included. A setting with a field of its own above can be sent in
              either place; two different changes to it are refused.

          stt: For an agent Roark runs only. The transcriber the main agent hears with. Another
              model keeps the tuning it supports: see `update.modelSwitch`. Null is taken only
              where it is what you read.

          summary: For an agent Roark runs only. What changed, kept on the new version.

          tools: For an agent Roark runs only. The project's tools the main agent can call.
              Replaces the list: send [] to remove them all. An id alone keeps the version the
              agent already has of it, and starts a new one on the latest. Null is taken only
              where it is what you read.

          tts: For an agent Roark runs only. The voice the main agent speaks with. Another
              model keeps the tuning it supports: see `update.modelSwitch`. Null is taken only
              where it is what you read.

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
                    "add_knowledge_bases": add_knowledge_bases,
                    "add_tools": add_tools,
                    "autoimprove": autoimprove,
                    "capabilities": capabilities,
                    "custom_id": custom_id,
                    "description": description,
                    "expected_live_version_id": expected_live_version_id,
                    "greeting": greeting,
                    "industry": industry,
                    "industry_description": industry_description,
                    "knowledge_bases": knowledge_bases,
                    "language": language,
                    "llm": llm,
                    "modalities": modalities,
                    "name": name,
                    "prompt": prompt,
                    "provider": provider,
                    "remove_knowledge_bases": remove_knowledge_bases,
                    "remove_tools": remove_tools,
                    "save_as_draft": save_as_draft,
                    "settings": settings,
                    "stt": stt,
                    "summary": summary,
                    "tools": tools,
                    "tts": tts,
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
        provider: Literal[
            "roark",
            "custom",
            "vapi",
            "retell",
            "elevenlabs",
            "livekit",
            "livekit-self-hosted",
            "bland",
            "kore",
            "google-ces",
            "pipecat-cloud",
            "pipecat-self-hosted",
        ]
        | Omit = omit,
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
                        "provider": provider,
                        "search_text": search_text,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            cast_to=AgentListResponse,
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
    ) -> AgentDeleteResponse:
        """Soft-deletes an agent by its ID.

        The agent is hidden from all reads and stops
        being attributed to new calls, but its record and history are retained. Fails
        with 409 if the agent is still used by saved simulation run plans; the error
        names each one with its id. Remove the agent from those plans or delete them
        first (GET /v1/simulation/plan?agentId=... lists them). Runs started without
        `saveAsPlan` never block deletion. Note: if the agent syncs from a provider
        integration, also exclude it in the integration settings (or delete the
        integration) so its calls stop reaching Roark.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._delete(
            f"/v1/agent/{agent_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentDeleteResponse,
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
        """Returns a specific agent by its ID.

        For an agent Roark runs it includes the
        settings of the live version, by the names an update takes: read it, change what
        you want and send it back with `PUT /v1/agent/{agentId}`.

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

    def list_options(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentListOptionsResponse:
        """
        Returns the models, transcribers and voices an agent Roark runs can use in this
        project: what you can send as `llm`, `stt` and `tts` when you create an agent
        with `provider: roark`. Also returns what can isolate the voice of the caller,
        with its delay, price and quality.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/agent/options",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentListOptionsResponse,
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
        greeting: Optional[str] | Omit = omit,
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
        job_description: Optional[str] | Omit = omit,
        knowledge_bases: Optional[SequenceNotStr[str]] | Omit = omit,
        language: Optional[str] | Omit = omit,
        llm: Optional[agent_create_params.Llm] | Omit = omit,
        modalities: Optional[List[Literal["voice", "chat", "call"]]] | Omit = omit,
        prompt: Optional[str] | Omit = omit,
        provider: Literal["roark", "custom"] | Omit = omit,
        set_up_metrics: bool | Omit = omit,
        set_up_tests: bool | Omit = omit,
        settings: Optional[agent_create_params.Setting] | Omit = omit,
        stt: Optional[agent_create_params.Stt] | Omit = omit,
        template: Optional[Literal["HOME_ASSISTANT"]] | Omit = omit,
        tools: Optional[SequenceNotStr[str]] | Omit = omit,
        tts: Optional[agent_create_params.Tt] | Omit = omit,
        voice: Optional[str] | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentCreateResponse:
        """Creates a new agent for the authenticated project.

        With `provider: roark`, Roark
        runs the agent: send its `prompt`, a `template`, or a `jobDescription` for Roark
        to write a prompt from, and its first version is live when the request returns.
        It takes voice and chat, or voice alone when it cannot chat, unless `modalities`
        says otherwise. Nobody can reach it until you give it a phone number or start a
        conversation with it. Left out, you run the agent and Roark tests and monitors
        it. Roark sets up its tests only when `setUpTests` is true, in the background
        and with no calls to it: `setup.tests` in the response says which generation to
        follow. Send an `Idempotency-Key` header, so a retry gets the agent the first
        request created.

        Args:
          name: Name of the agent

          capabilities: What the agent handles. Simulation setup tests each one.

          custom_id: Custom identifier for the agent. Must be unique in the project.

          description: Description of the agent

          endpoint: The phone number Roark calls to test the agent. Not for `provider: roark`: Roark
              already reaches that agent.

          greeting: With `provider: roark` only. The line the agent opens a conversation with.

          industry: The industry the agent serves. With `provider: roark` it also picks the models
              recommended for whichever of `stt`, `llm` and `tts` you leave out.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          job_description: With `provider: roark` only. What the agent should do, in plain sentences. When
              you send no `prompt`, Roark writes the prompt and the greeting from it, which
              can take up to a minute. It is also the agent's description unless you send one.

          knowledge_bases: With `provider: roark` only. The ids of the project's knowledge bases the agent
              answers from.

          language: With `provider: roark` only. The language the agent speaks, as ISO 639-1, for
              example en.

          llm: With `provider: roark` only. The text model the agent thinks with. The one
              recommended for the agent's industry when omitted. `GET /v1/agent/options` lists
              them.

          modalities: With `provider: roark` only. Whether the agent talks by voice, in chats, or
              both: `voice`, `chat`. Left out, both, or voice alone when its `llm` cannot run
              a chat (chats run on OPENAI and ANTHROPIC models) or its `template` starts with
              voice.

          prompt: The agent's system prompt. With `provider: roark` it is the prompt the agent
              runs, word for word without the blank space around it, at most 100,000
              characters. Otherwise Roark keeps it for reference.

          provider: Who runs the agent. `roark`: Roark does, and its first version is live once it
              is created. `custom`, or left out: you do, and Roark tests and monitors it. To
              add agents from a voice platform you already use, connect that platform instead.

          set_up_metrics: With `provider: roark` only. Turn on Roark's starter metrics for the agent's
              live calls. Off by default, and billed for each call they run on. It creates a
              metric policy you can change or delete, for this agent, or for every agent when
              this is the project's first. A project gets one: when it already had it, nothing
              is added. It needs the 'metric:create' permission and is refused with 403
              without it.

          set_up_tests: Set up the agent's tests once it is created. Off by default. With `provider:
              roark` the tests run by voice, so an agent that takes only chats is refused with
              400. Roark reads the agent's prompt, description and website and writes flows,
              checks and a run plan, usually within a few minutes. It places no calls to the
              agent, so no call minutes are charged. Writing the tests uses a small amount of
              credit. To have Roark call the agent to explore it afterwards, request a
              resource generation (POST /v1/simulation/generations/resources) with explore
              enabled. It needs the 'simulation:create' and 'metric:create' permissions. For a
              key without them, a connected agent is created without its tests and `provider:
              roark` is refused with 403.

          settings: With `provider: roark` only. Every other setting of the agent's first version,
              such as sub-agents, handoffs, fallback models, turn taking and limits. A setting
              sent both here and in its own field above is refused. When `subAgents` is sent
              it must include `main`, and whatever `main` leaves empty comes from the fields
              above.

          stt: With `provider: roark` only. The transcriber the agent hears with. The one
              recommended for the agent's industry when omitted. `GET /v1/agent/options` lists
              them.

          template: With `provider: roark` only. Build from a template. HOME_ASSISTANT: a voice
              assistant for a device at home, such as a Raspberry Pi with a wake word. The
              agent runs a fixed starter prompt, or the `prompt` you send, with no opening
              line unless you send a `greeting`. It gets industry OTHER and the device tools
              get_time and get_weather as its own tools. It takes voice alone unless you send
              `modalities`, because device tools do not run in chats. It replaces `industry`
              and `industryDescription`, and its prompt is not written from `jobDescription`
              or `websiteUrl`.

          tools: With `provider: roark` only. The ids of the project's tools the agent can call.

          tts: With `provider: roark` only. The voice the agent speaks with. When omitted along
              with `voice`, a voice on the model recommended for the agent's industry. `GET
              /v1/agent/options` lists the voices.

          voice: With `provider: roark` only. The display name of the voice. A prompt Roark
              writes matches its delivery to it. Choose the voice itself with `tts`.

          website_url: The business's website. Simulation setup reads it, and so does Roark when it
              writes the agent's prompt.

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
                    "greeting": greeting,
                    "industry": industry,
                    "industry_description": industry_description,
                    "job_description": job_description,
                    "knowledge_bases": knowledge_bases,
                    "language": language,
                    "llm": llm,
                    "modalities": modalities,
                    "prompt": prompt,
                    "provider": provider,
                    "set_up_metrics": set_up_metrics,
                    "set_up_tests": set_up_tests,
                    "settings": settings,
                    "stt": stt,
                    "template": template,
                    "tools": tools,
                    "tts": tts,
                    "voice": voice,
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
        add_knowledge_bases: List[Union[str, agent_update_params.AgentKnowledgeBasePin]] | Omit = omit,
        add_tools: List[Union[str, agent_update_params.AgentToolPin]] | Omit = omit,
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
        custom_id: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        expected_live_version_id: Optional[str] | Omit = omit,
        greeting: Optional[str] | Omit = omit,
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
        knowledge_bases: Optional[List[Union[str, agent_update_params.AgentKnowledgeBasePin]]] | Omit = omit,
        language: Optional[str] | Omit = omit,
        llm: Optional[agent_update_params.Llm] | Omit = omit,
        modalities: Optional[List[Literal["voice", "chat", "call"]]] | Omit = omit,
        name: str | Omit = omit,
        prompt: Optional[str] | Omit = omit,
        provider: Literal[
            "roark",
            "custom",
            "vapi",
            "retell",
            "elevenlabs",
            "livekit",
            "livekit-self-hosted",
            "bland",
            "kore",
            "google-ces",
            "pipecat-cloud",
            "pipecat-self-hosted",
        ]
        | Omit = omit,
        remove_knowledge_bases: SequenceNotStr[str] | Omit = omit,
        remove_tools: SequenceNotStr[str] | Omit = omit,
        save_as_draft: Optional[bool] | Omit = omit,
        settings: Optional[agent_update_params.Setting] | Omit = omit,
        stt: Optional[agent_update_params.Stt] | Omit = omit,
        summary: Optional[str] | Omit = omit,
        tools: Optional[List[Union[str, agent_update_params.AgentToolPin]]] | Omit = omit,
        tts: Optional[agent_update_params.Tt] | Omit = omit,
        website_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentUpdateResponse:
        """
        Changes an agent in one call: its prompt, greeting, voice, model, transcriber,
        language, turn taking, tools or knowledge base. Fields left out keep their
        values, `autoimprove` included, and a value the agent already has changes
        nothing, so a repeated request is safe. For an agent Roark runs, a change to its
        prompt, models, tools or other settings goes live as a new version within
        seconds, and conversations in progress finish on the version they started on.
        Send `saveAsDraft: true` to save it on the agent's draft instead. An open draft
        moves onto the new version with its own changes; when both changed the same
        setting, the draft is kept as it was and `update.draft` names what to review,
        which includes settings an earlier version changed. A person can bring that
        draft up to date in the Roark app; over the API, discard it and send its
        settings again with `saveAsDraft: true`. All of the request is saved or none of
        it. A field this update does not know is refused with 400. `PUT` changes only
        what is sent. An agent managed by config as code is refused with 409
        (`agent_config_managed`): change it in your config and apply.

        Args:
          add_knowledge_bases: For an agent Roark runs only. Knowledge bases to give the agent, keeping the
              ones it has. Not together with `knowledgeBases`. An id alone keeps the version
              the agent already has of it, and starts a new one on the latest.

          add_tools: For an agent Roark runs only. Tools to give the main agent, keeping the ones it
              has. Not together with `tools`. An id alone keeps the version the agent already
              has of it, and starts a new one on the latest.

          autoimprove: What Roarky may change on the agent, and how far it takes a fix by itself. A
              field left out stays as it is.

          capabilities: What the agent handles. Simulation setup tests each one.

          custom_id: Custom identifier for the agent. Must be unique in the project. Null clears it.

          description: Description of the agent

          expected_live_version_id: For an agent Roark runs only. The `liveVersion.id` you read. When sent, a change
              to the settings is refused with 409 `agent_live_version_changed` if another
              version went live since. A request that changes no setting is not refused.

          greeting: For an agent Roark runs only. The line the agent opens a conversation with. Null
              leaves the opening to the default.

          industry: The industry the agent serves.

          industry_description: The industry in your own words, when none of the listed ones fits. Use it with
              industry OTHER.

          knowledge_bases: For an agent Roark runs only. The knowledge bases the agent answers from.
              Replaces the list: send [] to remove them all. An id alone keeps the version the
              agent already has of it, and starts a new one on the latest. Null is taken only
              where it is what you read.

          language: For an agent Roark runs only. The language the agent speaks, as ISO 639-1, for
              example en. Null uses the default.

          llm: For an agent Roark runs only. The text model the main agent thinks with, and the
              one chats run on. Another model keeps the tuning it supports: see
              `update.modelSwitch`. Null is taken only where it is what you read.

          modalities: For an agent Roark runs only. Whether the agent talks by voice, in chats, or
              both: `voice`, `chat`. Null is taken only where it is what you read.

          name: Name of the agent

          prompt: The agent's system prompt. For an agent Roark runs it is the main agent's, at
              most 100,000 characters. Otherwise Roark keeps it for reference. Null is taken
              only where it is what you read.

          provider: Who runs the agent. It cannot be changed: leave it out, or send it back as you
              read it.

          remove_knowledge_bases: For an agent Roark runs only. The ids of knowledge bases to take from the agent.
              One it does not have is ignored. Not together with `knowledgeBases`.

          remove_tools: For an agent Roark runs only. The ids of tools to take from the main agent. One
              it does not have is ignored. Not together with `tools`.

          save_as_draft: For an agent Roark runs only. Save the settings on the agent's draft instead of
              making them live. The name, the description and the other fields that have no
              versions are saved at once either way. A value the live version already has is
              not a change, so a draft that holds another one keeps it and `update.draft.kept`
              names it. Off by default.

          settings: For an agent Roark runs only. Any other setting, such as sub-agents, fallback
              models, turn taking and limits. Each one you send is replaced and the others
              stay; null uses the default. `subAgents` replaces every speaker, so send all of
              them, `main` included. A setting with a field of its own above can be sent in
              either place; two different changes to it are refused.

          stt: For an agent Roark runs only. The transcriber the main agent hears with. Another
              model keeps the tuning it supports: see `update.modelSwitch`. Null is taken only
              where it is what you read.

          summary: For an agent Roark runs only. What changed, kept on the new version.

          tools: For an agent Roark runs only. The project's tools the main agent can call.
              Replaces the list: send [] to remove them all. An id alone keeps the version the
              agent already has of it, and starts a new one on the latest. Null is taken only
              where it is what you read.

          tts: For an agent Roark runs only. The voice the main agent speaks with. Another
              model keeps the tuning it supports: see `update.modelSwitch`. Null is taken only
              where it is what you read.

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
                    "add_knowledge_bases": add_knowledge_bases,
                    "add_tools": add_tools,
                    "autoimprove": autoimprove,
                    "capabilities": capabilities,
                    "custom_id": custom_id,
                    "description": description,
                    "expected_live_version_id": expected_live_version_id,
                    "greeting": greeting,
                    "industry": industry,
                    "industry_description": industry_description,
                    "knowledge_bases": knowledge_bases,
                    "language": language,
                    "llm": llm,
                    "modalities": modalities,
                    "name": name,
                    "prompt": prompt,
                    "provider": provider,
                    "remove_knowledge_bases": remove_knowledge_bases,
                    "remove_tools": remove_tools,
                    "save_as_draft": save_as_draft,
                    "settings": settings,
                    "stt": stt,
                    "summary": summary,
                    "tools": tools,
                    "tts": tts,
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
        provider: Literal[
            "roark",
            "custom",
            "vapi",
            "retell",
            "elevenlabs",
            "livekit",
            "livekit-self-hosted",
            "bland",
            "kore",
            "google-ces",
            "pipecat-cloud",
            "pipecat-self-hosted",
        ]
        | Omit = omit,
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
                        "provider": provider,
                        "search_text": search_text,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            cast_to=AgentListResponse,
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
    ) -> AgentDeleteResponse:
        """Soft-deletes an agent by its ID.

        The agent is hidden from all reads and stops
        being attributed to new calls, but its record and history are retained. Fails
        with 409 if the agent is still used by saved simulation run plans; the error
        names each one with its id. Remove the agent from those plans or delete them
        first (GET /v1/simulation/plan?agentId=... lists them). Runs started without
        `saveAsPlan` never block deletion. Note: if the agent syncs from a provider
        integration, also exclude it in the integration settings (or delete the
        integration) so its calls stop reaching Roark.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._delete(
            f"/v1/agent/{agent_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentDeleteResponse,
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
        """Returns a specific agent by its ID.

        For an agent Roark runs it includes the
        settings of the live version, by the names an update takes: read it, change what
        you want and send it back with `PUT /v1/agent/{agentId}`.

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

    async def list_options(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentListOptionsResponse:
        """
        Returns the models, transcribers and voices an agent Roark runs can use in this
        project: what you can send as `llm`, `stt` and `tts` when you create an agent
        with `provider: roark`. Also returns what can isolate the voice of the caller,
        with its delay, price and quality.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/agent/options",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentListOptionsResponse,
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
        self.delete = to_raw_response_wrapper(
            agent.delete,
        )
        self.get_by_id = to_raw_response_wrapper(
            agent.get_by_id,
        )
        self.list_options = to_raw_response_wrapper(
            agent.list_options,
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
        self.delete = async_to_raw_response_wrapper(
            agent.delete,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            agent.get_by_id,
        )
        self.list_options = async_to_raw_response_wrapper(
            agent.list_options,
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
        self.delete = to_streamed_response_wrapper(
            agent.delete,
        )
        self.get_by_id = to_streamed_response_wrapper(
            agent.get_by_id,
        )
        self.list_options = to_streamed_response_wrapper(
            agent.list_options,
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
        self.delete = async_to_streamed_response_wrapper(
            agent.delete,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            agent.get_by_id,
        )
        self.list_options = async_to_streamed_response_wrapper(
            agent.list_options,
        )

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable, Optional, overload
from typing_extensions import Literal

import httpx

from ..types import (
    customer_flow_list_params,
    customer_flow_create_params,
    customer_flow_update_params,
    customer_flow_duplicate_params,
    customer_flow_replace_graph_params,
    customer_flow_update_happy_path_params,
)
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
from ..types.flow_step_param import FlowStepParam
from ..types.customer_flow_list_response import CustomerFlowListResponse
from ..types.customer_flow_create_response import CustomerFlowCreateResponse
from ..types.customer_flow_delete_response import CustomerFlowDeleteResponse
from ..types.customer_flow_update_response import CustomerFlowUpdateResponse
from ..types.customer_flow_duplicate_response import CustomerFlowDuplicateResponse
from ..types.customer_flow_get_by_id_response import CustomerFlowGetByIDResponse
from ..types.customer_flow_replace_graph_response import CustomerFlowReplaceGraphResponse
from ..types.customer_flow_update_happy_path_response import CustomerFlowUpdateHappyPathResponse

__all__ = ["CustomerFlowResource", "AsyncCustomerFlowResource"]


class CustomerFlowResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CustomerFlowResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return CustomerFlowResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CustomerFlowResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return CustomerFlowResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        graph: List[FlowStepParam],
        title: str,
        type: Literal["SCRIPTED"],
        agent_expectations: Iterable[customer_flow_create_params.CreateScriptedCustomerFlowInputAgentExpectation]
        | Omit = omit,
        agent_ids: SequenceNotStr[str] | Omit = omit,
        branching_mode: Literal["DETERMINISTIC", "ADAPTIVE"] | Omit = omit,
        description: Optional[str] | Omit = omit,
        folder_id: str | Omit = omit,
        off_script_policy: Optional[customer_flow_create_params.CreateScriptedCustomerFlowInputOffScriptPolicy]
        | Omit = omit,
        script_adherence: Literal["LOOSE", "STRICT"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowCreateResponse:
        """Creates a customer flow.

        A SCRIPTED flow carries a step graph and gets one way
        of running it per path through the graph; an IMPROV flow carries the briefs you
        send. Customer flows replace the older simulation scenarios, so build a flow for
        anything new.

        Args:
          graph: The conversation, as a graph of steps. At most 100 steps across at most 25
              paths. The variants come from the graph: one per path, so they are not sent
              here. A CUSTOMER_TURN describes what the simulated customer says and the persona
              phrases it; a CUSTOMER_VERBATIM_TURN is said word for word.

          agent_ids: Agents this flow exercises. Optional for scripted flows.

          branching_mode: How a run walks the graph. DETERMINISTIC ("Simulate every path" in the app)
              places one call per variant, each following its path exactly whatever the agent
              says. ADAPTIVE ("Adapt to your agent") collapses the paths into one call PER
              PERSONA, on which the simulated customer picks a branch from what the agent
              actually said. Both modes speak the exact authored lines, and neither changes
              how metrics or expectations grade. (DETERMINISTIC is the default.)

          folder_id: A folder to file the flow in, from GET /v1/customer-flow/folder. Omit to leave
              it in no folder.

          script_adherence: How closely a run follows the script. LOOSE (default) hands the whole script to
              the simulated customer as one prompt; it keeps the call moving whatever your
              agent says. STRICT runs the script as a state machine on the agent service: at
              every agent step the simulated customer waits, silent, until your agent has said
              the expected line, and only then moves on. Scripted flows only; STRICT needs the
              agent-service transport and is not available on realtime models. (LOOSE is the
              default.)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        agent_ids: SequenceNotStr[str],
        happy_path: customer_flow_create_params.CreateImprovCustomerFlowInputHappyPath,
        title: str,
        type: Literal["IMPROV"],
        agent_expectations: Iterable[customer_flow_create_params.CreateScriptedCustomerFlowInputAgentExpectation]
        | Omit = omit,
        description: Optional[str] | Omit = omit,
        edge_cases: Iterable[customer_flow_create_params.CreateImprovCustomerFlowInputEdgeCase] | Omit = omit,
        folder_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowCreateResponse:
        """Creates a customer flow.

        A SCRIPTED flow carries a step graph and gets one way
        of running it per path through the graph; an IMPROV flow carries the briefs you
        send. Customer flows replace the older simulation scenarios, so build a flow for
        anything new.

        Args:
          agent_ids: Agents this flow exercises. At least one is required for improv flows.

          happy_path: The way this flow is meant to go.

          edge_cases: Other ways of running it, each inheriting from the happy path what it does not
              name.

          folder_id: A folder to file the flow in, from GET /v1/customer-flow/folder. Omit to leave
              it in no folder.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["graph", "title", "type"], ["agent_ids", "happy_path", "title", "type"])
    def create(
        self,
        *,
        title: str,
        type: Literal["SCRIPTED", "IMPROV"],
        graph: List[FlowStepParam] | Omit = omit,
        agent_expectations: Iterable[customer_flow_create_params.CreateScriptedCustomerFlowInputAgentExpectation]
        | Omit = omit,
        agent_ids: SequenceNotStr[str] | Omit = omit,
        branching_mode: Literal["DETERMINISTIC", "ADAPTIVE"] | Omit = omit,
        description: Optional[str] | Omit = omit,
        folder_id: str | Omit = omit,
        off_script_policy: Optional[customer_flow_create_params.CreateScriptedCustomerFlowInputOffScriptPolicy]
        | Omit = omit,
        script_adherence: Literal["LOOSE", "STRICT"] | Omit = omit,
        happy_path: customer_flow_create_params.CreateImprovCustomerFlowInputHappyPath | Omit = omit,
        edge_cases: Iterable[customer_flow_create_params.CreateImprovCustomerFlowInputEdgeCase] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowCreateResponse:
        return self._post(
            "/v1/customer-flow",
            body=maybe_transform(
                {
                    "title": title,
                    "type": type,
                    "graph": graph,
                    "agent_expectations": agent_expectations,
                    "agent_ids": agent_ids,
                    "branching_mode": branching_mode,
                    "description": description,
                    "folder_id": folder_id,
                    "off_script_policy": off_script_policy,
                    "script_adherence": script_adherence,
                    "happy_path": happy_path,
                    "edge_cases": edge_cases,
                },
                customer_flow_create_params.CustomerFlowCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowCreateResponse,
        )

    def update(
        self,
        flow_id: str,
        *,
        agent_expectations: Iterable[customer_flow_update_params.AgentExpectation] | Omit = omit,
        agent_ids: SequenceNotStr[str] | Omit = omit,
        branching_mode: Literal["DETERMINISTIC", "ADAPTIVE"] | Omit = omit,
        description: Optional[str] | Omit = omit,
        folder_id: Optional[str] | Omit = omit,
        off_script_policy: Optional[customer_flow_update_params.OffScriptPolicy] | Omit = omit,
        script_adherence: Literal["LOOSE", "STRICT"] | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowUpdateResponse:
        """
        Updates a flow's title, description, branching mode, linked agents, flow-level
        expectations or folder. The step graph is replaced through PUT /graph.

        Args:
          agent_expectations: Replaces the flow-level expectations. Omit to leave them unchanged.

          agent_ids: Replaces the linked agents. Omit to leave them unchanged. An improv flow must
              keep at least one; a scripted flow can be left with none.

          branching_mode: Scripted flows only. How a run walks the graph. DETERMINISTIC ("Simulate every
              path" in the app) places one call per variant, each following its path exactly
              whatever the agent says. ADAPTIVE ("Adapt to your agent") collapses the paths
              into one call PER PERSONA, on which the simulated customer picks a branch from
              what the agent actually said. Both modes speak the exact authored lines, and
              neither changes how metrics or expectations grade.

          folder_id: Moves the flow into this folder. Null takes it out of its folder; omit to leave
              it where it is.

          script_adherence: Scripted flows only. How closely a run follows the script. LOOSE (default) hands
              the whole script to the simulated customer as one prompt; it keeps the call
              moving whatever your agent says. STRICT runs the script as a state machine on
              the agent service: at every agent step the simulated customer waits, silent,
              until your agent has said the expected line, and only then moves on. Scripted
              flows only; STRICT needs the agent-service transport and is not available on
              realtime models.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._put(
            f"/v1/customer-flow/{flow_id}",
            body=maybe_transform(
                {
                    "agent_expectations": agent_expectations,
                    "agent_ids": agent_ids,
                    "branching_mode": branching_mode,
                    "description": description,
                    "folder_id": folder_id,
                    "off_script_policy": off_script_policy,
                    "script_adherence": script_adherence,
                    "title": title,
                },
                customer_flow_update_params.CustomerFlowUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowUpdateResponse,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        agent_id: str | Omit = omit,
        folder_id: str | Omit = omit,
        include_subfolders: Literal["true", "false"] | Omit = omit,
        include_system: Literal["true", "false"] | Omit = omit,
        limit: int | Omit = omit,
        search_text: str | Omit = omit,
        type: Literal["SCRIPTED", "IMPROV", "VOICEMAIL"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowListResponse:
        """
        Returns a paginated list of customer flows with their agents, expectations,
        happy path and edge cases. The step graph is the one field omitted: reading it
        walks the project's whole step graph, so it comes back from the single-flow
        endpoint instead. Customer flows are how a project describes what to test; they
        replace the older simulation scenarios.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/customer-flow",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "agent_id": agent_id,
                        "folder_id": folder_id,
                        "include_subfolders": include_subfolders,
                        "include_system": include_system,
                        "limit": limit,
                        "search_text": search_text,
                        "type": type,
                    },
                    customer_flow_list_params.CustomerFlowListParams,
                ),
            ),
            cast_to=CustomerFlowListResponse,
        )

    def delete(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowDeleteResponse:
        """
        Soft-deletes a customer flow along with its edge cases, expectations and (for
        scripted flows) its step graph. Run plans that linked it drop it from their test
        cases.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._delete(
            f"/v1/customer-flow/{flow_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowDeleteResponse,
        )

    def duplicate(
        self,
        flow_id: str,
        *,
        agent_ids: SequenceNotStr[str] | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowDuplicateResponse:
        """Deep-copies a flow into a new project-owned flow.

        The copy carries the source's
        description, branching mode, linked agents, flow-level expectations and
        flow-owned metrics. A scripted flow copies its whole step graph; an improv flow
        copies its variants (personas, briefs, expectations). Duplicating a
        Roark-managed flow is how you customise it. Voicemail flows are Roark-managed
        and cannot be duplicated.

        Args:
          agent_ids: Agents to link on the copy. Omit to carry the source flow's agents over.
              Required when the source is a Roark-managed flow with no agents of its own.

          title: Title for the copy. Defaults to "Copy of" the source flow.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            f"/v1/customer-flow/{flow_id}/duplicate",
            body=maybe_transform(
                {
                    "agent_ids": agent_ids,
                    "title": title,
                },
                customer_flow_duplicate_params.CustomerFlowDuplicateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowDuplicateResponse,
        )

    def get_by_id(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowGetByIDResponse:
        """
        Returns a customer flow with its happy path, edge cases, expectations and linked
        agents. Scripted flows also carry their step graph.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            f"/v1/customer-flow/{flow_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowGetByIDResponse,
        )

    def replace_graph(
        self,
        flow_id: str,
        *,
        graph: List[FlowStepParam],
        allow_unmerge: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowReplaceGraphResponse:
        """Replaces a scripted flow's conversation graph with the tree you send.

        This is a
        full replace, not a merge: a step you omit is removed. Include `nodeId` on a
        step to update the existing one, omit it to create a new step. Where two
        branches rejoin, keep the `mergeIntoNodeIds` references a read gave you.
        Dropping them un-merges those branches and is refused unless `allowUnmerge` is
        set. A change to the set of paths re-seeds how the flow runs, which the response
        reports as `variantsReshaped` along with the resulting happy path and edge
        cases.

        Args:
          graph: The complete graph. This replaces the flow's existing steps rather than merging
              into them.

          allow_unmerge: Confirms a write that drops branches which currently rejoin. Only needed when
              the request omits mergeIntoNodeIds references the flow already had; a faithful
              round trip never needs it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._put(
            f"/v1/customer-flow/{flow_id}/graph",
            body=maybe_transform(
                {
                    "graph": graph,
                    "allow_unmerge": allow_unmerge,
                },
                customer_flow_replace_graph_params.CustomerFlowReplaceGraphParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowReplaceGraphResponse,
        )

    def update_happy_path(
        self,
        flow_id: str,
        *,
        additional_expectations: Iterable[customer_flow_update_happy_path_params.AdditionalExpectation] | Omit = omit,
        environment_id: Optional[str] | Omit = omit,
        hold_instructions: Optional[str] | Omit = omit,
        hold_max_seconds: Optional[int] | Omit = omit,
        hold_mode: Optional[Literal["DEFAULT", "CUSTOM", "NEVER"]] | Omit = omit,
        include_flow_expectations: bool | Omit = omit,
        opening_line: Optional[str] | Omit = omit,
        persona_override_id: Optional[str] | Omit = omit,
        preceded_by_customer_flow_id: Optional[str] | Omit = omit,
        preceded_by_customer_flow_variant_id: Optional[str] | Omit = omit,
        prompt: Optional[str] | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowUpdateHappyPathResponse:
        """
        Updates the happy path's title, persona, environment, brief, hold settings or
        expectations. Omitted fields are left alone; `additionalExpectations` replaces
        the set wholesale rather than appending. Its persona, environment and hold
        settings are what the edge cases inherit, so changing them here changes every
        edge case that does not name its own.

        Args:
          additional_expectations: The expectations graded on this variant only, on top of the flow's own. Sent as
              the complete set: it replaces whatever the variant had, so omit it to leave the
              set alone and send [] to clear it. Improv flows only: a scripted variant's
              expectations come from the agent turns on its path and are rewritten on every
              graph edit.

          hold_instructions: CUSTOM only: when the simulated customer waits quietly, written as instructions
              it follows. It stays silent until the agent speaks again or the longest wait
              runs out, then takes the turn back. Required when holdMode is CUSTOM. Up to 4000
              characters.

          hold_max_seconds: The longest one wait on hold can run, in seconds, from 5 to 600. When it runs
              out the simulated customer takes the turn back. Null uses the default, 180.
              Ignored when holdMode is NEVER.

          hold_mode: How the simulated customer waits quietly on hold while your agent is busy.
              DEFAULT follows Roark's built-in rules: wait when the agent asks for a moment
              ("bear with me", "let me pull that up"), and never in place of answering a
              question. CUSTOM follows holdInstructions. NEVER means this customer never
              holds. Null on an edge case uses the happy path's mode, instructions and longest
              wait together; null on the happy path is DEFAULT. Applies to improv variants and
              to the improvised turns of scripted ones.

          include_flow_expectations: Whether this edge case is graded on the flow's agentExpectations as well as its
              own additionalExpectations. Defaults to true; false grades it on its
              additionalExpectations only.

          persona_override_id: The persona this runs as. Null on an edge case inherits the happy path's.

          prompt: Improv flows only. The brief the simulated customer improvises from. Caller cues
              steer the caller from that point in the brief: `#{emotion:<emotion>}`,
              `#{language:<ISO 639-1 code>}`, `#{noise:<environmentId>}`, and `#{interrupt}`,
              whose sentence says when to cut in on your agent. Cues are voice only. See
              "Caller cues" in the customer flows concept.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._put(
            f"/v1/customer-flow/{flow_id}/happy-path",
            body=maybe_transform(
                {
                    "additional_expectations": additional_expectations,
                    "environment_id": environment_id,
                    "hold_instructions": hold_instructions,
                    "hold_max_seconds": hold_max_seconds,
                    "hold_mode": hold_mode,
                    "include_flow_expectations": include_flow_expectations,
                    "opening_line": opening_line,
                    "persona_override_id": persona_override_id,
                    "preceded_by_customer_flow_id": preceded_by_customer_flow_id,
                    "preceded_by_customer_flow_variant_id": preceded_by_customer_flow_variant_id,
                    "prompt": prompt,
                    "title": title,
                },
                customer_flow_update_happy_path_params.CustomerFlowUpdateHappyPathParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowUpdateHappyPathResponse,
        )


class AsyncCustomerFlowResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCustomerFlowResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCustomerFlowResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCustomerFlowResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncCustomerFlowResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        graph: List[FlowStepParam],
        title: str,
        type: Literal["SCRIPTED"],
        agent_expectations: Iterable[customer_flow_create_params.CreateScriptedCustomerFlowInputAgentExpectation]
        | Omit = omit,
        agent_ids: SequenceNotStr[str] | Omit = omit,
        branching_mode: Literal["DETERMINISTIC", "ADAPTIVE"] | Omit = omit,
        description: Optional[str] | Omit = omit,
        folder_id: str | Omit = omit,
        off_script_policy: Optional[customer_flow_create_params.CreateScriptedCustomerFlowInputOffScriptPolicy]
        | Omit = omit,
        script_adherence: Literal["LOOSE", "STRICT"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowCreateResponse:
        """Creates a customer flow.

        A SCRIPTED flow carries a step graph and gets one way
        of running it per path through the graph; an IMPROV flow carries the briefs you
        send. Customer flows replace the older simulation scenarios, so build a flow for
        anything new.

        Args:
          graph: The conversation, as a graph of steps. At most 100 steps across at most 25
              paths. The variants come from the graph: one per path, so they are not sent
              here. A CUSTOMER_TURN describes what the simulated customer says and the persona
              phrases it; a CUSTOMER_VERBATIM_TURN is said word for word.

          agent_ids: Agents this flow exercises. Optional for scripted flows.

          branching_mode: How a run walks the graph. DETERMINISTIC ("Simulate every path" in the app)
              places one call per variant, each following its path exactly whatever the agent
              says. ADAPTIVE ("Adapt to your agent") collapses the paths into one call PER
              PERSONA, on which the simulated customer picks a branch from what the agent
              actually said. Both modes speak the exact authored lines, and neither changes
              how metrics or expectations grade. (DETERMINISTIC is the default.)

          folder_id: A folder to file the flow in, from GET /v1/customer-flow/folder. Omit to leave
              it in no folder.

          script_adherence: How closely a run follows the script. LOOSE (default) hands the whole script to
              the simulated customer as one prompt; it keeps the call moving whatever your
              agent says. STRICT runs the script as a state machine on the agent service: at
              every agent step the simulated customer waits, silent, until your agent has said
              the expected line, and only then moves on. Scripted flows only; STRICT needs the
              agent-service transport and is not available on realtime models. (LOOSE is the
              default.)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        agent_ids: SequenceNotStr[str],
        happy_path: customer_flow_create_params.CreateImprovCustomerFlowInputHappyPath,
        title: str,
        type: Literal["IMPROV"],
        agent_expectations: Iterable[customer_flow_create_params.CreateScriptedCustomerFlowInputAgentExpectation]
        | Omit = omit,
        description: Optional[str] | Omit = omit,
        edge_cases: Iterable[customer_flow_create_params.CreateImprovCustomerFlowInputEdgeCase] | Omit = omit,
        folder_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowCreateResponse:
        """Creates a customer flow.

        A SCRIPTED flow carries a step graph and gets one way
        of running it per path through the graph; an IMPROV flow carries the briefs you
        send. Customer flows replace the older simulation scenarios, so build a flow for
        anything new.

        Args:
          agent_ids: Agents this flow exercises. At least one is required for improv flows.

          happy_path: The way this flow is meant to go.

          edge_cases: Other ways of running it, each inheriting from the happy path what it does not
              name.

          folder_id: A folder to file the flow in, from GET /v1/customer-flow/folder. Omit to leave
              it in no folder.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["graph", "title", "type"], ["agent_ids", "happy_path", "title", "type"])
    async def create(
        self,
        *,
        title: str,
        type: Literal["SCRIPTED", "IMPROV"],
        graph: List[FlowStepParam] | Omit = omit,
        agent_expectations: Iterable[customer_flow_create_params.CreateScriptedCustomerFlowInputAgentExpectation]
        | Omit = omit,
        agent_ids: SequenceNotStr[str] | Omit = omit,
        branching_mode: Literal["DETERMINISTIC", "ADAPTIVE"] | Omit = omit,
        description: Optional[str] | Omit = omit,
        folder_id: str | Omit = omit,
        off_script_policy: Optional[customer_flow_create_params.CreateScriptedCustomerFlowInputOffScriptPolicy]
        | Omit = omit,
        script_adherence: Literal["LOOSE", "STRICT"] | Omit = omit,
        happy_path: customer_flow_create_params.CreateImprovCustomerFlowInputHappyPath | Omit = omit,
        edge_cases: Iterable[customer_flow_create_params.CreateImprovCustomerFlowInputEdgeCase] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowCreateResponse:
        return await self._post(
            "/v1/customer-flow",
            body=await async_maybe_transform(
                {
                    "title": title,
                    "type": type,
                    "graph": graph,
                    "agent_expectations": agent_expectations,
                    "agent_ids": agent_ids,
                    "branching_mode": branching_mode,
                    "description": description,
                    "folder_id": folder_id,
                    "off_script_policy": off_script_policy,
                    "script_adherence": script_adherence,
                    "happy_path": happy_path,
                    "edge_cases": edge_cases,
                },
                customer_flow_create_params.CustomerFlowCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowCreateResponse,
        )

    async def update(
        self,
        flow_id: str,
        *,
        agent_expectations: Iterable[customer_flow_update_params.AgentExpectation] | Omit = omit,
        agent_ids: SequenceNotStr[str] | Omit = omit,
        branching_mode: Literal["DETERMINISTIC", "ADAPTIVE"] | Omit = omit,
        description: Optional[str] | Omit = omit,
        folder_id: Optional[str] | Omit = omit,
        off_script_policy: Optional[customer_flow_update_params.OffScriptPolicy] | Omit = omit,
        script_adherence: Literal["LOOSE", "STRICT"] | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowUpdateResponse:
        """
        Updates a flow's title, description, branching mode, linked agents, flow-level
        expectations or folder. The step graph is replaced through PUT /graph.

        Args:
          agent_expectations: Replaces the flow-level expectations. Omit to leave them unchanged.

          agent_ids: Replaces the linked agents. Omit to leave them unchanged. An improv flow must
              keep at least one; a scripted flow can be left with none.

          branching_mode: Scripted flows only. How a run walks the graph. DETERMINISTIC ("Simulate every
              path" in the app) places one call per variant, each following its path exactly
              whatever the agent says. ADAPTIVE ("Adapt to your agent") collapses the paths
              into one call PER PERSONA, on which the simulated customer picks a branch from
              what the agent actually said. Both modes speak the exact authored lines, and
              neither changes how metrics or expectations grade.

          folder_id: Moves the flow into this folder. Null takes it out of its folder; omit to leave
              it where it is.

          script_adherence: Scripted flows only. How closely a run follows the script. LOOSE (default) hands
              the whole script to the simulated customer as one prompt; it keeps the call
              moving whatever your agent says. STRICT runs the script as a state machine on
              the agent service: at every agent step the simulated customer waits, silent,
              until your agent has said the expected line, and only then moves on. Scripted
              flows only; STRICT needs the agent-service transport and is not available on
              realtime models.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._put(
            f"/v1/customer-flow/{flow_id}",
            body=await async_maybe_transform(
                {
                    "agent_expectations": agent_expectations,
                    "agent_ids": agent_ids,
                    "branching_mode": branching_mode,
                    "description": description,
                    "folder_id": folder_id,
                    "off_script_policy": off_script_policy,
                    "script_adherence": script_adherence,
                    "title": title,
                },
                customer_flow_update_params.CustomerFlowUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowUpdateResponse,
        )

    async def list(
        self,
        *,
        after: str | Omit = omit,
        agent_id: str | Omit = omit,
        folder_id: str | Omit = omit,
        include_subfolders: Literal["true", "false"] | Omit = omit,
        include_system: Literal["true", "false"] | Omit = omit,
        limit: int | Omit = omit,
        search_text: str | Omit = omit,
        type: Literal["SCRIPTED", "IMPROV", "VOICEMAIL"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowListResponse:
        """
        Returns a paginated list of customer flows with their agents, expectations,
        happy path and edge cases. The step graph is the one field omitted: reading it
        walks the project's whole step graph, so it comes back from the single-flow
        endpoint instead. Customer flows are how a project describes what to test; they
        replace the older simulation scenarios.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/customer-flow",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "agent_id": agent_id,
                        "folder_id": folder_id,
                        "include_subfolders": include_subfolders,
                        "include_system": include_system,
                        "limit": limit,
                        "search_text": search_text,
                        "type": type,
                    },
                    customer_flow_list_params.CustomerFlowListParams,
                ),
            ),
            cast_to=CustomerFlowListResponse,
        )

    async def delete(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowDeleteResponse:
        """
        Soft-deletes a customer flow along with its edge cases, expectations and (for
        scripted flows) its step graph. Run plans that linked it drop it from their test
        cases.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._delete(
            f"/v1/customer-flow/{flow_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowDeleteResponse,
        )

    async def duplicate(
        self,
        flow_id: str,
        *,
        agent_ids: SequenceNotStr[str] | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowDuplicateResponse:
        """Deep-copies a flow into a new project-owned flow.

        The copy carries the source's
        description, branching mode, linked agents, flow-level expectations and
        flow-owned metrics. A scripted flow copies its whole step graph; an improv flow
        copies its variants (personas, briefs, expectations). Duplicating a
        Roark-managed flow is how you customise it. Voicemail flows are Roark-managed
        and cannot be duplicated.

        Args:
          agent_ids: Agents to link on the copy. Omit to carry the source flow's agents over.
              Required when the source is a Roark-managed flow with no agents of its own.

          title: Title for the copy. Defaults to "Copy of" the source flow.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            f"/v1/customer-flow/{flow_id}/duplicate",
            body=await async_maybe_transform(
                {
                    "agent_ids": agent_ids,
                    "title": title,
                },
                customer_flow_duplicate_params.CustomerFlowDuplicateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowDuplicateResponse,
        )

    async def get_by_id(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowGetByIDResponse:
        """
        Returns a customer flow with its happy path, edge cases, expectations and linked
        agents. Scripted flows also carry their step graph.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            f"/v1/customer-flow/{flow_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowGetByIDResponse,
        )

    async def replace_graph(
        self,
        flow_id: str,
        *,
        graph: List[FlowStepParam],
        allow_unmerge: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowReplaceGraphResponse:
        """Replaces a scripted flow's conversation graph with the tree you send.

        This is a
        full replace, not a merge: a step you omit is removed. Include `nodeId` on a
        step to update the existing one, omit it to create a new step. Where two
        branches rejoin, keep the `mergeIntoNodeIds` references a read gave you.
        Dropping them un-merges those branches and is refused unless `allowUnmerge` is
        set. A change to the set of paths re-seeds how the flow runs, which the response
        reports as `variantsReshaped` along with the resulting happy path and edge
        cases.

        Args:
          graph: The complete graph. This replaces the flow's existing steps rather than merging
              into them.

          allow_unmerge: Confirms a write that drops branches which currently rejoin. Only needed when
              the request omits mergeIntoNodeIds references the flow already had; a faithful
              round trip never needs it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._put(
            f"/v1/customer-flow/{flow_id}/graph",
            body=await async_maybe_transform(
                {
                    "graph": graph,
                    "allow_unmerge": allow_unmerge,
                },
                customer_flow_replace_graph_params.CustomerFlowReplaceGraphParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowReplaceGraphResponse,
        )

    async def update_happy_path(
        self,
        flow_id: str,
        *,
        additional_expectations: Iterable[customer_flow_update_happy_path_params.AdditionalExpectation] | Omit = omit,
        environment_id: Optional[str] | Omit = omit,
        hold_instructions: Optional[str] | Omit = omit,
        hold_max_seconds: Optional[int] | Omit = omit,
        hold_mode: Optional[Literal["DEFAULT", "CUSTOM", "NEVER"]] | Omit = omit,
        include_flow_expectations: bool | Omit = omit,
        opening_line: Optional[str] | Omit = omit,
        persona_override_id: Optional[str] | Omit = omit,
        preceded_by_customer_flow_id: Optional[str] | Omit = omit,
        preceded_by_customer_flow_variant_id: Optional[str] | Omit = omit,
        prompt: Optional[str] | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerFlowUpdateHappyPathResponse:
        """
        Updates the happy path's title, persona, environment, brief, hold settings or
        expectations. Omitted fields are left alone; `additionalExpectations` replaces
        the set wholesale rather than appending. Its persona, environment and hold
        settings are what the edge cases inherit, so changing them here changes every
        edge case that does not name its own.

        Args:
          additional_expectations: The expectations graded on this variant only, on top of the flow's own. Sent as
              the complete set: it replaces whatever the variant had, so omit it to leave the
              set alone and send [] to clear it. Improv flows only: a scripted variant's
              expectations come from the agent turns on its path and are rewritten on every
              graph edit.

          hold_instructions: CUSTOM only: when the simulated customer waits quietly, written as instructions
              it follows. It stays silent until the agent speaks again or the longest wait
              runs out, then takes the turn back. Required when holdMode is CUSTOM. Up to 4000
              characters.

          hold_max_seconds: The longest one wait on hold can run, in seconds, from 5 to 600. When it runs
              out the simulated customer takes the turn back. Null uses the default, 180.
              Ignored when holdMode is NEVER.

          hold_mode: How the simulated customer waits quietly on hold while your agent is busy.
              DEFAULT follows Roark's built-in rules: wait when the agent asks for a moment
              ("bear with me", "let me pull that up"), and never in place of answering a
              question. CUSTOM follows holdInstructions. NEVER means this customer never
              holds. Null on an edge case uses the happy path's mode, instructions and longest
              wait together; null on the happy path is DEFAULT. Applies to improv variants and
              to the improvised turns of scripted ones.

          include_flow_expectations: Whether this edge case is graded on the flow's agentExpectations as well as its
              own additionalExpectations. Defaults to true; false grades it on its
              additionalExpectations only.

          persona_override_id: The persona this runs as. Null on an edge case inherits the happy path's.

          prompt: Improv flows only. The brief the simulated customer improvises from. Caller cues
              steer the caller from that point in the brief: `#{emotion:<emotion>}`,
              `#{language:<ISO 639-1 code>}`, `#{noise:<environmentId>}`, and `#{interrupt}`,
              whose sentence says when to cut in on your agent. Cues are voice only. See
              "Caller cues" in the customer flows concept.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._put(
            f"/v1/customer-flow/{flow_id}/happy-path",
            body=await async_maybe_transform(
                {
                    "additional_expectations": additional_expectations,
                    "environment_id": environment_id,
                    "hold_instructions": hold_instructions,
                    "hold_max_seconds": hold_max_seconds,
                    "hold_mode": hold_mode,
                    "include_flow_expectations": include_flow_expectations,
                    "opening_line": opening_line,
                    "persona_override_id": persona_override_id,
                    "preceded_by_customer_flow_id": preceded_by_customer_flow_id,
                    "preceded_by_customer_flow_variant_id": preceded_by_customer_flow_variant_id,
                    "prompt": prompt,
                    "title": title,
                },
                customer_flow_update_happy_path_params.CustomerFlowUpdateHappyPathParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerFlowUpdateHappyPathResponse,
        )


class CustomerFlowResourceWithRawResponse:
    def __init__(self, customer_flow: CustomerFlowResource) -> None:
        self._customer_flow = customer_flow

        self.create = to_raw_response_wrapper(
            customer_flow.create,
        )
        self.update = to_raw_response_wrapper(
            customer_flow.update,
        )
        self.list = to_raw_response_wrapper(
            customer_flow.list,
        )
        self.delete = to_raw_response_wrapper(
            customer_flow.delete,
        )
        self.duplicate = to_raw_response_wrapper(
            customer_flow.duplicate,
        )
        self.get_by_id = to_raw_response_wrapper(
            customer_flow.get_by_id,
        )
        self.replace_graph = to_raw_response_wrapper(
            customer_flow.replace_graph,
        )
        self.update_happy_path = to_raw_response_wrapper(
            customer_flow.update_happy_path,
        )


class AsyncCustomerFlowResourceWithRawResponse:
    def __init__(self, customer_flow: AsyncCustomerFlowResource) -> None:
        self._customer_flow = customer_flow

        self.create = async_to_raw_response_wrapper(
            customer_flow.create,
        )
        self.update = async_to_raw_response_wrapper(
            customer_flow.update,
        )
        self.list = async_to_raw_response_wrapper(
            customer_flow.list,
        )
        self.delete = async_to_raw_response_wrapper(
            customer_flow.delete,
        )
        self.duplicate = async_to_raw_response_wrapper(
            customer_flow.duplicate,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            customer_flow.get_by_id,
        )
        self.replace_graph = async_to_raw_response_wrapper(
            customer_flow.replace_graph,
        )
        self.update_happy_path = async_to_raw_response_wrapper(
            customer_flow.update_happy_path,
        )


class CustomerFlowResourceWithStreamingResponse:
    def __init__(self, customer_flow: CustomerFlowResource) -> None:
        self._customer_flow = customer_flow

        self.create = to_streamed_response_wrapper(
            customer_flow.create,
        )
        self.update = to_streamed_response_wrapper(
            customer_flow.update,
        )
        self.list = to_streamed_response_wrapper(
            customer_flow.list,
        )
        self.delete = to_streamed_response_wrapper(
            customer_flow.delete,
        )
        self.duplicate = to_streamed_response_wrapper(
            customer_flow.duplicate,
        )
        self.get_by_id = to_streamed_response_wrapper(
            customer_flow.get_by_id,
        )
        self.replace_graph = to_streamed_response_wrapper(
            customer_flow.replace_graph,
        )
        self.update_happy_path = to_streamed_response_wrapper(
            customer_flow.update_happy_path,
        )


class AsyncCustomerFlowResourceWithStreamingResponse:
    def __init__(self, customer_flow: AsyncCustomerFlowResource) -> None:
        self._customer_flow = customer_flow

        self.create = async_to_streamed_response_wrapper(
            customer_flow.create,
        )
        self.update = async_to_streamed_response_wrapper(
            customer_flow.update,
        )
        self.list = async_to_streamed_response_wrapper(
            customer_flow.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            customer_flow.delete,
        )
        self.duplicate = async_to_streamed_response_wrapper(
            customer_flow.duplicate,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            customer_flow.get_by_id,
        )
        self.replace_graph = async_to_streamed_response_wrapper(
            customer_flow.replace_graph,
        )
        self.update_happy_path = async_to_streamed_response_wrapper(
            customer_flow.update_happy_path,
        )

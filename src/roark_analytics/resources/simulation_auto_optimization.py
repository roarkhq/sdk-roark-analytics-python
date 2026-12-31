# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Iterable, Optional, overload
from typing_extensions import Literal

import httpx

from ..types import simulation_auto_optimization_list_params, simulation_auto_optimization_start_params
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
from ..types.simulation_auto_optimization_list_response import SimulationAutoOptimizationListResponse
from ..types.simulation_auto_optimization_start_response import SimulationAutoOptimizationStartResponse
from ..types.simulation_auto_optimization_cancel_response import SimulationAutoOptimizationCancelResponse
from ..types.simulation_auto_optimization_get_by_id_response import SimulationAutoOptimizationGetByIDResponse

__all__ = ["SimulationAutoOptimizationResource", "AsyncSimulationAutoOptimizationResource"]


class SimulationAutoOptimizationResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SimulationAutoOptimizationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return SimulationAutoOptimizationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SimulationAutoOptimizationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return SimulationAutoOptimizationResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        simulation_run_plan_job_id: str | Omit = omit,
        status: Literal["RUNNING", "NEEDS_INPUT", "COMPLETED", "CANCELLED", "FAILED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationListResponse:
        """
        Returns the project's auto-optimizations, newest first, a page at a time: pass
        the previous page's `nextCursor` as `after` for the next one. With
        `simulationRunPlanJobId`, returns the one that run is a round of, or an empty
        list when the run is an ordinary one. Every filter given applies.

        Args:
          after: The `nextCursor` of the previous page, for the page after it.

          limit: How many to return, newest first. Default 10, max 25.

          simulation_run_plan_job_id: Only the auto-optimization this run is a round of: one item at most, none when
              the run is an ordinary one.

          status: Only those in this status. Applies with `simulationRunPlanJobId` too.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/simulation/auto-optimization",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "limit": limit,
                        "simulation_run_plan_job_id": simulation_run_plan_job_id,
                        "status": status,
                    },
                    simulation_auto_optimization_list_params.SimulationAutoOptimizationListParams,
                ),
            ),
            cast_to=SimulationAutoOptimizationListResponse,
        )

    def cancel(
        self,
        auto_optimization_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationCancelResponse:
        """Stops an auto-optimization.

        Its status is CANCELLED at once; the round in flight
        is cancelled moments later and shows STOPPED. Rounds that already finished keep
        their results, and a final report is still written when two or more rounds were
        reported. Safe to call more than once: one that has already ended is returned as
        it ended.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auto_optimization_id:
            raise ValueError(
                f"Expected a non-empty value for `auto_optimization_id` but received {auto_optimization_id!r}"
            )
        return self._post(
            f"/v1/simulation/auto-optimization/{auto_optimization_id}/cancel",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationAutoOptimizationCancelResponse,
        )

    def get_by_id(
        self,
        auto_optimization_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationGetByIDResponse:
        """Returns an auto-optimization with its rounds and the questions it asked.

        Poll it
        until `status` is COMPLETED, CANCELLED or FAILED. Read a round's results from
        its runs in `rounds[].simulationRunPlanJobIds`, and the final report from
        `simulationRunGroupId`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auto_optimization_id:
            raise ValueError(
                f"Expected a non-empty value for `auto_optimization_id` but received {auto_optimization_id!r}"
            )
        return self._get(
            f"/v1/simulation/auto-optimization/{auto_optimization_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationAutoOptimizationGetByIDResponse,
        )

    @overload
    def start(
        self,
        *,
        max_rounds: int,
        plan: simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlan,
        spend_cap_usd_micros: int,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        save_as_plan: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        """Runs a simulation in rounds.

        The first round is the whole simulation. After each
        round it confirms what the agent got wrong, sharpens the tests within the
        `capabilities` it was given, and runs again, until a round finds nothing new,
        `maxRounds` is reached, or the next round would pass `spendCapUsdMicros`. The
        plan you name is left as it is: the rounds run on a copy of it. Name the
        simulation as for POST /v1/simulation/run: `planId`, `planConfigKey`, `plan` or
        `template`. Run values are not taken, so a plan whose variables have no values
        is refused. Returns at once, before the first round has started. Poll GET
        /v1/simulation/auto-optimization/{autoOptimizationId} until `status` is
        COMPLETED, CANCELLED or FAILED; each round's runs are listed under `rounds`.
        Running out of credit is not refused here: the auto-optimization starts, then
        fails with `errorMessage` saying why. Needs `simulation:run`, and
        `simulation:create` with `plan` or `template`. Send an `Idempotency-Key` header
        to retry safely.

        Args:
          max_rounds: The most rounds it runs, the first included. 1 to 12.

          plan: The simulation to run: what to call, who calls it, and what to measure.

          spend_cap_usd_micros: The limit on what it spends on its conversations and its own analysis, in
              millionths of a dollar: a whole number from 10,000 (one cent) to 2,000,000,000
              (2,000 dollars). It starts no round whose expected cost would take it past the
              cap, and is refused at the start when one round of the simulation is already
              expected to cost more. A round that has started is not cut short: a call is
              expected to last 2.5 minutes and is charged for as long as it lasts, up to the
              plan's `maxSimulationDurationSeconds`, so a round of long calls can end past the
              cap. The next round is then expected to cost as much per conversation as that
              one did.

          capabilities: What it may change between rounds. ADD_METRICS adds checks to the plan it runs
              (needs `metric:create`), EDIT_METRICS rewrites the rule of a check in place,
              everywhere the check is used (needs `metric:update`). ADD_FLOWS and EDIT_FLOWS
              (need `simulation:create` and `simulation:update`) are accepted and kept, but it
              does not change flows yet, so with only those it changes nothing. Left out, it
              gets every capability your key's permissions cover. Naming one your key lacks
              the permission for is refused. An empty array lets it change nothing: it only
              reruns.

          save_as_plan: Keeps this configuration as a run plan, listed by GET /v1/simulation/plan and
              re-runnable with `planId`. Requires `plan.name`, since a plan you meant to keep
              should not be filed under a generated one. Omitted or false gives a one-off. The
              run still needs a plan to execute, so one is created either way, but it is
              hidden: it carries this run and nothing else.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def start(
        self,
        *,
        max_rounds: int,
        plan_id: str,
        spend_cap_usd_micros: int,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        """Runs a simulation in rounds.

        The first round is the whole simulation. After each
        round it confirms what the agent got wrong, sharpens the tests within the
        `capabilities` it was given, and runs again, until a round finds nothing new,
        `maxRounds` is reached, or the next round would pass `spendCapUsdMicros`. The
        plan you name is left as it is: the rounds run on a copy of it. Name the
        simulation as for POST /v1/simulation/run: `planId`, `planConfigKey`, `plan` or
        `template`. Run values are not taken, so a plan whose variables have no values
        is refused. Returns at once, before the first round has started. Poll GET
        /v1/simulation/auto-optimization/{autoOptimizationId} until `status` is
        COMPLETED, CANCELLED or FAILED; each round's runs are listed under `rounds`.
        Running out of credit is not refused here: the auto-optimization starts, then
        fails with `errorMessage` saying why. Needs `simulation:run`, and
        `simulation:create` with `plan` or `template`. Send an `Idempotency-Key` header
        to retry safely.

        Args:
          max_rounds: The most rounds it runs, the first included. 1 to 12.

          plan_id: The run plan to run, saved or hidden. Rename or unhide it with `PUT
              /v1/simulation/plan/{planId}`.

          spend_cap_usd_micros: The limit on what it spends on its conversations and its own analysis, in
              millionths of a dollar: a whole number from 10,000 (one cent) to 2,000,000,000
              (2,000 dollars). It starts no round whose expected cost would take it past the
              cap, and is refused at the start when one round of the simulation is already
              expected to cost more. A round that has started is not cut short: a call is
              expected to last 2.5 minutes and is charged for as long as it lasts, up to the
              plan's `maxSimulationDurationSeconds`, so a round of long calls can end past the
              cap. The next round is then expected to cost as much per conversation as that
              one did.

          capabilities: What it may change between rounds. ADD_METRICS adds checks to the plan it runs
              (needs `metric:create`), EDIT_METRICS rewrites the rule of a check in place,
              everywhere the check is used (needs `metric:update`). ADD_FLOWS and EDIT_FLOWS
              (need `simulation:create` and `simulation:update`) are accepted and kept, but it
              does not change flows yet, so with only those it changes nothing. Left out, it
              gets every capability your key's permissions cover. Naming one your key lacks
              the permission for is refused. An empty array lets it change nothing: it only
              reruns.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def start(
        self,
        *,
        max_rounds: int,
        plan_config_key: str,
        spend_cap_usd_micros: int,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        """Runs a simulation in rounds.

        The first round is the whole simulation. After each
        round it confirms what the agent got wrong, sharpens the tests within the
        `capabilities` it was given, and runs again, until a round finds nothing new,
        `maxRounds` is reached, or the next round would pass `spendCapUsdMicros`. The
        plan you name is left as it is: the rounds run on a copy of it. Name the
        simulation as for POST /v1/simulation/run: `planId`, `planConfigKey`, `plan` or
        `template`. Run values are not taken, so a plan whose variables have no values
        is refused. Returns at once, before the first round has started. Poll GET
        /v1/simulation/auto-optimization/{autoOptimizationId} until `status` is
        COMPLETED, CANCELLED or FAILED; each round's runs are listed under `rounds`.
        Running out of credit is not refused here: the auto-optimization starts, then
        fails with `errorMessage` saying why. Needs `simulation:run`, and
        `simulation:create` with `plan` or `template`. Send an `Idempotency-Key` header
        to retry safely.

        Args:
          max_rounds: The most rounds it runs, the first included. 1 to 12.

          plan_config_key: The config key of a plan to run, as applied from config as code
              (`simulationPlan/<name>`). Runs a config-managed plan by name, with no id
              lookup. Unique per project.

          spend_cap_usd_micros: The limit on what it spends on its conversations and its own analysis, in
              millionths of a dollar: a whole number from 10,000 (one cent) to 2,000,000,000
              (2,000 dollars). It starts no round whose expected cost would take it past the
              cap, and is refused at the start when one round of the simulation is already
              expected to cost more. A round that has started is not cut short: a call is
              expected to last 2.5 minutes and is charged for as long as it lasts, up to the
              plan's `maxSimulationDurationSeconds`, so a round of long calls can end past the
              cap. The next round is then expected to cost as much per conversation as that
              one did.

          capabilities: What it may change between rounds. ADD_METRICS adds checks to the plan it runs
              (needs `metric:create`), EDIT_METRICS rewrites the rule of a check in place,
              everywhere the check is used (needs `metric:update`). ADD_FLOWS and EDIT_FLOWS
              (need `simulation:create` and `simulation:update`) are accepted and kept, but it
              does not change flows yet, so with only those it changes nothing. Left out, it
              gets every capability your key's permissions cover. Naming one your key lacks
              the permission for is refused. An empty array lets it change nothing: it only
              reruns.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def start(
        self,
        *,
        agent_endpoints: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanAgentEndpoint
        ],
        direction: Literal["INBOUND", "OUTBOUND"],
        max_rounds: int,
        spend_cap_usd_micros: int,
        template: str,
        additional_metrics: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanMetric
        ]
        | Omit = omit,
        calls_per_second: Optional[float] | Omit = omit,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        code_switching: bool | Omit = omit,
        comparison_baseline: Optional[str] | Omit = omit,
        comparison_values: List[Union[str, simulation_auto_optimization_start_params.ComparisonArm]] | Omit = omit,
        end_call_phrases: SequenceNotStr[str] | Omit = omit,
        end_call_reasons: SequenceNotStr[str] | Omit = omit,
        enrich_with_live_conversation: bool | Omit = omit,
        environment_id: str | Omit = omit,
        execution_mode: Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"] | Omit = omit,
        flow_sequences: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanFlowSequence
        ]
        | Omit = omit,
        flows: Iterable[simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanFlow]
        | Omit = omit,
        iteration_count: int | Omit = omit,
        knowledge_base_document_ids: SequenceNotStr[str] | Omit = omit,
        languages: SequenceNotStr[str] | Omit = omit,
        max_concurrent_jobs: int | Omit = omit,
        max_invalidated_retries: int | Omit = omit,
        max_no_response_retries: int | Omit = omit,
        max_simulation_duration_seconds: int | Omit = omit,
        name: str | Omit = omit,
        no_response_retry_backoff_seconds: int | Omit = omit,
        persona_id: str | Omit = omit,
        questions: Iterable[simulation_auto_optimization_start_params.StartAutoOptimizationFromTemplateQuestion]
        | Omit = omit,
        ramp_up_seconds: Optional[int] | Omit = omit,
        save_as_plan: bool | Omit = omit,
        screening_expected_responses: str | Omit = omit,
        silence_timeout_seconds: int | Omit = omit,
        tool_definition_ids: SequenceNotStr[str] | Omit = omit,
        voicemail_expected_script: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        """Runs a simulation in rounds.

        The first round is the whole simulation. After each
        round it confirms what the agent got wrong, sharpens the tests within the
        `capabilities` it was given, and runs again, until a round finds nothing new,
        `maxRounds` is reached, or the next round would pass `spendCapUsdMicros`. The
        plan you name is left as it is: the rounds run on a copy of it. Name the
        simulation as for POST /v1/simulation/run: `planId`, `planConfigKey`, `plan` or
        `template`. Run values are not taken, so a plan whose variables have no values
        is refused. Returns at once, before the first round has started. Poll GET
        /v1/simulation/auto-optimization/{autoOptimizationId} until `status` is
        COMPLETED, CANCELLED or FAILED; each round's runs are listed under `rounds`.
        Running out of credit is not refused here: the auto-optimization starts, then
        fails with `errorMessage` saying why. Needs `simulation:run`, and
        `simulation:create` with `plan` or `template`. Send an `Idempotency-Key` header
        to retry safely.

        Args:
          agent_endpoints: The agent endpoints to call. No template can know these.

          direction: Direction of the simulation (INBOUND or OUTBOUND)

          max_rounds: The most rounds it runs, the first included. 1 to 12.

          spend_cap_usd_micros: The limit on what it spends on its conversations and its own analysis, in
              millionths of a dollar: a whole number from 10,000 (one cent) to 2,000,000,000
              (2,000 dollars). It starts no round whose expected cost would take it past the
              cap, and is refused at the start when one round of the simulation is already
              expected to cost more. A round that has started is not cut short: a call is
              expected to last 2.5 minutes and is charged for as long as it lasts, up to the
              plan's `maxSimulationDurationSeconds`, so a round of long calls can end past the
              cap. The next round is then expected to cost as much per conversation as that
              one did.

          template: The template to run, as listed by GET /v1/simulation/template.

          additional_metrics: Metrics to collect on top of the template's own, referenced by `id` or `slug`
              like a plan's `metrics`. The template's metrics and checks always run; naming
              one of them here again keeps it once, with the success criteria you set on it.

          calls_per_second: The most simulations a run starts per second (0.01-10), fractional allowed: 0.2
              starts one every 5 seconds. Omitted or `null` starts them as fast as
              `maxConcurrentJobs` allows. The concurrency limit still applies on top, so a run
              holds the rate only while calls last under `maxConcurrentJobs` /
              `callsPerSecond` seconds. A run reports the rate it achieved as
              `dialRate.achievedCallsPerSecond`. A rate above the project's concurrency limit
              / 30 is refused with 400: that limit could only hold it with calls under 30
              seconds.

          capabilities: What it may change between rounds. ADD_METRICS adds checks to the plan it runs
              (needs `metric:create`), EDIT_METRICS rewrites the rule of a check in place,
              everywhere the check is used (needs `metric:update`). ADD_FLOWS and EDIT_FLOWS
              (need `simulation:create` and `simulation:update`) are accepted and kept, but it
              does not change flows yet, so with only those it changes nothing. Left out, it
              gets every capability your key's permissions cover. Naming one your key lacks
              the permission for is refused. An empty array lets it change nothing: it only
              reruns.

          code_switching: For `multilingual`: callers who mix each language with English, in place of
              native speakers.

          comparison_baseline: The sweep's reference value, shown first in the results. Defaults to the
              template's own baseline, as returned by GET /v1/simulation/template. Whether a
              value did significantly worse does not depend on it: that is decided against
              every other value combined. Send it with `comparisonValues` and it must be one
              of them, or the request is rejected: anchoring every difference to an arm the
              run never made would measure it against nothing. Leave it out and the template's
              own baseline is used, and quietly dropped if your narrowing excluded it, since
              that one you did not choose.

          comparison_values: The arms of the sweep to run, for a template that sweeps one (GET
              /v1/simulation/template returns `sweep.property` for those that do). This is
              what the run costs: the flow is called once per arm, so ten arms is ten times
              the calls of one. Omit it to run every value the property has, plain, which for
              `accent-handling` is more than twenty. Send a subset to narrow it, for example
              the three accents you actually serve. An object entry pins something on that arm
              only, such as a noise level per bed on `background-noise-robustness`: `{
              "value": "OFFICE", "backgroundNoiseVolume": 0.6 }` plays OFFICE at 60% while the
              other beds keep the default. See `POST /v1/simulation/plan`.

          end_call_phrases: Phrases that trigger end of call. Empty array disables the feature.

          end_call_reasons: Semantic conditions that trigger end of call. The LLM evaluates the conversation
              against these conditions. Defaults to the template's `defaultEndCallReasons`, as
              returned by GET /v1/simulation/template. Pass an empty array to run with none.

          enrich_with_live_conversation: Merge the customer's own recording of the real call into each simulation, so
              metrics can be scored against the live leg as well as the simulated one. This is
              the API equivalent of the dashboard's live-enrichment toggle. With this on, the
              run provisions a phone number and holds each call open for up to 15 minutes
              waiting for a matching call to be posted to POST /v1/call. A call matches on the
              provisioned number (`roarkPhoneNumber` on the job) with a start time inside the
              simulation window. If nothing arrives, the simulation still completes and any
              `LIVE`-sourced metric produces no value. Required by any metric whose
              `requiresLiveConversation` is true: without it that metric is silently skipped.

          environment_id: For `question-answer-check`: the environment the calls run in.

          execution_mode: Execution mode (PARALLEL or SEQUENTIAL)

          flow_sequences: Flow sequences to run: flows one simulated customer goes through in order, in
              the same shape a run plan takes them. Only on templates whose `flowSequences` is
              not null in GET /v1/simulation/template. Required, with at least one sequence,
              on `memory-across-conversations`, whose Memory Accuracy grades each conversation
              after the first against the earlier ones. That template takes no `flows`.

          flows: The flows to run, in the same shape a run plan takes them. Required when the
              template lists no flows of its own: it presets what to measure, and this says
              what to measure it on. Optional when it does, where these REPLACE the ones it
              would have run, so you can narrow a suite to the cases you care about. Either
              way, GET /v1/simulation/template lists the flows and variant ids each template
              covers. On a template that sweeps a property, every value runs exactly what you
              select here: the happy path, the edge cases you name, or `edgeCases: "ALL"`.
              Each selected case is a call per value per iteration, so naming three edge cases
              triples the run.

          iteration_count: Runs per test case (1-10000). Defaults to 1, or to 6 for a template that sweeps
              a property. A sweep needs at least 5 calls per value (test cases per value times
              iterations) to compare its values, and a lower count is refused with 400.

          knowledge_base_document_ids: For `knowledge-base-grounding`: the knowledge base documents to ground against.
              Left out, the whole project knowledge base.

          languages: For `multilingual`: the languages to test, as persona language codes. Every flow
              runs once per language, placed by that language’s caller.

          max_concurrent_jobs: Maximum number of concurrent simulation jobs

          max_invalidated_retries: How many more times to run a test case when an attempt is invalidated (0-3). 0
              turns retries off. An attempt is invalidated when it cannot be scored: your
              agent never responded, a strict flow went off script at a step that invalidates
              the call, the call ended before a stage its flow requires, or an issue on
              Roark’s side affected it. Failed checks are never retried. Each retry is a
              separate attempt, so a plan retrying N times can place up to N + 1 calls per
              test case. A retry is billed like any other attempt, except that calls
              invalidated because nobody spoke, or by an issue on Roark’s side, are never
              charged. A retry after your agent never responded waits
              `noResponseRetryBackoffSeconds`; any other retry starts straight away. Every
              invalidated attempt stays on the run with its own call, and the run settles once
              each test case has a final attempt. A flow sequence step is retried only when
              your agent never responded: the sequence decides a step as soon as its call
              ends. Defaults to 0.

          max_no_response_retries: Deprecated: use `maxInvalidatedRetries`, which retries every invalidated
              attempt, not only those your agent never responded on. Still accepted (0-10) and
              read as `maxInvalidatedRetries`, capped at 3; ignored when
              `maxInvalidatedRetries` is given.

          max_simulation_duration_seconds: Defaults to the template's `defaultMaxSimulationDurationSeconds`, as returned by
              GET /v1/simulation/template.

          name: What to call this. Defaults to the template's name and the date, and required
              with `saveAsPlan`.

          no_response_retry_backoff_seconds: Seconds the retry of an attempt your agent never responded on waits before it
              dials (30-600). Any other retry starts straight away. Only used when
              `maxInvalidatedRetries` is above 0.

          persona_id: For `question-answer-check`: the persona that asks the questions.

          questions: For the `question-answer-check` template: the questions to ask and the answer
              expected for each. Every question runs as its own graded call.

          ramp_up_seconds: Seconds over which the rate climbs linearly from 0 to `callsPerSecond` (0-3600).
              Omitted, `null` or 0 starts at the full rate. Only used with `callsPerSecond`.

          save_as_plan: Keeps the resolved configuration as a run plan, listed by GET
              /v1/simulation/plan and re-runnable with `planId`. Requires `name`.

          screening_expected_responses: For `call-screening`: what the agent should say when a screener asks who is
              calling and why.

          silence_timeout_seconds: Timeout in seconds for silence detection

          tool_definition_ids: For `tool-call-accuracy`: the tools to grade, by tool definition id. Left out,
              every tool the agent has is graded.

          voicemail_expected_script: For `voicemail-testing`: the message the agent should leave.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["max_rounds", "plan", "spend_cap_usd_micros"],
        ["max_rounds", "plan_id", "spend_cap_usd_micros"],
        ["max_rounds", "plan_config_key", "spend_cap_usd_micros"],
        ["agent_endpoints", "direction", "max_rounds", "spend_cap_usd_micros", "template"],
    )
    def start(
        self,
        *,
        max_rounds: int,
        spend_cap_usd_micros: int,
        plan: simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlan | Omit = omit,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        save_as_plan: bool | Omit = omit,
        plan_id: str | Omit = omit,
        plan_config_key: str | Omit = omit,
        agent_endpoints: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanAgentEndpoint
        ]
        | Omit = omit,
        direction: Literal["INBOUND", "OUTBOUND"] | Omit = omit,
        template: str | Omit = omit,
        additional_metrics: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanMetric
        ]
        | Omit = omit,
        calls_per_second: Optional[float] | Omit = omit,
        code_switching: bool | Omit = omit,
        comparison_baseline: Optional[str] | Omit = omit,
        comparison_values: List[Union[str, simulation_auto_optimization_start_params.ComparisonArm]] | Omit = omit,
        end_call_phrases: SequenceNotStr[str] | Omit = omit,
        end_call_reasons: SequenceNotStr[str] | Omit = omit,
        enrich_with_live_conversation: bool | Omit = omit,
        environment_id: str | Omit = omit,
        execution_mode: Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"] | Omit = omit,
        flow_sequences: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanFlowSequence
        ]
        | Omit = omit,
        flows: Iterable[simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanFlow]
        | Omit = omit,
        iteration_count: int | Omit = omit,
        knowledge_base_document_ids: SequenceNotStr[str] | Omit = omit,
        languages: SequenceNotStr[str] | Omit = omit,
        max_concurrent_jobs: int | Omit = omit,
        max_invalidated_retries: int | Omit = omit,
        max_no_response_retries: int | Omit = omit,
        max_simulation_duration_seconds: int | Omit = omit,
        name: str | Omit = omit,
        no_response_retry_backoff_seconds: int | Omit = omit,
        persona_id: str | Omit = omit,
        questions: Iterable[simulation_auto_optimization_start_params.StartAutoOptimizationFromTemplateQuestion]
        | Omit = omit,
        ramp_up_seconds: Optional[int] | Omit = omit,
        screening_expected_responses: str | Omit = omit,
        silence_timeout_seconds: int | Omit = omit,
        tool_definition_ids: SequenceNotStr[str] | Omit = omit,
        voicemail_expected_script: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        return self._post(
            "/v1/simulation/auto-optimization",
            body=maybe_transform(
                {
                    "max_rounds": max_rounds,
                    "spend_cap_usd_micros": spend_cap_usd_micros,
                    "plan": plan,
                    "capabilities": capabilities,
                    "save_as_plan": save_as_plan,
                    "plan_id": plan_id,
                    "plan_config_key": plan_config_key,
                    "agent_endpoints": agent_endpoints,
                    "direction": direction,
                    "template": template,
                    "additional_metrics": additional_metrics,
                    "calls_per_second": calls_per_second,
                    "code_switching": code_switching,
                    "comparison_baseline": comparison_baseline,
                    "comparison_values": comparison_values,
                    "end_call_phrases": end_call_phrases,
                    "end_call_reasons": end_call_reasons,
                    "enrich_with_live_conversation": enrich_with_live_conversation,
                    "environment_id": environment_id,
                    "execution_mode": execution_mode,
                    "flow_sequences": flow_sequences,
                    "flows": flows,
                    "iteration_count": iteration_count,
                    "knowledge_base_document_ids": knowledge_base_document_ids,
                    "languages": languages,
                    "max_concurrent_jobs": max_concurrent_jobs,
                    "max_invalidated_retries": max_invalidated_retries,
                    "max_no_response_retries": max_no_response_retries,
                    "max_simulation_duration_seconds": max_simulation_duration_seconds,
                    "name": name,
                    "no_response_retry_backoff_seconds": no_response_retry_backoff_seconds,
                    "persona_id": persona_id,
                    "questions": questions,
                    "ramp_up_seconds": ramp_up_seconds,
                    "screening_expected_responses": screening_expected_responses,
                    "silence_timeout_seconds": silence_timeout_seconds,
                    "tool_definition_ids": tool_definition_ids,
                    "voicemail_expected_script": voicemail_expected_script,
                },
                simulation_auto_optimization_start_params.SimulationAutoOptimizationStartParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationAutoOptimizationStartResponse,
        )


class AsyncSimulationAutoOptimizationResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSimulationAutoOptimizationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSimulationAutoOptimizationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSimulationAutoOptimizationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncSimulationAutoOptimizationResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        simulation_run_plan_job_id: str | Omit = omit,
        status: Literal["RUNNING", "NEEDS_INPUT", "COMPLETED", "CANCELLED", "FAILED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationListResponse:
        """
        Returns the project's auto-optimizations, newest first, a page at a time: pass
        the previous page's `nextCursor` as `after` for the next one. With
        `simulationRunPlanJobId`, returns the one that run is a round of, or an empty
        list when the run is an ordinary one. Every filter given applies.

        Args:
          after: The `nextCursor` of the previous page, for the page after it.

          limit: How many to return, newest first. Default 10, max 25.

          simulation_run_plan_job_id: Only the auto-optimization this run is a round of: one item at most, none when
              the run is an ordinary one.

          status: Only those in this status. Applies with `simulationRunPlanJobId` too.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/simulation/auto-optimization",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "limit": limit,
                        "simulation_run_plan_job_id": simulation_run_plan_job_id,
                        "status": status,
                    },
                    simulation_auto_optimization_list_params.SimulationAutoOptimizationListParams,
                ),
            ),
            cast_to=SimulationAutoOptimizationListResponse,
        )

    async def cancel(
        self,
        auto_optimization_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationCancelResponse:
        """Stops an auto-optimization.

        Its status is CANCELLED at once; the round in flight
        is cancelled moments later and shows STOPPED. Rounds that already finished keep
        their results, and a final report is still written when two or more rounds were
        reported. Safe to call more than once: one that has already ended is returned as
        it ended.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auto_optimization_id:
            raise ValueError(
                f"Expected a non-empty value for `auto_optimization_id` but received {auto_optimization_id!r}"
            )
        return await self._post(
            f"/v1/simulation/auto-optimization/{auto_optimization_id}/cancel",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationAutoOptimizationCancelResponse,
        )

    async def get_by_id(
        self,
        auto_optimization_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationGetByIDResponse:
        """Returns an auto-optimization with its rounds and the questions it asked.

        Poll it
        until `status` is COMPLETED, CANCELLED or FAILED. Read a round's results from
        its runs in `rounds[].simulationRunPlanJobIds`, and the final report from
        `simulationRunGroupId`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auto_optimization_id:
            raise ValueError(
                f"Expected a non-empty value for `auto_optimization_id` but received {auto_optimization_id!r}"
            )
        return await self._get(
            f"/v1/simulation/auto-optimization/{auto_optimization_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationAutoOptimizationGetByIDResponse,
        )

    @overload
    async def start(
        self,
        *,
        max_rounds: int,
        plan: simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlan,
        spend_cap_usd_micros: int,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        save_as_plan: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        """Runs a simulation in rounds.

        The first round is the whole simulation. After each
        round it confirms what the agent got wrong, sharpens the tests within the
        `capabilities` it was given, and runs again, until a round finds nothing new,
        `maxRounds` is reached, or the next round would pass `spendCapUsdMicros`. The
        plan you name is left as it is: the rounds run on a copy of it. Name the
        simulation as for POST /v1/simulation/run: `planId`, `planConfigKey`, `plan` or
        `template`. Run values are not taken, so a plan whose variables have no values
        is refused. Returns at once, before the first round has started. Poll GET
        /v1/simulation/auto-optimization/{autoOptimizationId} until `status` is
        COMPLETED, CANCELLED or FAILED; each round's runs are listed under `rounds`.
        Running out of credit is not refused here: the auto-optimization starts, then
        fails with `errorMessage` saying why. Needs `simulation:run`, and
        `simulation:create` with `plan` or `template`. Send an `Idempotency-Key` header
        to retry safely.

        Args:
          max_rounds: The most rounds it runs, the first included. 1 to 12.

          plan: The simulation to run: what to call, who calls it, and what to measure.

          spend_cap_usd_micros: The limit on what it spends on its conversations and its own analysis, in
              millionths of a dollar: a whole number from 10,000 (one cent) to 2,000,000,000
              (2,000 dollars). It starts no round whose expected cost would take it past the
              cap, and is refused at the start when one round of the simulation is already
              expected to cost more. A round that has started is not cut short: a call is
              expected to last 2.5 minutes and is charged for as long as it lasts, up to the
              plan's `maxSimulationDurationSeconds`, so a round of long calls can end past the
              cap. The next round is then expected to cost as much per conversation as that
              one did.

          capabilities: What it may change between rounds. ADD_METRICS adds checks to the plan it runs
              (needs `metric:create`), EDIT_METRICS rewrites the rule of a check in place,
              everywhere the check is used (needs `metric:update`). ADD_FLOWS and EDIT_FLOWS
              (need `simulation:create` and `simulation:update`) are accepted and kept, but it
              does not change flows yet, so with only those it changes nothing. Left out, it
              gets every capability your key's permissions cover. Naming one your key lacks
              the permission for is refused. An empty array lets it change nothing: it only
              reruns.

          save_as_plan: Keeps this configuration as a run plan, listed by GET /v1/simulation/plan and
              re-runnable with `planId`. Requires `plan.name`, since a plan you meant to keep
              should not be filed under a generated one. Omitted or false gives a one-off. The
              run still needs a plan to execute, so one is created either way, but it is
              hidden: it carries this run and nothing else.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def start(
        self,
        *,
        max_rounds: int,
        plan_id: str,
        spend_cap_usd_micros: int,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        """Runs a simulation in rounds.

        The first round is the whole simulation. After each
        round it confirms what the agent got wrong, sharpens the tests within the
        `capabilities` it was given, and runs again, until a round finds nothing new,
        `maxRounds` is reached, or the next round would pass `spendCapUsdMicros`. The
        plan you name is left as it is: the rounds run on a copy of it. Name the
        simulation as for POST /v1/simulation/run: `planId`, `planConfigKey`, `plan` or
        `template`. Run values are not taken, so a plan whose variables have no values
        is refused. Returns at once, before the first round has started. Poll GET
        /v1/simulation/auto-optimization/{autoOptimizationId} until `status` is
        COMPLETED, CANCELLED or FAILED; each round's runs are listed under `rounds`.
        Running out of credit is not refused here: the auto-optimization starts, then
        fails with `errorMessage` saying why. Needs `simulation:run`, and
        `simulation:create` with `plan` or `template`. Send an `Idempotency-Key` header
        to retry safely.

        Args:
          max_rounds: The most rounds it runs, the first included. 1 to 12.

          plan_id: The run plan to run, saved or hidden. Rename or unhide it with `PUT
              /v1/simulation/plan/{planId}`.

          spend_cap_usd_micros: The limit on what it spends on its conversations and its own analysis, in
              millionths of a dollar: a whole number from 10,000 (one cent) to 2,000,000,000
              (2,000 dollars). It starts no round whose expected cost would take it past the
              cap, and is refused at the start when one round of the simulation is already
              expected to cost more. A round that has started is not cut short: a call is
              expected to last 2.5 minutes and is charged for as long as it lasts, up to the
              plan's `maxSimulationDurationSeconds`, so a round of long calls can end past the
              cap. The next round is then expected to cost as much per conversation as that
              one did.

          capabilities: What it may change between rounds. ADD_METRICS adds checks to the plan it runs
              (needs `metric:create`), EDIT_METRICS rewrites the rule of a check in place,
              everywhere the check is used (needs `metric:update`). ADD_FLOWS and EDIT_FLOWS
              (need `simulation:create` and `simulation:update`) are accepted and kept, but it
              does not change flows yet, so with only those it changes nothing. Left out, it
              gets every capability your key's permissions cover. Naming one your key lacks
              the permission for is refused. An empty array lets it change nothing: it only
              reruns.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def start(
        self,
        *,
        max_rounds: int,
        plan_config_key: str,
        spend_cap_usd_micros: int,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        """Runs a simulation in rounds.

        The first round is the whole simulation. After each
        round it confirms what the agent got wrong, sharpens the tests within the
        `capabilities` it was given, and runs again, until a round finds nothing new,
        `maxRounds` is reached, or the next round would pass `spendCapUsdMicros`. The
        plan you name is left as it is: the rounds run on a copy of it. Name the
        simulation as for POST /v1/simulation/run: `planId`, `planConfigKey`, `plan` or
        `template`. Run values are not taken, so a plan whose variables have no values
        is refused. Returns at once, before the first round has started. Poll GET
        /v1/simulation/auto-optimization/{autoOptimizationId} until `status` is
        COMPLETED, CANCELLED or FAILED; each round's runs are listed under `rounds`.
        Running out of credit is not refused here: the auto-optimization starts, then
        fails with `errorMessage` saying why. Needs `simulation:run`, and
        `simulation:create` with `plan` or `template`. Send an `Idempotency-Key` header
        to retry safely.

        Args:
          max_rounds: The most rounds it runs, the first included. 1 to 12.

          plan_config_key: The config key of a plan to run, as applied from config as code
              (`simulationPlan/<name>`). Runs a config-managed plan by name, with no id
              lookup. Unique per project.

          spend_cap_usd_micros: The limit on what it spends on its conversations and its own analysis, in
              millionths of a dollar: a whole number from 10,000 (one cent) to 2,000,000,000
              (2,000 dollars). It starts no round whose expected cost would take it past the
              cap, and is refused at the start when one round of the simulation is already
              expected to cost more. A round that has started is not cut short: a call is
              expected to last 2.5 minutes and is charged for as long as it lasts, up to the
              plan's `maxSimulationDurationSeconds`, so a round of long calls can end past the
              cap. The next round is then expected to cost as much per conversation as that
              one did.

          capabilities: What it may change between rounds. ADD_METRICS adds checks to the plan it runs
              (needs `metric:create`), EDIT_METRICS rewrites the rule of a check in place,
              everywhere the check is used (needs `metric:update`). ADD_FLOWS and EDIT_FLOWS
              (need `simulation:create` and `simulation:update`) are accepted and kept, but it
              does not change flows yet, so with only those it changes nothing. Left out, it
              gets every capability your key's permissions cover. Naming one your key lacks
              the permission for is refused. An empty array lets it change nothing: it only
              reruns.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def start(
        self,
        *,
        agent_endpoints: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanAgentEndpoint
        ],
        direction: Literal["INBOUND", "OUTBOUND"],
        max_rounds: int,
        spend_cap_usd_micros: int,
        template: str,
        additional_metrics: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanMetric
        ]
        | Omit = omit,
        calls_per_second: Optional[float] | Omit = omit,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        code_switching: bool | Omit = omit,
        comparison_baseline: Optional[str] | Omit = omit,
        comparison_values: List[Union[str, simulation_auto_optimization_start_params.ComparisonArm]] | Omit = omit,
        end_call_phrases: SequenceNotStr[str] | Omit = omit,
        end_call_reasons: SequenceNotStr[str] | Omit = omit,
        enrich_with_live_conversation: bool | Omit = omit,
        environment_id: str | Omit = omit,
        execution_mode: Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"] | Omit = omit,
        flow_sequences: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanFlowSequence
        ]
        | Omit = omit,
        flows: Iterable[simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanFlow]
        | Omit = omit,
        iteration_count: int | Omit = omit,
        knowledge_base_document_ids: SequenceNotStr[str] | Omit = omit,
        languages: SequenceNotStr[str] | Omit = omit,
        max_concurrent_jobs: int | Omit = omit,
        max_invalidated_retries: int | Omit = omit,
        max_no_response_retries: int | Omit = omit,
        max_simulation_duration_seconds: int | Omit = omit,
        name: str | Omit = omit,
        no_response_retry_backoff_seconds: int | Omit = omit,
        persona_id: str | Omit = omit,
        questions: Iterable[simulation_auto_optimization_start_params.StartAutoOptimizationFromTemplateQuestion]
        | Omit = omit,
        ramp_up_seconds: Optional[int] | Omit = omit,
        save_as_plan: bool | Omit = omit,
        screening_expected_responses: str | Omit = omit,
        silence_timeout_seconds: int | Omit = omit,
        tool_definition_ids: SequenceNotStr[str] | Omit = omit,
        voicemail_expected_script: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        """Runs a simulation in rounds.

        The first round is the whole simulation. After each
        round it confirms what the agent got wrong, sharpens the tests within the
        `capabilities` it was given, and runs again, until a round finds nothing new,
        `maxRounds` is reached, or the next round would pass `spendCapUsdMicros`. The
        plan you name is left as it is: the rounds run on a copy of it. Name the
        simulation as for POST /v1/simulation/run: `planId`, `planConfigKey`, `plan` or
        `template`. Run values are not taken, so a plan whose variables have no values
        is refused. Returns at once, before the first round has started. Poll GET
        /v1/simulation/auto-optimization/{autoOptimizationId} until `status` is
        COMPLETED, CANCELLED or FAILED; each round's runs are listed under `rounds`.
        Running out of credit is not refused here: the auto-optimization starts, then
        fails with `errorMessage` saying why. Needs `simulation:run`, and
        `simulation:create` with `plan` or `template`. Send an `Idempotency-Key` header
        to retry safely.

        Args:
          agent_endpoints: The agent endpoints to call. No template can know these.

          direction: Direction of the simulation (INBOUND or OUTBOUND)

          max_rounds: The most rounds it runs, the first included. 1 to 12.

          spend_cap_usd_micros: The limit on what it spends on its conversations and its own analysis, in
              millionths of a dollar: a whole number from 10,000 (one cent) to 2,000,000,000
              (2,000 dollars). It starts no round whose expected cost would take it past the
              cap, and is refused at the start when one round of the simulation is already
              expected to cost more. A round that has started is not cut short: a call is
              expected to last 2.5 minutes and is charged for as long as it lasts, up to the
              plan's `maxSimulationDurationSeconds`, so a round of long calls can end past the
              cap. The next round is then expected to cost as much per conversation as that
              one did.

          template: The template to run, as listed by GET /v1/simulation/template.

          additional_metrics: Metrics to collect on top of the template's own, referenced by `id` or `slug`
              like a plan's `metrics`. The template's metrics and checks always run; naming
              one of them here again keeps it once, with the success criteria you set on it.

          calls_per_second: The most simulations a run starts per second (0.01-10), fractional allowed: 0.2
              starts one every 5 seconds. Omitted or `null` starts them as fast as
              `maxConcurrentJobs` allows. The concurrency limit still applies on top, so a run
              holds the rate only while calls last under `maxConcurrentJobs` /
              `callsPerSecond` seconds. A run reports the rate it achieved as
              `dialRate.achievedCallsPerSecond`. A rate above the project's concurrency limit
              / 30 is refused with 400: that limit could only hold it with calls under 30
              seconds.

          capabilities: What it may change between rounds. ADD_METRICS adds checks to the plan it runs
              (needs `metric:create`), EDIT_METRICS rewrites the rule of a check in place,
              everywhere the check is used (needs `metric:update`). ADD_FLOWS and EDIT_FLOWS
              (need `simulation:create` and `simulation:update`) are accepted and kept, but it
              does not change flows yet, so with only those it changes nothing. Left out, it
              gets every capability your key's permissions cover. Naming one your key lacks
              the permission for is refused. An empty array lets it change nothing: it only
              reruns.

          code_switching: For `multilingual`: callers who mix each language with English, in place of
              native speakers.

          comparison_baseline: The sweep's reference value, shown first in the results. Defaults to the
              template's own baseline, as returned by GET /v1/simulation/template. Whether a
              value did significantly worse does not depend on it: that is decided against
              every other value combined. Send it with `comparisonValues` and it must be one
              of them, or the request is rejected: anchoring every difference to an arm the
              run never made would measure it against nothing. Leave it out and the template's
              own baseline is used, and quietly dropped if your narrowing excluded it, since
              that one you did not choose.

          comparison_values: The arms of the sweep to run, for a template that sweeps one (GET
              /v1/simulation/template returns `sweep.property` for those that do). This is
              what the run costs: the flow is called once per arm, so ten arms is ten times
              the calls of one. Omit it to run every value the property has, plain, which for
              `accent-handling` is more than twenty. Send a subset to narrow it, for example
              the three accents you actually serve. An object entry pins something on that arm
              only, such as a noise level per bed on `background-noise-robustness`: `{
              "value": "OFFICE", "backgroundNoiseVolume": 0.6 }` plays OFFICE at 60% while the
              other beds keep the default. See `POST /v1/simulation/plan`.

          end_call_phrases: Phrases that trigger end of call. Empty array disables the feature.

          end_call_reasons: Semantic conditions that trigger end of call. The LLM evaluates the conversation
              against these conditions. Defaults to the template's `defaultEndCallReasons`, as
              returned by GET /v1/simulation/template. Pass an empty array to run with none.

          enrich_with_live_conversation: Merge the customer's own recording of the real call into each simulation, so
              metrics can be scored against the live leg as well as the simulated one. This is
              the API equivalent of the dashboard's live-enrichment toggle. With this on, the
              run provisions a phone number and holds each call open for up to 15 minutes
              waiting for a matching call to be posted to POST /v1/call. A call matches on the
              provisioned number (`roarkPhoneNumber` on the job) with a start time inside the
              simulation window. If nothing arrives, the simulation still completes and any
              `LIVE`-sourced metric produces no value. Required by any metric whose
              `requiresLiveConversation` is true: without it that metric is silently skipped.

          environment_id: For `question-answer-check`: the environment the calls run in.

          execution_mode: Execution mode (PARALLEL or SEQUENTIAL)

          flow_sequences: Flow sequences to run: flows one simulated customer goes through in order, in
              the same shape a run plan takes them. Only on templates whose `flowSequences` is
              not null in GET /v1/simulation/template. Required, with at least one sequence,
              on `memory-across-conversations`, whose Memory Accuracy grades each conversation
              after the first against the earlier ones. That template takes no `flows`.

          flows: The flows to run, in the same shape a run plan takes them. Required when the
              template lists no flows of its own: it presets what to measure, and this says
              what to measure it on. Optional when it does, where these REPLACE the ones it
              would have run, so you can narrow a suite to the cases you care about. Either
              way, GET /v1/simulation/template lists the flows and variant ids each template
              covers. On a template that sweeps a property, every value runs exactly what you
              select here: the happy path, the edge cases you name, or `edgeCases: "ALL"`.
              Each selected case is a call per value per iteration, so naming three edge cases
              triples the run.

          iteration_count: Runs per test case (1-10000). Defaults to 1, or to 6 for a template that sweeps
              a property. A sweep needs at least 5 calls per value (test cases per value times
              iterations) to compare its values, and a lower count is refused with 400.

          knowledge_base_document_ids: For `knowledge-base-grounding`: the knowledge base documents to ground against.
              Left out, the whole project knowledge base.

          languages: For `multilingual`: the languages to test, as persona language codes. Every flow
              runs once per language, placed by that language’s caller.

          max_concurrent_jobs: Maximum number of concurrent simulation jobs

          max_invalidated_retries: How many more times to run a test case when an attempt is invalidated (0-3). 0
              turns retries off. An attempt is invalidated when it cannot be scored: your
              agent never responded, a strict flow went off script at a step that invalidates
              the call, the call ended before a stage its flow requires, or an issue on
              Roark’s side affected it. Failed checks are never retried. Each retry is a
              separate attempt, so a plan retrying N times can place up to N + 1 calls per
              test case. A retry is billed like any other attempt, except that calls
              invalidated because nobody spoke, or by an issue on Roark’s side, are never
              charged. A retry after your agent never responded waits
              `noResponseRetryBackoffSeconds`; any other retry starts straight away. Every
              invalidated attempt stays on the run with its own call, and the run settles once
              each test case has a final attempt. A flow sequence step is retried only when
              your agent never responded: the sequence decides a step as soon as its call
              ends. Defaults to 0.

          max_no_response_retries: Deprecated: use `maxInvalidatedRetries`, which retries every invalidated
              attempt, not only those your agent never responded on. Still accepted (0-10) and
              read as `maxInvalidatedRetries`, capped at 3; ignored when
              `maxInvalidatedRetries` is given.

          max_simulation_duration_seconds: Defaults to the template's `defaultMaxSimulationDurationSeconds`, as returned by
              GET /v1/simulation/template.

          name: What to call this. Defaults to the template's name and the date, and required
              with `saveAsPlan`.

          no_response_retry_backoff_seconds: Seconds the retry of an attempt your agent never responded on waits before it
              dials (30-600). Any other retry starts straight away. Only used when
              `maxInvalidatedRetries` is above 0.

          persona_id: For `question-answer-check`: the persona that asks the questions.

          questions: For the `question-answer-check` template: the questions to ask and the answer
              expected for each. Every question runs as its own graded call.

          ramp_up_seconds: Seconds over which the rate climbs linearly from 0 to `callsPerSecond` (0-3600).
              Omitted, `null` or 0 starts at the full rate. Only used with `callsPerSecond`.

          save_as_plan: Keeps the resolved configuration as a run plan, listed by GET
              /v1/simulation/plan and re-runnable with `planId`. Requires `name`.

          screening_expected_responses: For `call-screening`: what the agent should say when a screener asks who is
              calling and why.

          silence_timeout_seconds: Timeout in seconds for silence detection

          tool_definition_ids: For `tool-call-accuracy`: the tools to grade, by tool definition id. Left out,
              every tool the agent has is graded.

          voicemail_expected_script: For `voicemail-testing`: the message the agent should leave.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["max_rounds", "plan", "spend_cap_usd_micros"],
        ["max_rounds", "plan_id", "spend_cap_usd_micros"],
        ["max_rounds", "plan_config_key", "spend_cap_usd_micros"],
        ["agent_endpoints", "direction", "max_rounds", "spend_cap_usd_micros", "template"],
    )
    async def start(
        self,
        *,
        max_rounds: int,
        spend_cap_usd_micros: int,
        plan: simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlan | Omit = omit,
        capabilities: List[Literal["ADD_METRICS", "EDIT_METRICS", "ADD_FLOWS", "EDIT_FLOWS"]] | Omit = omit,
        save_as_plan: bool | Omit = omit,
        plan_id: str | Omit = omit,
        plan_config_key: str | Omit = omit,
        agent_endpoints: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanAgentEndpoint
        ]
        | Omit = omit,
        direction: Literal["INBOUND", "OUTBOUND"] | Omit = omit,
        template: str | Omit = omit,
        additional_metrics: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanMetric
        ]
        | Omit = omit,
        calls_per_second: Optional[float] | Omit = omit,
        code_switching: bool | Omit = omit,
        comparison_baseline: Optional[str] | Omit = omit,
        comparison_values: List[Union[str, simulation_auto_optimization_start_params.ComparisonArm]] | Omit = omit,
        end_call_phrases: SequenceNotStr[str] | Omit = omit,
        end_call_reasons: SequenceNotStr[str] | Omit = omit,
        enrich_with_live_conversation: bool | Omit = omit,
        environment_id: str | Omit = omit,
        execution_mode: Literal["PARALLEL", "SEQUENTIAL_SAME_RUN_PLAN", "SEQUENTIAL_PROJECT"] | Omit = omit,
        flow_sequences: Iterable[
            simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanFlowSequence
        ]
        | Omit = omit,
        flows: Iterable[simulation_auto_optimization_start_params.StartAutoOptimizationFromConfigPlanFlow]
        | Omit = omit,
        iteration_count: int | Omit = omit,
        knowledge_base_document_ids: SequenceNotStr[str] | Omit = omit,
        languages: SequenceNotStr[str] | Omit = omit,
        max_concurrent_jobs: int | Omit = omit,
        max_invalidated_retries: int | Omit = omit,
        max_no_response_retries: int | Omit = omit,
        max_simulation_duration_seconds: int | Omit = omit,
        name: str | Omit = omit,
        no_response_retry_backoff_seconds: int | Omit = omit,
        persona_id: str | Omit = omit,
        questions: Iterable[simulation_auto_optimization_start_params.StartAutoOptimizationFromTemplateQuestion]
        | Omit = omit,
        ramp_up_seconds: Optional[int] | Omit = omit,
        screening_expected_responses: str | Omit = omit,
        silence_timeout_seconds: int | Omit = omit,
        tool_definition_ids: SequenceNotStr[str] | Omit = omit,
        voicemail_expected_script: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationAutoOptimizationStartResponse:
        return await self._post(
            "/v1/simulation/auto-optimization",
            body=await async_maybe_transform(
                {
                    "max_rounds": max_rounds,
                    "spend_cap_usd_micros": spend_cap_usd_micros,
                    "plan": plan,
                    "capabilities": capabilities,
                    "save_as_plan": save_as_plan,
                    "plan_id": plan_id,
                    "plan_config_key": plan_config_key,
                    "agent_endpoints": agent_endpoints,
                    "direction": direction,
                    "template": template,
                    "additional_metrics": additional_metrics,
                    "calls_per_second": calls_per_second,
                    "code_switching": code_switching,
                    "comparison_baseline": comparison_baseline,
                    "comparison_values": comparison_values,
                    "end_call_phrases": end_call_phrases,
                    "end_call_reasons": end_call_reasons,
                    "enrich_with_live_conversation": enrich_with_live_conversation,
                    "environment_id": environment_id,
                    "execution_mode": execution_mode,
                    "flow_sequences": flow_sequences,
                    "flows": flows,
                    "iteration_count": iteration_count,
                    "knowledge_base_document_ids": knowledge_base_document_ids,
                    "languages": languages,
                    "max_concurrent_jobs": max_concurrent_jobs,
                    "max_invalidated_retries": max_invalidated_retries,
                    "max_no_response_retries": max_no_response_retries,
                    "max_simulation_duration_seconds": max_simulation_duration_seconds,
                    "name": name,
                    "no_response_retry_backoff_seconds": no_response_retry_backoff_seconds,
                    "persona_id": persona_id,
                    "questions": questions,
                    "ramp_up_seconds": ramp_up_seconds,
                    "screening_expected_responses": screening_expected_responses,
                    "silence_timeout_seconds": silence_timeout_seconds,
                    "tool_definition_ids": tool_definition_ids,
                    "voicemail_expected_script": voicemail_expected_script,
                },
                simulation_auto_optimization_start_params.SimulationAutoOptimizationStartParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationAutoOptimizationStartResponse,
        )


class SimulationAutoOptimizationResourceWithRawResponse:
    def __init__(self, simulation_auto_optimization: SimulationAutoOptimizationResource) -> None:
        self._simulation_auto_optimization = simulation_auto_optimization

        self.list = to_raw_response_wrapper(
            simulation_auto_optimization.list,
        )
        self.cancel = to_raw_response_wrapper(
            simulation_auto_optimization.cancel,
        )
        self.get_by_id = to_raw_response_wrapper(
            simulation_auto_optimization.get_by_id,
        )
        self.start = to_raw_response_wrapper(
            simulation_auto_optimization.start,
        )


class AsyncSimulationAutoOptimizationResourceWithRawResponse:
    def __init__(self, simulation_auto_optimization: AsyncSimulationAutoOptimizationResource) -> None:
        self._simulation_auto_optimization = simulation_auto_optimization

        self.list = async_to_raw_response_wrapper(
            simulation_auto_optimization.list,
        )
        self.cancel = async_to_raw_response_wrapper(
            simulation_auto_optimization.cancel,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            simulation_auto_optimization.get_by_id,
        )
        self.start = async_to_raw_response_wrapper(
            simulation_auto_optimization.start,
        )


class SimulationAutoOptimizationResourceWithStreamingResponse:
    def __init__(self, simulation_auto_optimization: SimulationAutoOptimizationResource) -> None:
        self._simulation_auto_optimization = simulation_auto_optimization

        self.list = to_streamed_response_wrapper(
            simulation_auto_optimization.list,
        )
        self.cancel = to_streamed_response_wrapper(
            simulation_auto_optimization.cancel,
        )
        self.get_by_id = to_streamed_response_wrapper(
            simulation_auto_optimization.get_by_id,
        )
        self.start = to_streamed_response_wrapper(
            simulation_auto_optimization.start,
        )


class AsyncSimulationAutoOptimizationResourceWithStreamingResponse:
    def __init__(self, simulation_auto_optimization: AsyncSimulationAutoOptimizationResource) -> None:
        self._simulation_auto_optimization = simulation_auto_optimization

        self.list = async_to_streamed_response_wrapper(
            simulation_auto_optimization.list,
        )
        self.cancel = async_to_streamed_response_wrapper(
            simulation_auto_optimization.cancel,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            simulation_auto_optimization.get_by_id,
        )
        self.start = async_to_streamed_response_wrapper(
            simulation_auto_optimization.start,
        )

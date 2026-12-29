# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Literal

import httpx

from ..types import (
    simulation_run_plan_job_list_params,
    simulation_run_plan_job_start_params,
    simulation_run_plan_job_get_results_params,
    simulation_run_plan_job_create_debrief_params,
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
from ..types.simulation_run_plan_job_list_response import SimulationRunPlanJobListResponse
from ..types.simulation_run_plan_job_start_response import SimulationRunPlanJobStartResponse
from ..types.simulation_run_plan_job_cancel_response import SimulationRunPlanJobCancelResponse
from ..types.simulation_run_plan_job_delete_response import SimulationRunPlanJobDeleteResponse
from ..types.simulation_run_plan_job_rescore_response import SimulationRunPlanJobRescoreResponse
from ..types.simulation_run_plan_job_get_cost_response import SimulationRunPlanJobGetCostResponse
from ..types.simulation_run_plan_job_get_by_id_response import SimulationRunPlanJobGetByIDResponse
from ..types.simulation_run_plan_job_get_rescore_response import SimulationRunPlanJobGetRescoreResponse
from ..types.simulation_run_plan_job_get_results_response import SimulationRunPlanJobGetResultsResponse
from ..types.simulation_run_plan_job_create_debrief_response import SimulationRunPlanJobCreateDebriefResponse

__all__ = ["SimulationRunPlanJobResource", "AsyncSimulationRunPlanJobResource"]


class SimulationRunPlanJobResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SimulationRunPlanJobResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return SimulationRunPlanJobResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SimulationRunPlanJobResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return SimulationRunPlanJobResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        after: str | Omit = omit,
        label_id: str | Omit = omit,
        label_name: str | Omit = omit,
        limit: int | Omit = omit,
        simulation_run_plan_id: str | Omit = omit,
        status: Literal[
            "PENDING",
            "QUEUED",
            "CREATING_SNAPSHOTS",
            "CREATING_SIMULATIONS",
            "PREPARING_CAPACITY",
            "RUNNING_SIMULATIONS",
            "COMPLETED",
            "FAILED",
            "TIMED_OUT",
            "CANCELLED",
            "CANCELLING",
            "ENDING_SIMULATIONS",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobListResponse:
        """Returns a paginated list of simulation run plan jobs.

        Filter by status, plan ID,
        or label to find specific simulation batches.

        Args:
          after: Cursor for pagination - use the nextCursor value from a previous response

          label_id: Filter by label ID attached to the plan job. Use this if you know the label ID.

          label_name: Filter by label name attached to the plan job. More user-friendly alternative to
              labelId. Case-insensitive.

          limit: Maximum number of plan jobs to return (default: 20, max: 50)

          simulation_run_plan_id: Filter by simulation run plan ID

          status: Filter by plan job status (PENDING, QUEUED, CREATING_SNAPSHOTS,
              CREATING_SIMULATIONS, PREPARING_CAPACITY, RUNNING_SIMULATIONS, COMPLETED,
              FAILED, TIMED_OUT, CANCELLED, CANCELLING, ENDING_SIMULATIONS)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/simulation/plan/jobs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "label_id": label_id,
                        "label_name": label_name,
                        "limit": limit,
                        "simulation_run_plan_id": simulation_run_plan_id,
                        "status": status,
                    },
                    simulation_run_plan_job_list_params.SimulationRunPlanJobListParams,
                ),
            ),
            cast_to=SimulationRunPlanJobListResponse,
        )

    def delete(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobDeleteResponse:
        """Removes a finished run from the run history (a soft delete).

        The run stops
        appearing in run lists, counts and plan run histories, and reading it by ID
        returns 404. A run that is still in progress is refused with 409: cancel it
        first.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._delete(
            f"/v1/simulation/plan/job/{job_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobDeleteResponse,
        )

    def cancel(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobCancelResponse:
        """Stops a run that has not finished yet.

        Already-finished runs are left alone.
        Intended for CI: when a pipeline is cancelled or superseded, cancelling the run
        stops it placing calls you no longer need. Safe to call more than once.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/simulation/plan/job/{job_id}/cancel",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobCancelResponse,
        )

    def create_debrief(
        self,
        job_id: str,
        *,
        regenerate: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobCreateDebriefResponse:
        """
        Request the written debrief for a settled run: executive summary, failure themes
        and recommendations. Runs with graded calls get one automatically, so this is
        for regenerating one (`regenerate: true`) or retrying one that failed. Returns
        immediately. Generation takes a few minutes: poll GET
        /v1/simulation/plan/job/{jobId}/results until `debrief.status` is READY or
        FAILED. Without `regenerate`, a debrief that is ready or already being written
        is returned as-is.

        Args:
          regenerate: Generate a new debrief even when a ready one exists. Without it, an existing
              ready or in-progress debrief is returned as-is.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/simulation/plan/job/{job_id}/debrief",
            body=maybe_transform(
                {"regenerate": regenerate},
                simulation_run_plan_job_create_debrief_params.SimulationRunPlanJobCreateDebriefParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobCreateDebriefResponse,
        )

    def get_by_id(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobGetByIDResponse:
        """
        Retrieve details of a simulation plan job including all associated simulation
        jobs (calls)

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            f"/v1/simulation/plan/job/{job_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobGetByIDResponse,
        )

    def get_cost(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobGetCostResponse:
        """
        The billable spend for one simulation run (run plan job), split by cost type,
        with the spend of each simulated call in it. Safe to call while the run is in
        progress: totals reflect the costs recorded so far. Amounts are billable spend
        only, in exact micro-dollars (`*UsdMicros`) and dollars (`*Usd`, for display). A
        simulated call invalidated because nobody spoke on it, or by an issue on Roark's
        side, is not charged: it adds nothing to the totals and is not listed. Requires
        an API key with the `billing:read` permission.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            f"/v1/simulation/plan/job/{job_id}/cost",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobGetCostResponse,
        )

    def get_rescore(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobGetRescoreResponse:
        """
        The run's most recent re-score, with its status and how many conversations have
        been graded.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            f"/v1/simulation/plan/job/{job_id}/rescore",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobGetRescoreResponse,
        )

    def get_results(
        self,
        job_id: str,
        *,
        compare_to_job_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobGetResultsResponse:
        """
        Everything the run report shows, in one request: the summary and score, the
        pass/fail verdict, per-metric aggregates, every simulation with its check
        results, breakdowns by agent and persona, the comparison against the previous
        run (or `compareToJobId`), the sweep attribution, how each flow sequence went,
        and the written debrief with its executive summary, failure themes and
        recommendations. Safe to call while the run is in progress: counts reflect what
        has landed so far. `verdict` and `sweepAttribution` stay null until the run
        ends. The debrief is generated automatically a few minutes after a run with
        graded calls settles; poll until `debrief.status` is READY, or request one with
        POST /v1/simulation/plan/job/{jobId}/debrief.

        Args:
          compare_to_job_id: Simulation run plan job to compare this run against, e.g. the last run on your
              main branch. Defaults to the plan's previous settled run. Any run in the project
              works, including another plan's: checks are matched by metric, and a check only
              one run graded reads null on the other side.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            f"/v1/simulation/plan/job/{job_id}/results",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"compare_to_job_id": compare_to_job_id},
                    simulation_run_plan_job_get_results_params.SimulationRunPlanJobGetResultsParams,
                ),
            ),
            cast_to=SimulationRunPlanJobGetResultsResponse,
        )

    def rescore(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobRescoreResponse:
        """
        Grade a finished run's calls again, without placing new calls: the same calls,
        graded on the run plan's metrics as they are now. Metrics on the plan grade
        every call of the run, metrics attached to a flow grade that flow's calls, each
        at its current version, and Agent Expectations grades against the flows' current
        expectations. Use it after changing a plan's metrics, a metric, or a flow's
        expectations, to see how the run you already have scores against them. The
        metrics graded are listed in `metrics` and become the run's metric set: the
        run's results, checks and report read them from then on. The new values replace
        the run's current ones; earlier values stay in each metric value's history. The
        grading is billed like any metric collection. A run is re-scored one at a time:
        while one re-score runs, another is refused with 409. Returns immediately. Poll
        GET /v1/simulation/plan/job/{jobId}/rescore until `status` is COMPLETED or
        FAILED, then read the new values from GET
        /v1/simulation/plan/job/{jobId}/results.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/simulation/plan/job/{job_id}/rescore",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobRescoreResponse,
        )

    def start(
        self,
        plan_id: str,
        *,
        variables: Union[
            Dict[str, str],
            Iterable[simulation_run_plan_job_start_params.VariableUnionMember1],
            Iterable[simulation_run_plan_job_start_params.VariableUnionMember2],
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobStartResponse:
        """
        Deprecated: use POST /v1/simulation/run, which does the same thing and can also
        take the plan configuration inline, so a one-off run does not have to create a
        plan first. Creates and executes a job for an existing simulation run plan.
        Optionally provide runtime variables to override plan-defined variables.

        Args:
          variables: Values for the {{variables}} the run resolves, overriding whatever the plan has
              pinned. An object applies them to the whole run: { "orderNumber": "12345",
              "tier": "gold" } An array applies them per flow, or to just its happy path or
              one of its edge cases, when a single set will not do. Each entry carries what it
              applies to: [ { "flowId": "550e8400-...", "variables": { "orderNumber": "12345"
              } }, { "flowId": "550e8400-...", "happyPath": true, "variables": {
              "orderNumber": "55555" } }, { "flowId": "550e8400-...", "edgeCaseId":
              "7a3d2e1f-...", "variables": { "orderNumber": "67890" } } ] An entry that
              narrows to neither covers everything that flow resolves. A flow this plan does
              not attach, or an edge case that does not belong to the flow, is rejected rather
              than ignored. A plan built on scenarios rather than customer flows targets them
              the same way, with `scenarioId` in place of `flowId`. That form is deprecated
              alongside scenarios themselves, and still accepted so runs against those plans
              keep working.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not plan_id:
            raise ValueError(f"Expected a non-empty value for `plan_id` but received {plan_id!r}")
        return self._post(
            f"/v1/simulation/plan/{plan_id}/job",
            body=maybe_transform(
                {"variables": variables}, simulation_run_plan_job_start_params.SimulationRunPlanJobStartParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobStartResponse,
        )


class AsyncSimulationRunPlanJobResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSimulationRunPlanJobResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSimulationRunPlanJobResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSimulationRunPlanJobResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncSimulationRunPlanJobResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        after: str | Omit = omit,
        label_id: str | Omit = omit,
        label_name: str | Omit = omit,
        limit: int | Omit = omit,
        simulation_run_plan_id: str | Omit = omit,
        status: Literal[
            "PENDING",
            "QUEUED",
            "CREATING_SNAPSHOTS",
            "CREATING_SIMULATIONS",
            "PREPARING_CAPACITY",
            "RUNNING_SIMULATIONS",
            "COMPLETED",
            "FAILED",
            "TIMED_OUT",
            "CANCELLED",
            "CANCELLING",
            "ENDING_SIMULATIONS",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobListResponse:
        """Returns a paginated list of simulation run plan jobs.

        Filter by status, plan ID,
        or label to find specific simulation batches.

        Args:
          after: Cursor for pagination - use the nextCursor value from a previous response

          label_id: Filter by label ID attached to the plan job. Use this if you know the label ID.

          label_name: Filter by label name attached to the plan job. More user-friendly alternative to
              labelId. Case-insensitive.

          limit: Maximum number of plan jobs to return (default: 20, max: 50)

          simulation_run_plan_id: Filter by simulation run plan ID

          status: Filter by plan job status (PENDING, QUEUED, CREATING_SNAPSHOTS,
              CREATING_SIMULATIONS, PREPARING_CAPACITY, RUNNING_SIMULATIONS, COMPLETED,
              FAILED, TIMED_OUT, CANCELLED, CANCELLING, ENDING_SIMULATIONS)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/simulation/plan/jobs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "label_id": label_id,
                        "label_name": label_name,
                        "limit": limit,
                        "simulation_run_plan_id": simulation_run_plan_id,
                        "status": status,
                    },
                    simulation_run_plan_job_list_params.SimulationRunPlanJobListParams,
                ),
            ),
            cast_to=SimulationRunPlanJobListResponse,
        )

    async def delete(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobDeleteResponse:
        """Removes a finished run from the run history (a soft delete).

        The run stops
        appearing in run lists, counts and plan run histories, and reading it by ID
        returns 404. A run that is still in progress is refused with 409: cancel it
        first.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._delete(
            f"/v1/simulation/plan/job/{job_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobDeleteResponse,
        )

    async def cancel(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobCancelResponse:
        """Stops a run that has not finished yet.

        Already-finished runs are left alone.
        Intended for CI: when a pipeline is cancelled or superseded, cancelling the run
        stops it placing calls you no longer need. Safe to call more than once.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/simulation/plan/job/{job_id}/cancel",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobCancelResponse,
        )

    async def create_debrief(
        self,
        job_id: str,
        *,
        regenerate: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobCreateDebriefResponse:
        """
        Request the written debrief for a settled run: executive summary, failure themes
        and recommendations. Runs with graded calls get one automatically, so this is
        for regenerating one (`regenerate: true`) or retrying one that failed. Returns
        immediately. Generation takes a few minutes: poll GET
        /v1/simulation/plan/job/{jobId}/results until `debrief.status` is READY or
        FAILED. Without `regenerate`, a debrief that is ready or already being written
        is returned as-is.

        Args:
          regenerate: Generate a new debrief even when a ready one exists. Without it, an existing
              ready or in-progress debrief is returned as-is.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/simulation/plan/job/{job_id}/debrief",
            body=await async_maybe_transform(
                {"regenerate": regenerate},
                simulation_run_plan_job_create_debrief_params.SimulationRunPlanJobCreateDebriefParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobCreateDebriefResponse,
        )

    async def get_by_id(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobGetByIDResponse:
        """
        Retrieve details of a simulation plan job including all associated simulation
        jobs (calls)

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            f"/v1/simulation/plan/job/{job_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobGetByIDResponse,
        )

    async def get_cost(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobGetCostResponse:
        """
        The billable spend for one simulation run (run plan job), split by cost type,
        with the spend of each simulated call in it. Safe to call while the run is in
        progress: totals reflect the costs recorded so far. Amounts are billable spend
        only, in exact micro-dollars (`*UsdMicros`) and dollars (`*Usd`, for display). A
        simulated call invalidated because nobody spoke on it, or by an issue on Roark's
        side, is not charged: it adds nothing to the totals and is not listed. Requires
        an API key with the `billing:read` permission.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            f"/v1/simulation/plan/job/{job_id}/cost",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobGetCostResponse,
        )

    async def get_rescore(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobGetRescoreResponse:
        """
        The run's most recent re-score, with its status and how many conversations have
        been graded.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            f"/v1/simulation/plan/job/{job_id}/rescore",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobGetRescoreResponse,
        )

    async def get_results(
        self,
        job_id: str,
        *,
        compare_to_job_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobGetResultsResponse:
        """
        Everything the run report shows, in one request: the summary and score, the
        pass/fail verdict, per-metric aggregates, every simulation with its check
        results, breakdowns by agent and persona, the comparison against the previous
        run (or `compareToJobId`), the sweep attribution, how each flow sequence went,
        and the written debrief with its executive summary, failure themes and
        recommendations. Safe to call while the run is in progress: counts reflect what
        has landed so far. `verdict` and `sweepAttribution` stay null until the run
        ends. The debrief is generated automatically a few minutes after a run with
        graded calls settles; poll until `debrief.status` is READY, or request one with
        POST /v1/simulation/plan/job/{jobId}/debrief.

        Args:
          compare_to_job_id: Simulation run plan job to compare this run against, e.g. the last run on your
              main branch. Defaults to the plan's previous settled run. Any run in the project
              works, including another plan's: checks are matched by metric, and a check only
              one run graded reads null on the other side.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            f"/v1/simulation/plan/job/{job_id}/results",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"compare_to_job_id": compare_to_job_id},
                    simulation_run_plan_job_get_results_params.SimulationRunPlanJobGetResultsParams,
                ),
            ),
            cast_to=SimulationRunPlanJobGetResultsResponse,
        )

    async def rescore(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobRescoreResponse:
        """
        Grade a finished run's calls again, without placing new calls: the same calls,
        graded on the run plan's metrics as they are now. Metrics on the plan grade
        every call of the run, metrics attached to a flow grade that flow's calls, each
        at its current version, and Agent Expectations grades against the flows' current
        expectations. Use it after changing a plan's metrics, a metric, or a flow's
        expectations, to see how the run you already have scores against them. The
        metrics graded are listed in `metrics` and become the run's metric set: the
        run's results, checks and report read them from then on. The new values replace
        the run's current ones; earlier values stay in each metric value's history. The
        grading is billed like any metric collection. A run is re-scored one at a time:
        while one re-score runs, another is refused with 409. Returns immediately. Poll
        GET /v1/simulation/plan/job/{jobId}/rescore until `status` is COMPLETED or
        FAILED, then read the new values from GET
        /v1/simulation/plan/job/{jobId}/results.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/simulation/plan/job/{job_id}/rescore",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobRescoreResponse,
        )

    async def start(
        self,
        plan_id: str,
        *,
        variables: Union[
            Dict[str, str],
            Iterable[simulation_run_plan_job_start_params.VariableUnionMember1],
            Iterable[simulation_run_plan_job_start_params.VariableUnionMember2],
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulationRunPlanJobStartResponse:
        """
        Deprecated: use POST /v1/simulation/run, which does the same thing and can also
        take the plan configuration inline, so a one-off run does not have to create a
        plan first. Creates and executes a job for an existing simulation run plan.
        Optionally provide runtime variables to override plan-defined variables.

        Args:
          variables: Values for the {{variables}} the run resolves, overriding whatever the plan has
              pinned. An object applies them to the whole run: { "orderNumber": "12345",
              "tier": "gold" } An array applies them per flow, or to just its happy path or
              one of its edge cases, when a single set will not do. Each entry carries what it
              applies to: [ { "flowId": "550e8400-...", "variables": { "orderNumber": "12345"
              } }, { "flowId": "550e8400-...", "happyPath": true, "variables": {
              "orderNumber": "55555" } }, { "flowId": "550e8400-...", "edgeCaseId":
              "7a3d2e1f-...", "variables": { "orderNumber": "67890" } } ] An entry that
              narrows to neither covers everything that flow resolves. A flow this plan does
              not attach, or an edge case that does not belong to the flow, is rejected rather
              than ignored. A plan built on scenarios rather than customer flows targets them
              the same way, with `scenarioId` in place of `flowId`. That form is deprecated
              alongside scenarios themselves, and still accepted so runs against those plans
              keep working.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not plan_id:
            raise ValueError(f"Expected a non-empty value for `plan_id` but received {plan_id!r}")
        return await self._post(
            f"/v1/simulation/plan/{plan_id}/job",
            body=await async_maybe_transform(
                {"variables": variables}, simulation_run_plan_job_start_params.SimulationRunPlanJobStartParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SimulationRunPlanJobStartResponse,
        )


class SimulationRunPlanJobResourceWithRawResponse:
    def __init__(self, simulation_run_plan_job: SimulationRunPlanJobResource) -> None:
        self._simulation_run_plan_job = simulation_run_plan_job

        self.list = to_raw_response_wrapper(
            simulation_run_plan_job.list,
        )
        self.delete = to_raw_response_wrapper(
            simulation_run_plan_job.delete,
        )
        self.cancel = to_raw_response_wrapper(
            simulation_run_plan_job.cancel,
        )
        self.create_debrief = to_raw_response_wrapper(
            simulation_run_plan_job.create_debrief,
        )
        self.get_by_id = to_raw_response_wrapper(
            simulation_run_plan_job.get_by_id,
        )
        self.get_cost = to_raw_response_wrapper(
            simulation_run_plan_job.get_cost,
        )
        self.get_rescore = to_raw_response_wrapper(
            simulation_run_plan_job.get_rescore,
        )
        self.get_results = to_raw_response_wrapper(
            simulation_run_plan_job.get_results,
        )
        self.rescore = to_raw_response_wrapper(
            simulation_run_plan_job.rescore,
        )
        self.start = to_raw_response_wrapper(
            simulation_run_plan_job.start,
        )


class AsyncSimulationRunPlanJobResourceWithRawResponse:
    def __init__(self, simulation_run_plan_job: AsyncSimulationRunPlanJobResource) -> None:
        self._simulation_run_plan_job = simulation_run_plan_job

        self.list = async_to_raw_response_wrapper(
            simulation_run_plan_job.list,
        )
        self.delete = async_to_raw_response_wrapper(
            simulation_run_plan_job.delete,
        )
        self.cancel = async_to_raw_response_wrapper(
            simulation_run_plan_job.cancel,
        )
        self.create_debrief = async_to_raw_response_wrapper(
            simulation_run_plan_job.create_debrief,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            simulation_run_plan_job.get_by_id,
        )
        self.get_cost = async_to_raw_response_wrapper(
            simulation_run_plan_job.get_cost,
        )
        self.get_rescore = async_to_raw_response_wrapper(
            simulation_run_plan_job.get_rescore,
        )
        self.get_results = async_to_raw_response_wrapper(
            simulation_run_plan_job.get_results,
        )
        self.rescore = async_to_raw_response_wrapper(
            simulation_run_plan_job.rescore,
        )
        self.start = async_to_raw_response_wrapper(
            simulation_run_plan_job.start,
        )


class SimulationRunPlanJobResourceWithStreamingResponse:
    def __init__(self, simulation_run_plan_job: SimulationRunPlanJobResource) -> None:
        self._simulation_run_plan_job = simulation_run_plan_job

        self.list = to_streamed_response_wrapper(
            simulation_run_plan_job.list,
        )
        self.delete = to_streamed_response_wrapper(
            simulation_run_plan_job.delete,
        )
        self.cancel = to_streamed_response_wrapper(
            simulation_run_plan_job.cancel,
        )
        self.create_debrief = to_streamed_response_wrapper(
            simulation_run_plan_job.create_debrief,
        )
        self.get_by_id = to_streamed_response_wrapper(
            simulation_run_plan_job.get_by_id,
        )
        self.get_cost = to_streamed_response_wrapper(
            simulation_run_plan_job.get_cost,
        )
        self.get_rescore = to_streamed_response_wrapper(
            simulation_run_plan_job.get_rescore,
        )
        self.get_results = to_streamed_response_wrapper(
            simulation_run_plan_job.get_results,
        )
        self.rescore = to_streamed_response_wrapper(
            simulation_run_plan_job.rescore,
        )
        self.start = to_streamed_response_wrapper(
            simulation_run_plan_job.start,
        )


class AsyncSimulationRunPlanJobResourceWithStreamingResponse:
    def __init__(self, simulation_run_plan_job: AsyncSimulationRunPlanJobResource) -> None:
        self._simulation_run_plan_job = simulation_run_plan_job

        self.list = async_to_streamed_response_wrapper(
            simulation_run_plan_job.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            simulation_run_plan_job.delete,
        )
        self.cancel = async_to_streamed_response_wrapper(
            simulation_run_plan_job.cancel,
        )
        self.create_debrief = async_to_streamed_response_wrapper(
            simulation_run_plan_job.create_debrief,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            simulation_run_plan_job.get_by_id,
        )
        self.get_cost = async_to_streamed_response_wrapper(
            simulation_run_plan_job.get_cost,
        )
        self.get_rescore = async_to_streamed_response_wrapper(
            simulation_run_plan_job.get_rescore,
        )
        self.get_results = async_to_streamed_response_wrapper(
            simulation_run_plan_job.get_results,
        )
        self.rescore = async_to_streamed_response_wrapper(
            simulation_run_plan_job.rescore,
        )
        self.start = async_to_streamed_response_wrapper(
            simulation_run_plan_job.start,
        )

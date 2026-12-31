# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ..types import (
    autoimprove_job_create_params,
    autoimprove_job_dismiss_params,
    autoimprove_job_rollback_params,
    autoimprove_job_send_guidance_params,
    autoimprove_job_answer_question_params,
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
from ..types.autoimprove_job_list_response import AutoimproveJobListResponse
from ..types.autoimprove_job_cancel_response import AutoimproveJobCancelResponse
from ..types.autoimprove_job_create_response import AutoimproveJobCreateResponse
from ..types.autoimprove_job_dismiss_response import AutoimproveJobDismissResponse
from ..types.autoimprove_job_promote_response import AutoimproveJobPromoteResponse
from ..types.autoimprove_job_rollback_response import AutoimproveJobRollbackResponse
from ..types.autoimprove_job_get_by_id_response import AutoimproveJobGetByIDResponse
from ..types.autoimprove_job_send_guidance_response import AutoimproveJobSendGuidanceResponse
from ..types.autoimprove_job_answer_question_response import AutoimproveJobAnswerQuestionResponse
from ..types.autoimprove_job_create_pull_request_response import AutoimproveJobCreatePullRequestResponse

__all__ = ["AutoimproveJobResource", "AsyncAutoimproveJobResource"]


class AutoimproveJobResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AutoimproveJobResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AutoimproveJobResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AutoimproveJobResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AutoimproveJobResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        agent_id: str,
        customer_integration_id: str | Omit = omit,
        issue_id: str | Omit = omit,
        max_iterations: int | Omit = omit,
        max_sim_calls: int | Omit = omit,
        objective_label: str | Omit = omit,
        objective_metric_definition_id: str | Omit = omit,
        staging_agent_id: str | Omit = omit,
        target_value: float | Omit = omit,
        validation_run_plan_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobCreateResponse:
        """Commission Roark on an objective.

        It sets up a staging copy (a shadow clone of
        the agent, your designated staging agent, or a copy of the settings for an agent
        hosted on Roark), authors a validation suite of simulated callers, measures a
        baseline, changes the staging configuration, and re-tests until the objective
        metric passes its target. Production is never touched by the loop; verified
        changes wait for promotion. An agent on a provider (Vapi, Retell, or ElevenLabs)
        requires an active integration with agent config writes enabled. An agent hosted
        on Roark requires nothing else. One live job per agent: starting a second
        returns a conflict. Pass issueId to fix an issue. The issue must be in this
        project and its conversations with the agent; the job is then the issue's fix,
        and Roark starts no automatic fix for it. With issueId and no
        objectiveMetricDefinitionId, the job starts with the defaults of a one-click
        issue fix: the issue's check (or one Roark writes from it), a 90% pass rate and
        at most 50 simulated calls. It is refused with 409 when the agent cannot take a
        fix now (code improvement_cannot_start) or a job is live for it (code
        improvement_fix_already_running), with the reason in the message. The job runs
        asynchronously; poll GET /v1/autoimprove/job/{jobId} or watch it in the
        dashboard. When its status is NEEDS_INPUT, answer via the answer endpoint; when
        AWAITING_PROMOTE, promote or dismiss.

        Args:
          agent_id: The production agent to improve. It is never modified until you promote.

          customer_integration_id: The provider integration whose credentials Roark uses. Omit to use the project's
              active integration for the agent's provider. The integration must have agent
              config writes enabled. Not needed for an agent hosted on Roark.

          issue_id: The issue this job fixes. It must be in this project, and its conversations must
              be with agentId. The job then counts as the issue's fix: Roark starts no
              automatic fix for it, and the issue links to the job.

          max_iterations: Cap on decision turns. Defaults to 50.

          max_sim_calls: Cap on simulated calls dialed. Defaults to 200.

          objective_label: Human-readable label for the objective, shown everywhere the job appears.
              Required with objectiveMetricDefinitionId.

          objective_metric_definition_id: The metric that defines success: a pass/fail metric, or a threshold variant of a
              scale metric (for example "PII Handling >= 4"). Roark measures the pass rate of
              this metric across simulated calls. Required unless issueId is set; with issueId
              and no metric, the job is started with the defaults of a one-click issue fix
              (the issue's check or one Roark writes from it, 90%, at most 50 simulated
              calls).

          staging_agent_id: An existing agent to stage changes on instead of the default shadow clone. Must
              be a different agent from agentId, on the same provider. Does not apply to an
              agent hosted on Roark.

          target_value: The pass-rate percentage that counts as fixed. Defaults to 90, the only value an
              issue fix without objectiveMetricDefinitionId takes.

          validation_run_plan_id: An existing simulation run plan to validate with. Omit to let Roark author its
              own suite.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/autoimprove/job",
            body=maybe_transform(
                {
                    "agent_id": agent_id,
                    "customer_integration_id": customer_integration_id,
                    "issue_id": issue_id,
                    "max_iterations": max_iterations,
                    "max_sim_calls": max_sim_calls,
                    "objective_label": objective_label,
                    "objective_metric_definition_id": objective_metric_definition_id,
                    "staging_agent_id": staging_agent_id,
                    "target_value": target_value,
                    "validation_run_plan_id": validation_run_plan_id,
                },
                autoimprove_job_create_params.AutoimproveJobCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobCreateResponse,
        )

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobListResponse:
        """List the Autoimprove jobs in this project, most recent first, capped at 100.

        A
        job is one autonomous engagement: Roark improving one agent toward one objective
        metric on a staging copy, with a human-gated promote to production at the end.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/autoimprove/job",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobListResponse,
        )

    def answer_question(
        self,
        job_id: str,
        *,
        text: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobAnswerQuestionResponse:
        """Answer the question a job is blocked on.

        Only meaningful while the job status is
        NEEDS_INPUT (the open QUESTION entry carries the offered options; free text is
        also accepted). Otherwise returns a conflict.

        Args:
          text: The message for Roark.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/autoimprove/job/{job_id}/answer",
            body=maybe_transform(
                {"text": text}, autoimprove_job_answer_question_params.AutoimproveJobAnswerQuestionParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobAnswerQuestionResponse,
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
    ) -> AutoimproveJobCancelResponse:
        """Stop a live job.

        Production is never changed by a cancel; everything the job set
        up (the shadow agent, its phone number, authored test flows and run plan) is
        cleaned up automatically.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/autoimprove/job/{job_id}/cancel",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobCancelResponse,
        )

    def create_pull_request(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobCreatePullRequestResponse:
        """
        Ask Roark for a GitHub pull request on the repository the agent is applied from.
        The agent has to be managed by config as code, and GitHub connected to the
        organization. For a fix that is ready after GitHub was connected, Roark opens it
        by itself the first time. Ask for the fixes that waited before that, and to try
        one again after what stood in its way is gone. Roark opens it in the background.
        Read `pullRequest` of the job for its number and link, or for `reasonText` when
        there is none. One that Roark is already opening keeps its place, and asking
        again does not speed it up. Roark never merges a pull request.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/autoimprove/job/{job_id}/pull-request",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobCreatePullRequestResponse,
        )

    def dismiss(
        self,
        job_id: str,
        *,
        note: Optional[str] | Omit = omit,
        reason: Optional[Literal["NOT_A_REAL_PROBLEM", "FIX_IS_WRONG", "WANTED_BEHAVIOUR", "OTHER"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobDismissResponse:
        """
        Discard a verified job without promoting: production stays untouched and the
        staging resources are cleaned up. Only a job in AWAITING_PROMOTE can be
        dismissed. Roark closes the open pull request of the job, but a change that is
        already merged stays in your repository and goes live with your next config
        apply, unless you revert it on GitHub first. The job ends as DISMISSED, with who
        dismissed it and when. The body is optional: send a reason, a note, both or
        neither.

        Args:
          note: Why, in your own words. Up to 2000 characters.

          reason: Why you are turning the job down: NOT_A_REAL_PROBLEM, FIX_IS_WRONG,
              WANTED_BEHAVIOUR (the agent should keep doing this) or OTHER.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/autoimprove/job/{job_id}/dismiss",
            body=maybe_transform(
                {
                    "note": note,
                    "reason": reason,
                },
                autoimprove_job_dismiss_params.AutoimproveJobDismissParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobDismissResponse,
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
    ) -> AutoimproveJobGetByIDResponse:
        """
        Fetch one job with its full worklog: every step Roark took, the validation
        batches with their pass-rate movement, any question it is waiting on, and its
        final report once concluded. For an agent managed by config as code it also has
        the lines to put in the config, in `configChange`: Roark marks the job live when
        an apply of the config has them. `pullRequest` says where the GitHub pull
        request with those lines stands.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            f"/v1/autoimprove/job/{job_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobGetByIDResponse,
        )

    def promote(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobPromoteResponse:
        """Apply the verified staging changes to the PRODUCTION agent.

        Only a job in
        AWAITING_PROMOTE can be promoted. For an agent hosted on Roark, promoting
        publishes the changes as a new version, which you can undo with the rollback
        endpoint. It returns a conflict while the agent has an open draft, or once
        another version went live after the job started. For any other agent, a snapshot
        of the production configuration is taken immediately before the write, so the
        promote is fully rollbackable. After the promote the staging shadow and its
        phone number are cleaned up. A job on an agent managed by config as code is not
        promoted here: it returns a conflict with the code `agent_config_managed`. For
        an agent hosted on Roark, put the lines of `configChange` of the job in your
        config and apply, and Roark marks the job live. For any other agent, make the
        changes where the agent is built, then dismiss the job.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/autoimprove/job/{job_id}/promote",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobPromoteResponse,
        )

    def rollback(
        self,
        job_id: str,
        *,
        reopen_issue: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobRollbackResponse:
        """
        Undo a promoted job on an agent hosted on Roark: the version that was live
        before the job goes live again, published as a new version. Only the latest
        change can be undone this way. Once a version with other changes is live, roll
        back to the version you want through the agent version endpoints instead. A job
        that went live through an apply of a config as code (`configOutcome` is
        LIVE_AS_TESTED or LIVE_WITH_CHANGES) is not rolled back here: it returns a
        conflict with the code `agent_config_managed`. Take its change out of the config
        and apply again, and Roark marks the job rolled back. `configChange` of the job
        has the lines to take out. The body is optional. Send `reopenIssue: true` to
        reopen the issue the job resolved at the same time (issueReopenedAt says when it
        did). Roark does not start another job for that issue by itself, so it waits for
        you. Without it, the issue stays resolved.

        Args:
          reopen_issue: Also reopen the issue the job resolved, in the same step. The issue is reopened,
              not counted as a regression, and Roark does not start another job for it by
              itself: start the next one yourself. Ignored when the job's issue is not
              resolved by this job (already open, resolved another way, or none). Defaults to
              false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/autoimprove/job/{job_id}/rollback",
            body=maybe_transform(
                {"reopen_issue": reopen_issue}, autoimprove_job_rollback_params.AutoimproveJobRollbackParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobRollbackResponse,
        )

    def send_guidance(
        self,
        job_id: str,
        *,
        text: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobSendGuidanceResponse:
        """Steer Roark mid-job.

        The message is folded into its next decision and is
        binding. Accepted while the job is live (RUNNING, NEEDS_INPUT, or PAUSED); a
        concluded job returns a conflict.

        Args:
          text: The message for Roark.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            f"/v1/autoimprove/job/{job_id}/guidance",
            body=maybe_transform({"text": text}, autoimprove_job_send_guidance_params.AutoimproveJobSendGuidanceParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobSendGuidanceResponse,
        )


class AsyncAutoimproveJobResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAutoimproveJobResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAutoimproveJobResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAutoimproveJobResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncAutoimproveJobResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        agent_id: str,
        customer_integration_id: str | Omit = omit,
        issue_id: str | Omit = omit,
        max_iterations: int | Omit = omit,
        max_sim_calls: int | Omit = omit,
        objective_label: str | Omit = omit,
        objective_metric_definition_id: str | Omit = omit,
        staging_agent_id: str | Omit = omit,
        target_value: float | Omit = omit,
        validation_run_plan_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobCreateResponse:
        """Commission Roark on an objective.

        It sets up a staging copy (a shadow clone of
        the agent, your designated staging agent, or a copy of the settings for an agent
        hosted on Roark), authors a validation suite of simulated callers, measures a
        baseline, changes the staging configuration, and re-tests until the objective
        metric passes its target. Production is never touched by the loop; verified
        changes wait for promotion. An agent on a provider (Vapi, Retell, or ElevenLabs)
        requires an active integration with agent config writes enabled. An agent hosted
        on Roark requires nothing else. One live job per agent: starting a second
        returns a conflict. Pass issueId to fix an issue. The issue must be in this
        project and its conversations with the agent; the job is then the issue's fix,
        and Roark starts no automatic fix for it. With issueId and no
        objectiveMetricDefinitionId, the job starts with the defaults of a one-click
        issue fix: the issue's check (or one Roark writes from it), a 90% pass rate and
        at most 50 simulated calls. It is refused with 409 when the agent cannot take a
        fix now (code improvement_cannot_start) or a job is live for it (code
        improvement_fix_already_running), with the reason in the message. The job runs
        asynchronously; poll GET /v1/autoimprove/job/{jobId} or watch it in the
        dashboard. When its status is NEEDS_INPUT, answer via the answer endpoint; when
        AWAITING_PROMOTE, promote or dismiss.

        Args:
          agent_id: The production agent to improve. It is never modified until you promote.

          customer_integration_id: The provider integration whose credentials Roark uses. Omit to use the project's
              active integration for the agent's provider. The integration must have agent
              config writes enabled. Not needed for an agent hosted on Roark.

          issue_id: The issue this job fixes. It must be in this project, and its conversations must
              be with agentId. The job then counts as the issue's fix: Roark starts no
              automatic fix for it, and the issue links to the job.

          max_iterations: Cap on decision turns. Defaults to 50.

          max_sim_calls: Cap on simulated calls dialed. Defaults to 200.

          objective_label: Human-readable label for the objective, shown everywhere the job appears.
              Required with objectiveMetricDefinitionId.

          objective_metric_definition_id: The metric that defines success: a pass/fail metric, or a threshold variant of a
              scale metric (for example "PII Handling >= 4"). Roark measures the pass rate of
              this metric across simulated calls. Required unless issueId is set; with issueId
              and no metric, the job is started with the defaults of a one-click issue fix
              (the issue's check or one Roark writes from it, 90%, at most 50 simulated
              calls).

          staging_agent_id: An existing agent to stage changes on instead of the default shadow clone. Must
              be a different agent from agentId, on the same provider. Does not apply to an
              agent hosted on Roark.

          target_value: The pass-rate percentage that counts as fixed. Defaults to 90, the only value an
              issue fix without objectiveMetricDefinitionId takes.

          validation_run_plan_id: An existing simulation run plan to validate with. Omit to let Roark author its
              own suite.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/autoimprove/job",
            body=await async_maybe_transform(
                {
                    "agent_id": agent_id,
                    "customer_integration_id": customer_integration_id,
                    "issue_id": issue_id,
                    "max_iterations": max_iterations,
                    "max_sim_calls": max_sim_calls,
                    "objective_label": objective_label,
                    "objective_metric_definition_id": objective_metric_definition_id,
                    "staging_agent_id": staging_agent_id,
                    "target_value": target_value,
                    "validation_run_plan_id": validation_run_plan_id,
                },
                autoimprove_job_create_params.AutoimproveJobCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobCreateResponse,
        )

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobListResponse:
        """List the Autoimprove jobs in this project, most recent first, capped at 100.

        A
        job is one autonomous engagement: Roark improving one agent toward one objective
        metric on a staging copy, with a human-gated promote to production at the end.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/autoimprove/job",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobListResponse,
        )

    async def answer_question(
        self,
        job_id: str,
        *,
        text: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobAnswerQuestionResponse:
        """Answer the question a job is blocked on.

        Only meaningful while the job status is
        NEEDS_INPUT (the open QUESTION entry carries the offered options; free text is
        also accepted). Otherwise returns a conflict.

        Args:
          text: The message for Roark.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/autoimprove/job/{job_id}/answer",
            body=await async_maybe_transform(
                {"text": text}, autoimprove_job_answer_question_params.AutoimproveJobAnswerQuestionParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobAnswerQuestionResponse,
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
    ) -> AutoimproveJobCancelResponse:
        """Stop a live job.

        Production is never changed by a cancel; everything the job set
        up (the shadow agent, its phone number, authored test flows and run plan) is
        cleaned up automatically.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/autoimprove/job/{job_id}/cancel",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobCancelResponse,
        )

    async def create_pull_request(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobCreatePullRequestResponse:
        """
        Ask Roark for a GitHub pull request on the repository the agent is applied from.
        The agent has to be managed by config as code, and GitHub connected to the
        organization. For a fix that is ready after GitHub was connected, Roark opens it
        by itself the first time. Ask for the fixes that waited before that, and to try
        one again after what stood in its way is gone. Roark opens it in the background.
        Read `pullRequest` of the job for its number and link, or for `reasonText` when
        there is none. One that Roark is already opening keeps its place, and asking
        again does not speed it up. Roark never merges a pull request.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/autoimprove/job/{job_id}/pull-request",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobCreatePullRequestResponse,
        )

    async def dismiss(
        self,
        job_id: str,
        *,
        note: Optional[str] | Omit = omit,
        reason: Optional[Literal["NOT_A_REAL_PROBLEM", "FIX_IS_WRONG", "WANTED_BEHAVIOUR", "OTHER"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobDismissResponse:
        """
        Discard a verified job without promoting: production stays untouched and the
        staging resources are cleaned up. Only a job in AWAITING_PROMOTE can be
        dismissed. Roark closes the open pull request of the job, but a change that is
        already merged stays in your repository and goes live with your next config
        apply, unless you revert it on GitHub first. The job ends as DISMISSED, with who
        dismissed it and when. The body is optional: send a reason, a note, both or
        neither.

        Args:
          note: Why, in your own words. Up to 2000 characters.

          reason: Why you are turning the job down: NOT_A_REAL_PROBLEM, FIX_IS_WRONG,
              WANTED_BEHAVIOUR (the agent should keep doing this) or OTHER.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/autoimprove/job/{job_id}/dismiss",
            body=await async_maybe_transform(
                {
                    "note": note,
                    "reason": reason,
                },
                autoimprove_job_dismiss_params.AutoimproveJobDismissParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobDismissResponse,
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
    ) -> AutoimproveJobGetByIDResponse:
        """
        Fetch one job with its full worklog: every step Roark took, the validation
        batches with their pass-rate movement, any question it is waiting on, and its
        final report once concluded. For an agent managed by config as code it also has
        the lines to put in the config, in `configChange`: Roark marks the job live when
        an apply of the config has them. `pullRequest` says where the GitHub pull
        request with those lines stands.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            f"/v1/autoimprove/job/{job_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobGetByIDResponse,
        )

    async def promote(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobPromoteResponse:
        """Apply the verified staging changes to the PRODUCTION agent.

        Only a job in
        AWAITING_PROMOTE can be promoted. For an agent hosted on Roark, promoting
        publishes the changes as a new version, which you can undo with the rollback
        endpoint. It returns a conflict while the agent has an open draft, or once
        another version went live after the job started. For any other agent, a snapshot
        of the production configuration is taken immediately before the write, so the
        promote is fully rollbackable. After the promote the staging shadow and its
        phone number are cleaned up. A job on an agent managed by config as code is not
        promoted here: it returns a conflict with the code `agent_config_managed`. For
        an agent hosted on Roark, put the lines of `configChange` of the job in your
        config and apply, and Roark marks the job live. For any other agent, make the
        changes where the agent is built, then dismiss the job.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/autoimprove/job/{job_id}/promote",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobPromoteResponse,
        )

    async def rollback(
        self,
        job_id: str,
        *,
        reopen_issue: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobRollbackResponse:
        """
        Undo a promoted job on an agent hosted on Roark: the version that was live
        before the job goes live again, published as a new version. Only the latest
        change can be undone this way. Once a version with other changes is live, roll
        back to the version you want through the agent version endpoints instead. A job
        that went live through an apply of a config as code (`configOutcome` is
        LIVE_AS_TESTED or LIVE_WITH_CHANGES) is not rolled back here: it returns a
        conflict with the code `agent_config_managed`. Take its change out of the config
        and apply again, and Roark marks the job rolled back. `configChange` of the job
        has the lines to take out. The body is optional. Send `reopenIssue: true` to
        reopen the issue the job resolved at the same time (issueReopenedAt says when it
        did). Roark does not start another job for that issue by itself, so it waits for
        you. Without it, the issue stays resolved.

        Args:
          reopen_issue: Also reopen the issue the job resolved, in the same step. The issue is reopened,
              not counted as a regression, and Roark does not start another job for it by
              itself: start the next one yourself. Ignored when the job's issue is not
              resolved by this job (already open, resolved another way, or none). Defaults to
              false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/autoimprove/job/{job_id}/rollback",
            body=await async_maybe_transform(
                {"reopen_issue": reopen_issue}, autoimprove_job_rollback_params.AutoimproveJobRollbackParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobRollbackResponse,
        )

    async def send_guidance(
        self,
        job_id: str,
        *,
        text: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutoimproveJobSendGuidanceResponse:
        """Steer Roark mid-job.

        The message is folded into its next decision and is
        binding. Accepted while the job is live (RUNNING, NEEDS_INPUT, or PAUSED); a
        concluded job returns a conflict.

        Args:
          text: The message for Roark.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            f"/v1/autoimprove/job/{job_id}/guidance",
            body=await async_maybe_transform(
                {"text": text}, autoimprove_job_send_guidance_params.AutoimproveJobSendGuidanceParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AutoimproveJobSendGuidanceResponse,
        )


class AutoimproveJobResourceWithRawResponse:
    def __init__(self, autoimprove_job: AutoimproveJobResource) -> None:
        self._autoimprove_job = autoimprove_job

        self.create = to_raw_response_wrapper(
            autoimprove_job.create,
        )
        self.list = to_raw_response_wrapper(
            autoimprove_job.list,
        )
        self.answer_question = to_raw_response_wrapper(
            autoimprove_job.answer_question,
        )
        self.cancel = to_raw_response_wrapper(
            autoimprove_job.cancel,
        )
        self.create_pull_request = to_raw_response_wrapper(
            autoimprove_job.create_pull_request,
        )
        self.dismiss = to_raw_response_wrapper(
            autoimprove_job.dismiss,
        )
        self.get_by_id = to_raw_response_wrapper(
            autoimprove_job.get_by_id,
        )
        self.promote = to_raw_response_wrapper(
            autoimprove_job.promote,
        )
        self.rollback = to_raw_response_wrapper(
            autoimprove_job.rollback,
        )
        self.send_guidance = to_raw_response_wrapper(
            autoimprove_job.send_guidance,
        )


class AsyncAutoimproveJobResourceWithRawResponse:
    def __init__(self, autoimprove_job: AsyncAutoimproveJobResource) -> None:
        self._autoimprove_job = autoimprove_job

        self.create = async_to_raw_response_wrapper(
            autoimprove_job.create,
        )
        self.list = async_to_raw_response_wrapper(
            autoimprove_job.list,
        )
        self.answer_question = async_to_raw_response_wrapper(
            autoimprove_job.answer_question,
        )
        self.cancel = async_to_raw_response_wrapper(
            autoimprove_job.cancel,
        )
        self.create_pull_request = async_to_raw_response_wrapper(
            autoimprove_job.create_pull_request,
        )
        self.dismiss = async_to_raw_response_wrapper(
            autoimprove_job.dismiss,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            autoimprove_job.get_by_id,
        )
        self.promote = async_to_raw_response_wrapper(
            autoimprove_job.promote,
        )
        self.rollback = async_to_raw_response_wrapper(
            autoimprove_job.rollback,
        )
        self.send_guidance = async_to_raw_response_wrapper(
            autoimprove_job.send_guidance,
        )


class AutoimproveJobResourceWithStreamingResponse:
    def __init__(self, autoimprove_job: AutoimproveJobResource) -> None:
        self._autoimprove_job = autoimprove_job

        self.create = to_streamed_response_wrapper(
            autoimprove_job.create,
        )
        self.list = to_streamed_response_wrapper(
            autoimprove_job.list,
        )
        self.answer_question = to_streamed_response_wrapper(
            autoimprove_job.answer_question,
        )
        self.cancel = to_streamed_response_wrapper(
            autoimprove_job.cancel,
        )
        self.create_pull_request = to_streamed_response_wrapper(
            autoimprove_job.create_pull_request,
        )
        self.dismiss = to_streamed_response_wrapper(
            autoimprove_job.dismiss,
        )
        self.get_by_id = to_streamed_response_wrapper(
            autoimprove_job.get_by_id,
        )
        self.promote = to_streamed_response_wrapper(
            autoimprove_job.promote,
        )
        self.rollback = to_streamed_response_wrapper(
            autoimprove_job.rollback,
        )
        self.send_guidance = to_streamed_response_wrapper(
            autoimprove_job.send_guidance,
        )


class AsyncAutoimproveJobResourceWithStreamingResponse:
    def __init__(self, autoimprove_job: AsyncAutoimproveJobResource) -> None:
        self._autoimprove_job = autoimprove_job

        self.create = async_to_streamed_response_wrapper(
            autoimprove_job.create,
        )
        self.list = async_to_streamed_response_wrapper(
            autoimprove_job.list,
        )
        self.answer_question = async_to_streamed_response_wrapper(
            autoimprove_job.answer_question,
        )
        self.cancel = async_to_streamed_response_wrapper(
            autoimprove_job.cancel,
        )
        self.create_pull_request = async_to_streamed_response_wrapper(
            autoimprove_job.create_pull_request,
        )
        self.dismiss = async_to_streamed_response_wrapper(
            autoimprove_job.dismiss,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            autoimprove_job.get_by_id,
        )
        self.promote = async_to_streamed_response_wrapper(
            autoimprove_job.promote,
        )
        self.rollback = async_to_streamed_response_wrapper(
            autoimprove_job.rollback,
        )
        self.send_guidance = async_to_streamed_response_wrapper(
            autoimprove_job.send_guidance,
        )

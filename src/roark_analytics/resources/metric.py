# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable, Optional, overload
from typing_extensions import Literal

import httpx

from ..types import (
    metric_list_definitions_params,
    metric_create_definition_params,
    metric_update_definition_params,
    metric_list_pronunciation_lists_params,
    metric_create_pronunciation_list_params,
    metric_update_pronunciation_list_params,
    metric_replace_pronunciation_list_entries_params,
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
from ..types.metric_list_definitions_response import MetricListDefinitionsResponse
from ..types.metric_create_definition_response import MetricCreateDefinitionResponse
from ..types.metric_update_definition_response import MetricUpdateDefinitionResponse
from ..types.metric_get_pronunciation_list_response import MetricGetPronunciationListResponse
from ..types.metric_list_pronunciation_lists_response import MetricListPronunciationListsResponse
from ..types.metric_create_pronunciation_list_response import MetricCreatePronunciationListResponse
from ..types.metric_delete_pronunciation_list_response import MetricDeletePronunciationListResponse
from ..types.metric_update_pronunciation_list_response import MetricUpdatePronunciationListResponse
from ..types.metric_replace_pronunciation_list_entries_response import MetricReplacePronunciationListEntriesResponse

__all__ = ["MetricResource", "AsyncMetricResource"]


class MetricResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> MetricResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return MetricResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MetricResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return MetricResourceWithStreamingResponse(self)

    @overload
    def create_definition(
        self,
        *,
        calculation_type: Literal["LLM_JUDGE"],
        name: str,
        output_type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"],
        analysis_package_id: str | Omit = omit,
        applicability_condition: Optional[str] | Omit = omit,
        boolean_false_label: str | Omit = omit,
        boolean_true_label: str | Omit = omit,
        classification_options: Iterable[metric_create_definition_params.PromptMetricInputClassificationOption]
        | Omit = omit,
        grades_short_calls: bool | Omit = omit,
        llm_prompt: str | Omit = omit,
        max_classifications: int | Omit = omit,
        metric_id: str | Omit = omit,
        participant_role: Literal["AGENT", "CUSTOMER", "SIMULATED_CUSTOMER", "BACKGROUND_SPEAKER"] | Omit = omit,
        scale_labels: Iterable[metric_create_definition_params.PromptMetricInputScaleLabel] | Omit = omit,
        scale_max: int | Omit = omit,
        scale_min: int | Omit = omit,
        scope: Literal["GLOBAL", "PER_PARTICIPANT"] | Omit = omit,
        slug: str | Omit = omit,
        supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        """Create a new metric definition.

        The `calculationType` field selects the variant:
        LLM_JUDGE (LLM-evaluated), FORMULA (computed from a math expression over other
        metrics), or PATTERN (detects a trigger→outcome pattern within a window). To
        create a threshold on top of an existing metric, use `POST
        /metric/definitions/{idOrSlug}/thresholds` instead.

        Args:
          calculation_type: LLM-evaluated metric.

          name: Name of the metric

          output_type: Type of value this metric produces

          analysis_package_id: ID of the analysis package to add this metric to. Optional: when omitted, the
              metric is added to a default "Custom Metrics" package for your project (created
              automatically the first time).

          applicability_condition: When this metric applies, in plain words (for example "the caller asks to stop
              being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
              meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
              verdict, and checks on it count only the conversations it applies to. Null or
              empty: it applies to every conversation.

          boolean_false_label: Label for the false case (only for BOOLEAN type)

          boolean_true_label: Label for the true case (only for BOOLEAN type)

          classification_options: Options for classification. Required for CLASSIFICATION type.

          grades_short_calls: Score this metric on a simulated call with fewer than 4 transcript lines or
              where your agent never spoke (custom metrics only, not ones that judge the
              audio). Such calls skip every other metric. Default false.

          llm_prompt: LLM prompt/criteria for evaluating this metric. Required for BOOLEAN, NUMERIC,
              TEXT, and SCALE types. A custom metric prompt must include a transcript variable
              such as `{{transcript}}` and `{{world_context}}`, which gives the judge the
              current date and time when it grades.

          max_classifications: Maximum number of classifications that can be selected (only for CLASSIFICATION
              type)

          metric_id: Alias of `slug` accepted for backwards compatibility. Use `slug` for new
              integrations.

          participant_role: Participant role to evaluate. Required when scope is PER_PARTICIPANT.

          scale_labels: Labels for scale ranges (only for SCALE type)

          scale_max: Maximum value for scale. Required for SCALE type.

          scale_min: Minimum value for scale. Required for SCALE type.

          scope: Whether metric is global or per-participant (default: GLOBAL)

          slug: Stable slug for the metric. Auto-generated from name if omitted.

          supported_contexts: What the judge grades (default: ["CALL"], the whole conversation). ["CALL",
              "SEGMENT"] also grades each utterance of `participantRole`; ["CALL", "TURN"]
              also grades each agent reply to the caller (requires `participantRole: AGENT`).
              Per-utterance and per-reply grading needs `scope: PER_PARTICIPANT` and a
              BOOLEAN, SCALE, NUMERIC or COUNT output; the CALL value stays the graded result
              and the per-unit values are its evidence.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create_definition(
        self,
        *,
        calculation_type: Literal["FORMULA"],
        formula: str,
        name: str,
        output_type: Literal["NUMERIC", "BOOLEAN"],
        sources: Iterable[metric_create_definition_params.FormulaMetricInputSource],
        analysis_package_id: str | Omit = omit,
        metric_id: str | Omit = omit,
        slug: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        """Create a new metric definition.

        The `calculationType` field selects the variant:
        LLM_JUDGE (LLM-evaluated), FORMULA (computed from a math expression over other
        metrics), or PATTERN (detects a trigger→outcome pattern within a window). To
        create a threshold on top of an existing metric, use `POST
        /metric/definitions/{idOrSlug}/thresholds` instead.

        Args:
          calculation_type: Metric computed by evaluating a mathematical expression over other metrics.

          formula: Formula expression using `{{id:<uuid>}}` references to source metrics. Operators
              depend on output type: +, -, *, / for NUMERIC; ==, !=, >=, <=, >, < for BOOLEAN.

          name: Name of the metric

          output_type: Output type of the formula. NUMERIC for arithmetic expressions, BOOLEAN for
              comparison expressions.

          sources: Source metrics referenced by the formula. Minimum 2.

          analysis_package_id: ID of the analysis package to add this metric to. Optional: when omitted, the
              metric is added to a default "Custom Metrics" package for your project (created
              automatically the first time).

          metric_id: Alias of `slug` accepted for backwards compatibility. Use `slug` for new
              integrations.

          slug: Stable slug for the metric. Auto-generated from name if omitted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create_definition(
        self,
        *,
        calculation_type: Literal["PATTERN"],
        name: str,
        operation: Literal["PATTERN_EXISTS", "PATTERN_COUNT", "OUTCOME_AGGREGATE"],
        outcome: metric_create_definition_params.PatternMetricInputOutcome,
        analysis_package_id: str | Omit = omit,
        metric_id: str | Omit = omit,
        slug: str | Omit = omit,
        trigger: metric_create_definition_params.PatternMetricInputTrigger | Omit = omit,
        trigger_combinator: Literal["AND", "OR"] | Omit = omit,
        triggers: Iterable[metric_create_definition_params.PatternMetricInputTrigger] | Omit = omit,
        window_mode: Literal["seconds", "segments"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        """Create a new metric definition.

        The `calculationType` field selects the variant:
        LLM_JUDGE (LLM-evaluated), FORMULA (computed from a math expression over other
        metrics), or PATTERN (detects a trigger→outcome pattern within a window). To
        create a threshold on top of an existing metric, use `POST
        /metric/definitions/{idOrSlug}/thresholds` instead.

        Args:
          calculation_type: Metric detecting temporal patterns: a trigger condition followed by an outcome
              within a window.

          name: Name of the metric

          operation: Pattern operation. PATTERN_EXISTS produces a BOOLEAN; PATTERN_COUNT produces a
              NUMERIC count; OUTCOME_AGGREGATE aggregates a numeric outcome.

          outcome: Outcome condition evaluated within the window relative to the trigger.

          analysis_package_id: ID of the analysis package to add this metric to. Optional: when omitted, the
              metric is added to a default "Custom Metrics" package for your project (created
              automatically the first time).

          metric_id: Alias of `slug` accepted for backwards compatibility. Use `slug` for new
              integrations.

          slug: Stable slug for the metric. Auto-generated from name if omitted.

          trigger: Single trigger condition. Use either trigger or triggers + triggerCombinator.

          trigger_combinator: How to combine multiple triggers. Required when triggers has more than 1 entry.

          triggers: Multiple trigger conditions. Use with triggerCombinator.

          window_mode: Unit for trigger/outcome window values (default: seconds)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create_definition(
        self,
        *,
        calculation_type: Literal["HTTP_REQUEST"],
        http_request: metric_create_definition_params.HTTPRequestMetricInputHTTPRequest,
        name: str,
        analysis_package_id: str | Omit = omit,
        boolean_false_label: str | Omit = omit,
        boolean_true_label: str | Omit = omit,
        grades_short_calls: bool | Omit = omit,
        metric_id: str | Omit = omit,
        slug: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        """Create a new metric definition.

        The `calculationType` field selects the variant:
        LLM_JUDGE (LLM-evaluated), FORMULA (computed from a math expression over other
        metrics), or PATTERN (detects a trigger→outcome pattern within a window). To
        create a threshold on top of an existing metric, use `POST
        /metric/definitions/{idOrSlug}/thresholds` instead.

        Args:
          calculation_type: BOOLEAN metric answered by your own endpoint. Roark sends a request about each
              call, live or simulated, and your endpoint answers {"passed": true | false,
              "reason": "..."}.

          http_request: The request to send. With no body, Roark POSTs the default payload: { version,
              requestId, metric, call, simulation }.

          name: Name of the metric

          analysis_package_id: ID of the analysis package to add this metric to. Optional: when omitted, the
              metric is added to a default "Custom Metrics" package for your project (created
              automatically the first time).

          boolean_false_label: What a failed check is called (default: Fail)

          boolean_true_label: What a passed check is called (default: Pass)

          grades_short_calls: Score this metric on a simulated call with fewer than 4 transcript lines or
              where your agent never spoke (custom metrics only, not ones that judge the
              audio). Such calls skip every other metric. Default false.

          metric_id: Alias of `slug` accepted for backwards compatibility. Use `slug` for new
              integrations.

          slug: Stable slug for the metric. Auto-generated from name if omitted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["calculation_type", "name", "output_type"],
        ["calculation_type", "formula", "name", "output_type", "sources"],
        ["calculation_type", "name", "operation", "outcome"],
        ["calculation_type", "http_request", "name"],
    )
    def create_definition(
        self,
        *,
        calculation_type: Literal["LLM_JUDGE", "FORMULA", "PATTERN", "HTTP_REQUEST"],
        name: str,
        output_type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"] | Omit = omit,
        analysis_package_id: str | Omit = omit,
        applicability_condition: Optional[str] | Omit = omit,
        boolean_false_label: str | Omit = omit,
        boolean_true_label: str | Omit = omit,
        classification_options: Iterable[metric_create_definition_params.PromptMetricInputClassificationOption]
        | Omit = omit,
        grades_short_calls: bool | Omit = omit,
        llm_prompt: str | Omit = omit,
        max_classifications: int | Omit = omit,
        metric_id: str | Omit = omit,
        participant_role: Literal["AGENT", "CUSTOMER", "SIMULATED_CUSTOMER", "BACKGROUND_SPEAKER"] | Omit = omit,
        scale_labels: Iterable[metric_create_definition_params.PromptMetricInputScaleLabel] | Omit = omit,
        scale_max: int | Omit = omit,
        scale_min: int | Omit = omit,
        scope: Literal["GLOBAL", "PER_PARTICIPANT"] | Omit = omit,
        slug: str | Omit = omit,
        supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] | Omit = omit,
        formula: str | Omit = omit,
        sources: Iterable[metric_create_definition_params.FormulaMetricInputSource] | Omit = omit,
        operation: Literal["PATTERN_EXISTS", "PATTERN_COUNT", "OUTCOME_AGGREGATE"] | Omit = omit,
        outcome: metric_create_definition_params.PatternMetricInputOutcome | Omit = omit,
        trigger: metric_create_definition_params.PatternMetricInputTrigger | Omit = omit,
        trigger_combinator: Literal["AND", "OR"] | Omit = omit,
        triggers: Iterable[metric_create_definition_params.PatternMetricInputTrigger] | Omit = omit,
        window_mode: Literal["seconds", "segments"] | Omit = omit,
        http_request: metric_create_definition_params.HTTPRequestMetricInputHTTPRequest | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        return self._post(
            "/v1/metric/definitions",
            body=maybe_transform(
                {
                    "calculation_type": calculation_type,
                    "name": name,
                    "output_type": output_type,
                    "analysis_package_id": analysis_package_id,
                    "applicability_condition": applicability_condition,
                    "boolean_false_label": boolean_false_label,
                    "boolean_true_label": boolean_true_label,
                    "classification_options": classification_options,
                    "grades_short_calls": grades_short_calls,
                    "llm_prompt": llm_prompt,
                    "max_classifications": max_classifications,
                    "metric_id": metric_id,
                    "participant_role": participant_role,
                    "scale_labels": scale_labels,
                    "scale_max": scale_max,
                    "scale_min": scale_min,
                    "scope": scope,
                    "slug": slug,
                    "supported_contexts": supported_contexts,
                    "formula": formula,
                    "sources": sources,
                    "operation": operation,
                    "outcome": outcome,
                    "trigger": trigger,
                    "trigger_combinator": trigger_combinator,
                    "triggers": triggers,
                    "window_mode": window_mode,
                    "http_request": http_request,
                },
                metric_create_definition_params.MetricCreateDefinitionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricCreateDefinitionResponse,
        )

    def create_pronunciation_list(
        self,
        *,
        language: str,
        name: str,
        description: Optional[str] | Omit = omit,
        entries: Iterable[metric_create_pronunciation_list_params.Entry] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreatePronunciationListResponse:
        """
        Creates a pronunciation list for your organization, optionally with its words.
        Every project in the organization can use it. Point a pronunciation metric at it
        with `settings.pronunciation` on a metric policy or run plan metric. An entry
        can list several accepted pronunciations in `pronunciations`, each `{ "ipa":
        "..." }`, and the agent passes if it matches any of them. An entry sent without
        `pronunciations` (or with an empty array) keeps the pronunciations its word
        already has in the list, or gets one suggested for the list language; the
        response shows what was filled in, so check it and send your own
        `pronunciations` where it is wrong. A word is only scored once it has a
        pronunciation.

        Args:
          language: BCP 47 language tag, such as en-US, en-GB or hi-IN. Fixed once the list exists:
              make a separate list per language or accent.

          name: Name, unique in the organization

          description: Optional note on what the list covers

          entries: The words and phrases to score, at most 500, in the order to show them. Each can
              be listed once (case does not matter).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/metric/pronunciation-lists",
            body=maybe_transform(
                {
                    "language": language,
                    "name": name,
                    "description": description,
                    "entries": entries,
                },
                metric_create_pronunciation_list_params.MetricCreatePronunciationListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricCreatePronunciationListResponse,
        )

    def delete_pronunciation_list(
        self,
        list_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricDeletePronunciationListResponse:
        """Deletes a list and its words.

        Refused with 409 `resource_in_use`, naming them,
        while a metric policy, run plan or customer flow still scores a pronunciation
        metric against it: point those at another list first. Roark's SYSTEM lists can't
        be changed (403). A list managed by config as code (`configManaged: true`)
        returns 409: change it in the config file that declares it.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not list_id:
            raise ValueError(f"Expected a non-empty value for `list_id` but received {list_id!r}")
        return self._delete(
            f"/v1/metric/pronunciation-lists/{list_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricDeletePronunciationListResponse,
        )

    def get_pronunciation_list(
        self,
        list_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetPronunciationListResponse:
        """
        Returns one pronunciation list with its words and their accepted pronunciations
        in IPA.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not list_id:
            raise ValueError(f"Expected a non-empty value for `list_id` but received {list_id!r}")
        return self._get(
            f"/v1/metric/pronunciation-lists/{list_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricGetPronunciationListResponse,
        )

    def list_definitions(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricListDefinitionsResponse:
        """
        Fetch metric definitions available in the project, including both
        system-generated and custom metrics. Results are ordered by immutable definition
        ID; pass `nextCursor` to retrieve the following page.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/metric/definitions",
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
                    metric_list_definitions_params.MetricListDefinitionsParams,
                ),
            ),
            cast_to=MetricListDefinitionsResponse,
        )

    def list_pronunciation_lists(
        self,
        *,
        after: str | Omit = omit,
        language: str | Omit = omit,
        limit: int | Omit = omit,
        search_text: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricListPronunciationListsResponse:
        """
        Returns a page of the pronunciation lists this project can use, newest first:
        your organization's own (CUSTOM) and the ones Roark provides (SYSTEM). Words are
        left out; get a list by id for them.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/metric/pronunciation-lists",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "language": language,
                        "limit": limit,
                        "search_text": search_text,
                    },
                    metric_list_pronunciation_lists_params.MetricListPronunciationListsParams,
                ),
            ),
            cast_to=MetricListPronunciationListsResponse,
        )

    def replace_pronunciation_list_entries(
        self,
        list_id: str,
        *,
        entries: Iterable[metric_replace_pronunciation_list_entries_params.Entry],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricReplacePronunciationListEntriesResponse:
        """
        Replaces every word in the list with the ones sent, in one step: send the whole
        list, not a change. An empty array clears it. Lists belong to the organization,
        so this changes scoring for every project that uses the list. An entry can list
        several accepted pronunciations in `pronunciations`, each `{ "ipa": "..." }`,
        and the agent passes if it matches any of them. An entry sent without
        `pronunciations` (or with an empty array) keeps the pronunciations its word
        already has in the list, or gets one suggested for the list language; the
        response shows what was filled in, so check it and send your own
        `pronunciations` where it is wrong. A word is only scored once it has a
        pronunciation. Roark's SYSTEM lists can't be changed (403). A list managed by
        config as code (`configManaged: true`) returns 409: change it in the config file
        that declares it.

        Args:
          entries: The words and phrases to score, at most 500, in the order to show them. Each can
              be listed once (case does not matter).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not list_id:
            raise ValueError(f"Expected a non-empty value for `list_id` but received {list_id!r}")
        return self._put(
            f"/v1/metric/pronunciation-lists/{list_id}/entries",
            body=maybe_transform(
                {"entries": entries},
                metric_replace_pronunciation_list_entries_params.MetricReplacePronunciationListEntriesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricReplacePronunciationListEntriesResponse,
        )

    def update_definition(
        self,
        id_or_slug: str,
        *,
        analysis_package_id: object | Omit = omit,
        applicability_condition: Optional[str] | Omit = omit,
        boolean_false_label: str | Omit = omit,
        boolean_true_label: str | Omit = omit,
        calc_type: object | Omit = omit,
        change_reason: str | Omit = omit,
        classification_options: Iterable[metric_update_definition_params.ClassificationOption] | Omit = omit,
        formula: str | Omit = omit,
        grades_short_calls: bool | Omit = omit,
        http_request: metric_update_definition_params.HTTPRequest | Omit = omit,
        llm_prompt: str | Omit = omit,
        max_classifications: int | Omit = omit,
        metric_id: object | Omit = omit,
        name: str | Omit = omit,
        opens_issues: bool | Omit = omit,
        operator: Literal[
            "GREATER_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN", "LESS_THAN_OR_EQUALS", "EQUALS", "NOT_EQUALS"
        ]
        | Omit = omit,
        organization_id: object | Omit = omit,
        output_type: object | Omit = omit,
        participant_role: object | Omit = omit,
        project_id: object | Omit = omit,
        scale_labels: Iterable[metric_update_definition_params.ScaleLabel] | Omit = omit,
        scale_max: int | Omit = omit,
        scale_min: int | Omit = omit,
        scope: object | Omit = omit,
        slug: object | Omit = omit,
        source: object | Omit = omit,
        sources: Iterable[metric_update_definition_params.Source] | Omit = omit,
        supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] | Omit = omit,
        supports_multiple_variants: object | Omit = omit,
        threshold_value: str | Omit = omit,
        tool_definition_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricUpdateDefinitionResponse:
        """
        Update the editable subset of a custom metric definition, addressed by its UUID
        or its stable `slug`. Only the supplied fields are changed; omitted fields are
        left unchanged. Every update creates a new immutable version; the response
        carries the advanced `versionId`. Immutable fields (scope, outputType, calcType,
        …) are rejected, and which fields are editable depends on the metric (e.g.
        derived metrics only allow `name`). A threshold also takes a new `operator` and
        `thresholdValue`: the threshold keeps its id, and everything that uses it grades
        against the new limit from then on. Roark's own metrics are rejected here: this
        endpoint edits the shared definition, which every workspace sees. To change one
        for your workspace alone, edit its variant with PUT
        /v1/metric/definitions/{idOrSlug}/variants/{variantId}, which forks it for you
        and leaves every other workspace on the original. `opensIssues` is the
        exception: whether a live call that fails a threshold opens issues is a setting
        of your project, not of the definition, so it takes no new version and Roark’s
        own thresholds accept it.

        Args:
          applicability_condition: When this metric applies, in plain words (for example "the caller asks to stop
              being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
              meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
              verdict, and checks on it count only the conversations it applies to. Null or
              empty: it applies to every conversation. Send null or an empty string to remove
              it.

          boolean_false_label: New label for the false case (BOOLEAN output only)

          boolean_true_label: New label for the true case (BOOLEAN output only)

          change_reason: Optional free-text audit note recorded on the new version.

          classification_options: Replacement set of classification options (CLASSIFICATION output only)

          formula: New formula expression (FORMULA only). Pass `sources` alongside if the
              referenced metrics change.

          grades_short_calls: Score this metric on a simulated call with fewer than 4 transcript lines or
              where your agent never spoke (custom metrics only, not ones that judge the
              audio). Such calls skip every other metric. Default false.

          http_request: Replacement request (HTTP_REQUEST only). Send the whole request; omitted headers
              are removed.

          llm_prompt: New LLM prompt (only for LLM_JUDGE metrics whose prompt is editable). A custom
              metric prompt must include a transcript variable such as `{{transcript}}` and
              `{{world_context}}`, which gives the judge the current date and time when it
              grades.

          max_classifications: New maximum number of classifications (CLASSIFICATION output only)

          name: New name (only for metrics whose name is editable)

          opens_issues: Whether a live call that fails this threshold opens or joins an issue in this
              project even when no alert watches it (THRESHOLD only). Applies to this project
              alone, so Roark’s own thresholds take it too. Omit to leave it unchanged.

          operator: New comparison (THRESHOLD only). Changes the threshold everywhere it is used:
              every collector, run plan, flow and alert on it grades against the new rule from
              now on. Values already recorded stay as they are. A threshold name that was
              generated from its rule is rewritten; a name you gave it is kept. Refused with
              403 for a Roark threshold or one managed in config as code, and 409 when another
              threshold in the project already has the new rule.

          scale_labels: Replacement set of scale-range labels (SCALE output only)

          scale_max: New scale maximum (SCALE output only)

          scale_min: New scale minimum (SCALE output only)

          sources: Replacement formula sources, required when `formula` changes the referenced
              metrics (FORMULA only).

          supported_contexts: Replacement set of supported contexts. Omit to leave unchanged. Scope and
              participantRole cannot change after create, so moving to SEGMENT or TURN grading
              only works on a PER_PARTICIPANT metric (see create).

          threshold_value: New limit (THRESHOLD only), in the source metric's storage unit, as in
              `threshold.thresholdValue`. Omit `operator` to keep the current comparison.

          tool_definition_ids: Replacement set of scoped tool-definition ids (only for metrics whose tool
              scoping is editable)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id_or_slug:
            raise ValueError(f"Expected a non-empty value for `id_or_slug` but received {id_or_slug!r}")
        return self._put(
            f"/v1/metric/definitions/{id_or_slug}",
            body=maybe_transform(
                {
                    "analysis_package_id": analysis_package_id,
                    "applicability_condition": applicability_condition,
                    "boolean_false_label": boolean_false_label,
                    "boolean_true_label": boolean_true_label,
                    "calc_type": calc_type,
                    "change_reason": change_reason,
                    "classification_options": classification_options,
                    "formula": formula,
                    "grades_short_calls": grades_short_calls,
                    "http_request": http_request,
                    "llm_prompt": llm_prompt,
                    "max_classifications": max_classifications,
                    "metric_id": metric_id,
                    "name": name,
                    "opens_issues": opens_issues,
                    "operator": operator,
                    "organization_id": organization_id,
                    "output_type": output_type,
                    "participant_role": participant_role,
                    "project_id": project_id,
                    "scale_labels": scale_labels,
                    "scale_max": scale_max,
                    "scale_min": scale_min,
                    "scope": scope,
                    "slug": slug,
                    "source": source,
                    "sources": sources,
                    "supported_contexts": supported_contexts,
                    "supports_multiple_variants": supports_multiple_variants,
                    "threshold_value": threshold_value,
                    "tool_definition_ids": tool_definition_ids,
                },
                metric_update_definition_params.MetricUpdateDefinitionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricUpdateDefinitionResponse,
        )

    def update_pronunciation_list(
        self,
        list_id: str,
        *,
        description: Optional[str] | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricUpdatePronunciationListResponse:
        """Renames a list or changes its description.

        Omitted fields stay as they are. The
        language can't change: make a new list for another language. Words are replaced
        with PUT /v1/metric/pronunciation-lists/{listId}/entries. A name another list in
        the organization has is a 409. Roark's SYSTEM lists can't be changed (403). A
        list managed by config as code (`configManaged: true`) returns 409: change it in
        the config file that declares it.

        Args:
          description: New description. Omit to keep it, or send null to clear it.

          name: New name. Omit to keep it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not list_id:
            raise ValueError(f"Expected a non-empty value for `list_id` but received {list_id!r}")
        return self._put(
            f"/v1/metric/pronunciation-lists/{list_id}",
            body=maybe_transform(
                {
                    "description": description,
                    "name": name,
                },
                metric_update_pronunciation_list_params.MetricUpdatePronunciationListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricUpdatePronunciationListResponse,
        )


class AsyncMetricResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncMetricResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMetricResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMetricResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncMetricResourceWithStreamingResponse(self)

    @overload
    async def create_definition(
        self,
        *,
        calculation_type: Literal["LLM_JUDGE"],
        name: str,
        output_type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"],
        analysis_package_id: str | Omit = omit,
        applicability_condition: Optional[str] | Omit = omit,
        boolean_false_label: str | Omit = omit,
        boolean_true_label: str | Omit = omit,
        classification_options: Iterable[metric_create_definition_params.PromptMetricInputClassificationOption]
        | Omit = omit,
        grades_short_calls: bool | Omit = omit,
        llm_prompt: str | Omit = omit,
        max_classifications: int | Omit = omit,
        metric_id: str | Omit = omit,
        participant_role: Literal["AGENT", "CUSTOMER", "SIMULATED_CUSTOMER", "BACKGROUND_SPEAKER"] | Omit = omit,
        scale_labels: Iterable[metric_create_definition_params.PromptMetricInputScaleLabel] | Omit = omit,
        scale_max: int | Omit = omit,
        scale_min: int | Omit = omit,
        scope: Literal["GLOBAL", "PER_PARTICIPANT"] | Omit = omit,
        slug: str | Omit = omit,
        supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        """Create a new metric definition.

        The `calculationType` field selects the variant:
        LLM_JUDGE (LLM-evaluated), FORMULA (computed from a math expression over other
        metrics), or PATTERN (detects a trigger→outcome pattern within a window). To
        create a threshold on top of an existing metric, use `POST
        /metric/definitions/{idOrSlug}/thresholds` instead.

        Args:
          calculation_type: LLM-evaluated metric.

          name: Name of the metric

          output_type: Type of value this metric produces

          analysis_package_id: ID of the analysis package to add this metric to. Optional: when omitted, the
              metric is added to a default "Custom Metrics" package for your project (created
              automatically the first time).

          applicability_condition: When this metric applies, in plain words (for example "the caller asks to stop
              being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
              meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
              verdict, and checks on it count only the conversations it applies to. Null or
              empty: it applies to every conversation.

          boolean_false_label: Label for the false case (only for BOOLEAN type)

          boolean_true_label: Label for the true case (only for BOOLEAN type)

          classification_options: Options for classification. Required for CLASSIFICATION type.

          grades_short_calls: Score this metric on a simulated call with fewer than 4 transcript lines or
              where your agent never spoke (custom metrics only, not ones that judge the
              audio). Such calls skip every other metric. Default false.

          llm_prompt: LLM prompt/criteria for evaluating this metric. Required for BOOLEAN, NUMERIC,
              TEXT, and SCALE types. A custom metric prompt must include a transcript variable
              such as `{{transcript}}` and `{{world_context}}`, which gives the judge the
              current date and time when it grades.

          max_classifications: Maximum number of classifications that can be selected (only for CLASSIFICATION
              type)

          metric_id: Alias of `slug` accepted for backwards compatibility. Use `slug` for new
              integrations.

          participant_role: Participant role to evaluate. Required when scope is PER_PARTICIPANT.

          scale_labels: Labels for scale ranges (only for SCALE type)

          scale_max: Maximum value for scale. Required for SCALE type.

          scale_min: Minimum value for scale. Required for SCALE type.

          scope: Whether metric is global or per-participant (default: GLOBAL)

          slug: Stable slug for the metric. Auto-generated from name if omitted.

          supported_contexts: What the judge grades (default: ["CALL"], the whole conversation). ["CALL",
              "SEGMENT"] also grades each utterance of `participantRole`; ["CALL", "TURN"]
              also grades each agent reply to the caller (requires `participantRole: AGENT`).
              Per-utterance and per-reply grading needs `scope: PER_PARTICIPANT` and a
              BOOLEAN, SCALE, NUMERIC or COUNT output; the CALL value stays the graded result
              and the per-unit values are its evidence.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create_definition(
        self,
        *,
        calculation_type: Literal["FORMULA"],
        formula: str,
        name: str,
        output_type: Literal["NUMERIC", "BOOLEAN"],
        sources: Iterable[metric_create_definition_params.FormulaMetricInputSource],
        analysis_package_id: str | Omit = omit,
        metric_id: str | Omit = omit,
        slug: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        """Create a new metric definition.

        The `calculationType` field selects the variant:
        LLM_JUDGE (LLM-evaluated), FORMULA (computed from a math expression over other
        metrics), or PATTERN (detects a trigger→outcome pattern within a window). To
        create a threshold on top of an existing metric, use `POST
        /metric/definitions/{idOrSlug}/thresholds` instead.

        Args:
          calculation_type: Metric computed by evaluating a mathematical expression over other metrics.

          formula: Formula expression using `{{id:<uuid>}}` references to source metrics. Operators
              depend on output type: +, -, *, / for NUMERIC; ==, !=, >=, <=, >, < for BOOLEAN.

          name: Name of the metric

          output_type: Output type of the formula. NUMERIC for arithmetic expressions, BOOLEAN for
              comparison expressions.

          sources: Source metrics referenced by the formula. Minimum 2.

          analysis_package_id: ID of the analysis package to add this metric to. Optional: when omitted, the
              metric is added to a default "Custom Metrics" package for your project (created
              automatically the first time).

          metric_id: Alias of `slug` accepted for backwards compatibility. Use `slug` for new
              integrations.

          slug: Stable slug for the metric. Auto-generated from name if omitted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create_definition(
        self,
        *,
        calculation_type: Literal["PATTERN"],
        name: str,
        operation: Literal["PATTERN_EXISTS", "PATTERN_COUNT", "OUTCOME_AGGREGATE"],
        outcome: metric_create_definition_params.PatternMetricInputOutcome,
        analysis_package_id: str | Omit = omit,
        metric_id: str | Omit = omit,
        slug: str | Omit = omit,
        trigger: metric_create_definition_params.PatternMetricInputTrigger | Omit = omit,
        trigger_combinator: Literal["AND", "OR"] | Omit = omit,
        triggers: Iterable[metric_create_definition_params.PatternMetricInputTrigger] | Omit = omit,
        window_mode: Literal["seconds", "segments"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        """Create a new metric definition.

        The `calculationType` field selects the variant:
        LLM_JUDGE (LLM-evaluated), FORMULA (computed from a math expression over other
        metrics), or PATTERN (detects a trigger→outcome pattern within a window). To
        create a threshold on top of an existing metric, use `POST
        /metric/definitions/{idOrSlug}/thresholds` instead.

        Args:
          calculation_type: Metric detecting temporal patterns: a trigger condition followed by an outcome
              within a window.

          name: Name of the metric

          operation: Pattern operation. PATTERN_EXISTS produces a BOOLEAN; PATTERN_COUNT produces a
              NUMERIC count; OUTCOME_AGGREGATE aggregates a numeric outcome.

          outcome: Outcome condition evaluated within the window relative to the trigger.

          analysis_package_id: ID of the analysis package to add this metric to. Optional: when omitted, the
              metric is added to a default "Custom Metrics" package for your project (created
              automatically the first time).

          metric_id: Alias of `slug` accepted for backwards compatibility. Use `slug` for new
              integrations.

          slug: Stable slug for the metric. Auto-generated from name if omitted.

          trigger: Single trigger condition. Use either trigger or triggers + triggerCombinator.

          trigger_combinator: How to combine multiple triggers. Required when triggers has more than 1 entry.

          triggers: Multiple trigger conditions. Use with triggerCombinator.

          window_mode: Unit for trigger/outcome window values (default: seconds)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create_definition(
        self,
        *,
        calculation_type: Literal["HTTP_REQUEST"],
        http_request: metric_create_definition_params.HTTPRequestMetricInputHTTPRequest,
        name: str,
        analysis_package_id: str | Omit = omit,
        boolean_false_label: str | Omit = omit,
        boolean_true_label: str | Omit = omit,
        grades_short_calls: bool | Omit = omit,
        metric_id: str | Omit = omit,
        slug: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        """Create a new metric definition.

        The `calculationType` field selects the variant:
        LLM_JUDGE (LLM-evaluated), FORMULA (computed from a math expression over other
        metrics), or PATTERN (detects a trigger→outcome pattern within a window). To
        create a threshold on top of an existing metric, use `POST
        /metric/definitions/{idOrSlug}/thresholds` instead.

        Args:
          calculation_type: BOOLEAN metric answered by your own endpoint. Roark sends a request about each
              call, live or simulated, and your endpoint answers {"passed": true | false,
              "reason": "..."}.

          http_request: The request to send. With no body, Roark POSTs the default payload: { version,
              requestId, metric, call, simulation }.

          name: Name of the metric

          analysis_package_id: ID of the analysis package to add this metric to. Optional: when omitted, the
              metric is added to a default "Custom Metrics" package for your project (created
              automatically the first time).

          boolean_false_label: What a failed check is called (default: Fail)

          boolean_true_label: What a passed check is called (default: Pass)

          grades_short_calls: Score this metric on a simulated call with fewer than 4 transcript lines or
              where your agent never spoke (custom metrics only, not ones that judge the
              audio). Such calls skip every other metric. Default false.

          metric_id: Alias of `slug` accepted for backwards compatibility. Use `slug` for new
              integrations.

          slug: Stable slug for the metric. Auto-generated from name if omitted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["calculation_type", "name", "output_type"],
        ["calculation_type", "formula", "name", "output_type", "sources"],
        ["calculation_type", "name", "operation", "outcome"],
        ["calculation_type", "http_request", "name"],
    )
    async def create_definition(
        self,
        *,
        calculation_type: Literal["LLM_JUDGE", "FORMULA", "PATTERN", "HTTP_REQUEST"],
        name: str,
        output_type: Literal["COUNT", "NUMERIC", "BOOLEAN", "SCALE", "TEXT", "CLASSIFICATION", "OFFSET"] | Omit = omit,
        analysis_package_id: str | Omit = omit,
        applicability_condition: Optional[str] | Omit = omit,
        boolean_false_label: str | Omit = omit,
        boolean_true_label: str | Omit = omit,
        classification_options: Iterable[metric_create_definition_params.PromptMetricInputClassificationOption]
        | Omit = omit,
        grades_short_calls: bool | Omit = omit,
        llm_prompt: str | Omit = omit,
        max_classifications: int | Omit = omit,
        metric_id: str | Omit = omit,
        participant_role: Literal["AGENT", "CUSTOMER", "SIMULATED_CUSTOMER", "BACKGROUND_SPEAKER"] | Omit = omit,
        scale_labels: Iterable[metric_create_definition_params.PromptMetricInputScaleLabel] | Omit = omit,
        scale_max: int | Omit = omit,
        scale_min: int | Omit = omit,
        scope: Literal["GLOBAL", "PER_PARTICIPANT"] | Omit = omit,
        slug: str | Omit = omit,
        supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] | Omit = omit,
        formula: str | Omit = omit,
        sources: Iterable[metric_create_definition_params.FormulaMetricInputSource] | Omit = omit,
        operation: Literal["PATTERN_EXISTS", "PATTERN_COUNT", "OUTCOME_AGGREGATE"] | Omit = omit,
        outcome: metric_create_definition_params.PatternMetricInputOutcome | Omit = omit,
        trigger: metric_create_definition_params.PatternMetricInputTrigger | Omit = omit,
        trigger_combinator: Literal["AND", "OR"] | Omit = omit,
        triggers: Iterable[metric_create_definition_params.PatternMetricInputTrigger] | Omit = omit,
        window_mode: Literal["seconds", "segments"] | Omit = omit,
        http_request: metric_create_definition_params.HTTPRequestMetricInputHTTPRequest | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreateDefinitionResponse:
        return await self._post(
            "/v1/metric/definitions",
            body=await async_maybe_transform(
                {
                    "calculation_type": calculation_type,
                    "name": name,
                    "output_type": output_type,
                    "analysis_package_id": analysis_package_id,
                    "applicability_condition": applicability_condition,
                    "boolean_false_label": boolean_false_label,
                    "boolean_true_label": boolean_true_label,
                    "classification_options": classification_options,
                    "grades_short_calls": grades_short_calls,
                    "llm_prompt": llm_prompt,
                    "max_classifications": max_classifications,
                    "metric_id": metric_id,
                    "participant_role": participant_role,
                    "scale_labels": scale_labels,
                    "scale_max": scale_max,
                    "scale_min": scale_min,
                    "scope": scope,
                    "slug": slug,
                    "supported_contexts": supported_contexts,
                    "formula": formula,
                    "sources": sources,
                    "operation": operation,
                    "outcome": outcome,
                    "trigger": trigger,
                    "trigger_combinator": trigger_combinator,
                    "triggers": triggers,
                    "window_mode": window_mode,
                    "http_request": http_request,
                },
                metric_create_definition_params.MetricCreateDefinitionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricCreateDefinitionResponse,
        )

    async def create_pronunciation_list(
        self,
        *,
        language: str,
        name: str,
        description: Optional[str] | Omit = omit,
        entries: Iterable[metric_create_pronunciation_list_params.Entry] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricCreatePronunciationListResponse:
        """
        Creates a pronunciation list for your organization, optionally with its words.
        Every project in the organization can use it. Point a pronunciation metric at it
        with `settings.pronunciation` on a metric policy or run plan metric. An entry
        can list several accepted pronunciations in `pronunciations`, each `{ "ipa":
        "..." }`, and the agent passes if it matches any of them. An entry sent without
        `pronunciations` (or with an empty array) keeps the pronunciations its word
        already has in the list, or gets one suggested for the list language; the
        response shows what was filled in, so check it and send your own
        `pronunciations` where it is wrong. A word is only scored once it has a
        pronunciation.

        Args:
          language: BCP 47 language tag, such as en-US, en-GB or hi-IN. Fixed once the list exists:
              make a separate list per language or accent.

          name: Name, unique in the organization

          description: Optional note on what the list covers

          entries: The words and phrases to score, at most 500, in the order to show them. Each can
              be listed once (case does not matter).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/metric/pronunciation-lists",
            body=await async_maybe_transform(
                {
                    "language": language,
                    "name": name,
                    "description": description,
                    "entries": entries,
                },
                metric_create_pronunciation_list_params.MetricCreatePronunciationListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricCreatePronunciationListResponse,
        )

    async def delete_pronunciation_list(
        self,
        list_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricDeletePronunciationListResponse:
        """Deletes a list and its words.

        Refused with 409 `resource_in_use`, naming them,
        while a metric policy, run plan or customer flow still scores a pronunciation
        metric against it: point those at another list first. Roark's SYSTEM lists can't
        be changed (403). A list managed by config as code (`configManaged: true`)
        returns 409: change it in the config file that declares it.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not list_id:
            raise ValueError(f"Expected a non-empty value for `list_id` but received {list_id!r}")
        return await self._delete(
            f"/v1/metric/pronunciation-lists/{list_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricDeletePronunciationListResponse,
        )

    async def get_pronunciation_list(
        self,
        list_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetPronunciationListResponse:
        """
        Returns one pronunciation list with its words and their accepted pronunciations
        in IPA.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not list_id:
            raise ValueError(f"Expected a non-empty value for `list_id` but received {list_id!r}")
        return await self._get(
            f"/v1/metric/pronunciation-lists/{list_id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricGetPronunciationListResponse,
        )

    async def list_definitions(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricListDefinitionsResponse:
        """
        Fetch metric definitions available in the project, including both
        system-generated and custom metrics. Results are ordered by immutable definition
        ID; pass `nextCursor` to retrieve the following page.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/metric/definitions",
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
                    metric_list_definitions_params.MetricListDefinitionsParams,
                ),
            ),
            cast_to=MetricListDefinitionsResponse,
        )

    async def list_pronunciation_lists(
        self,
        *,
        after: str | Omit = omit,
        language: str | Omit = omit,
        limit: int | Omit = omit,
        search_text: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricListPronunciationListsResponse:
        """
        Returns a page of the pronunciation lists this project can use, newest first:
        your organization's own (CUSTOM) and the ones Roark provides (SYSTEM). Words are
        left out; get a list by id for them.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/metric/pronunciation-lists",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "language": language,
                        "limit": limit,
                        "search_text": search_text,
                    },
                    metric_list_pronunciation_lists_params.MetricListPronunciationListsParams,
                ),
            ),
            cast_to=MetricListPronunciationListsResponse,
        )

    async def replace_pronunciation_list_entries(
        self,
        list_id: str,
        *,
        entries: Iterable[metric_replace_pronunciation_list_entries_params.Entry],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricReplacePronunciationListEntriesResponse:
        """
        Replaces every word in the list with the ones sent, in one step: send the whole
        list, not a change. An empty array clears it. Lists belong to the organization,
        so this changes scoring for every project that uses the list. An entry can list
        several accepted pronunciations in `pronunciations`, each `{ "ipa": "..." }`,
        and the agent passes if it matches any of them. An entry sent without
        `pronunciations` (or with an empty array) keeps the pronunciations its word
        already has in the list, or gets one suggested for the list language; the
        response shows what was filled in, so check it and send your own
        `pronunciations` where it is wrong. A word is only scored once it has a
        pronunciation. Roark's SYSTEM lists can't be changed (403). A list managed by
        config as code (`configManaged: true`) returns 409: change it in the config file
        that declares it.

        Args:
          entries: The words and phrases to score, at most 500, in the order to show them. Each can
              be listed once (case does not matter).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not list_id:
            raise ValueError(f"Expected a non-empty value for `list_id` but received {list_id!r}")
        return await self._put(
            f"/v1/metric/pronunciation-lists/{list_id}/entries",
            body=await async_maybe_transform(
                {"entries": entries},
                metric_replace_pronunciation_list_entries_params.MetricReplacePronunciationListEntriesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricReplacePronunciationListEntriesResponse,
        )

    async def update_definition(
        self,
        id_or_slug: str,
        *,
        analysis_package_id: object | Omit = omit,
        applicability_condition: Optional[str] | Omit = omit,
        boolean_false_label: str | Omit = omit,
        boolean_true_label: str | Omit = omit,
        calc_type: object | Omit = omit,
        change_reason: str | Omit = omit,
        classification_options: Iterable[metric_update_definition_params.ClassificationOption] | Omit = omit,
        formula: str | Omit = omit,
        grades_short_calls: bool | Omit = omit,
        http_request: metric_update_definition_params.HTTPRequest | Omit = omit,
        llm_prompt: str | Omit = omit,
        max_classifications: int | Omit = omit,
        metric_id: object | Omit = omit,
        name: str | Omit = omit,
        opens_issues: bool | Omit = omit,
        operator: Literal[
            "GREATER_THAN", "GREATER_THAN_OR_EQUALS", "LESS_THAN", "LESS_THAN_OR_EQUALS", "EQUALS", "NOT_EQUALS"
        ]
        | Omit = omit,
        organization_id: object | Omit = omit,
        output_type: object | Omit = omit,
        participant_role: object | Omit = omit,
        project_id: object | Omit = omit,
        scale_labels: Iterable[metric_update_definition_params.ScaleLabel] | Omit = omit,
        scale_max: int | Omit = omit,
        scale_min: int | Omit = omit,
        scope: object | Omit = omit,
        slug: object | Omit = omit,
        source: object | Omit = omit,
        sources: Iterable[metric_update_definition_params.Source] | Omit = omit,
        supported_contexts: List[Literal["CALL", "SEGMENT", "TURN"]] | Omit = omit,
        supports_multiple_variants: object | Omit = omit,
        threshold_value: str | Omit = omit,
        tool_definition_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricUpdateDefinitionResponse:
        """
        Update the editable subset of a custom metric definition, addressed by its UUID
        or its stable `slug`. Only the supplied fields are changed; omitted fields are
        left unchanged. Every update creates a new immutable version; the response
        carries the advanced `versionId`. Immutable fields (scope, outputType, calcType,
        …) are rejected, and which fields are editable depends on the metric (e.g.
        derived metrics only allow `name`). A threshold also takes a new `operator` and
        `thresholdValue`: the threshold keeps its id, and everything that uses it grades
        against the new limit from then on. Roark's own metrics are rejected here: this
        endpoint edits the shared definition, which every workspace sees. To change one
        for your workspace alone, edit its variant with PUT
        /v1/metric/definitions/{idOrSlug}/variants/{variantId}, which forks it for you
        and leaves every other workspace on the original. `opensIssues` is the
        exception: whether a live call that fails a threshold opens issues is a setting
        of your project, not of the definition, so it takes no new version and Roark’s
        own thresholds accept it.

        Args:
          applicability_condition: When this metric applies, in plain words (for example "the caller asks to stop
              being contacted"). BOOLEAN LLM metrics only. On a conversation that does not
              meet it, the metric records `captureStatus: NOT_APPLICABLE` instead of a
              verdict, and checks on it count only the conversations it applies to. Null or
              empty: it applies to every conversation. Send null or an empty string to remove
              it.

          boolean_false_label: New label for the false case (BOOLEAN output only)

          boolean_true_label: New label for the true case (BOOLEAN output only)

          change_reason: Optional free-text audit note recorded on the new version.

          classification_options: Replacement set of classification options (CLASSIFICATION output only)

          formula: New formula expression (FORMULA only). Pass `sources` alongside if the
              referenced metrics change.

          grades_short_calls: Score this metric on a simulated call with fewer than 4 transcript lines or
              where your agent never spoke (custom metrics only, not ones that judge the
              audio). Such calls skip every other metric. Default false.

          http_request: Replacement request (HTTP_REQUEST only). Send the whole request; omitted headers
              are removed.

          llm_prompt: New LLM prompt (only for LLM_JUDGE metrics whose prompt is editable). A custom
              metric prompt must include a transcript variable such as `{{transcript}}` and
              `{{world_context}}`, which gives the judge the current date and time when it
              grades.

          max_classifications: New maximum number of classifications (CLASSIFICATION output only)

          name: New name (only for metrics whose name is editable)

          opens_issues: Whether a live call that fails this threshold opens or joins an issue in this
              project even when no alert watches it (THRESHOLD only). Applies to this project
              alone, so Roark’s own thresholds take it too. Omit to leave it unchanged.

          operator: New comparison (THRESHOLD only). Changes the threshold everywhere it is used:
              every collector, run plan, flow and alert on it grades against the new rule from
              now on. Values already recorded stay as they are. A threshold name that was
              generated from its rule is rewritten; a name you gave it is kept. Refused with
              403 for a Roark threshold or one managed in config as code, and 409 when another
              threshold in the project already has the new rule.

          scale_labels: Replacement set of scale-range labels (SCALE output only)

          scale_max: New scale maximum (SCALE output only)

          scale_min: New scale minimum (SCALE output only)

          sources: Replacement formula sources, required when `formula` changes the referenced
              metrics (FORMULA only).

          supported_contexts: Replacement set of supported contexts. Omit to leave unchanged. Scope and
              participantRole cannot change after create, so moving to SEGMENT or TURN grading
              only works on a PER_PARTICIPANT metric (see create).

          threshold_value: New limit (THRESHOLD only), in the source metric's storage unit, as in
              `threshold.thresholdValue`. Omit `operator` to keep the current comparison.

          tool_definition_ids: Replacement set of scoped tool-definition ids (only for metrics whose tool
              scoping is editable)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id_or_slug:
            raise ValueError(f"Expected a non-empty value for `id_or_slug` but received {id_or_slug!r}")
        return await self._put(
            f"/v1/metric/definitions/{id_or_slug}",
            body=await async_maybe_transform(
                {
                    "analysis_package_id": analysis_package_id,
                    "applicability_condition": applicability_condition,
                    "boolean_false_label": boolean_false_label,
                    "boolean_true_label": boolean_true_label,
                    "calc_type": calc_type,
                    "change_reason": change_reason,
                    "classification_options": classification_options,
                    "formula": formula,
                    "grades_short_calls": grades_short_calls,
                    "http_request": http_request,
                    "llm_prompt": llm_prompt,
                    "max_classifications": max_classifications,
                    "metric_id": metric_id,
                    "name": name,
                    "opens_issues": opens_issues,
                    "operator": operator,
                    "organization_id": organization_id,
                    "output_type": output_type,
                    "participant_role": participant_role,
                    "project_id": project_id,
                    "scale_labels": scale_labels,
                    "scale_max": scale_max,
                    "scale_min": scale_min,
                    "scope": scope,
                    "slug": slug,
                    "source": source,
                    "sources": sources,
                    "supported_contexts": supported_contexts,
                    "supports_multiple_variants": supports_multiple_variants,
                    "threshold_value": threshold_value,
                    "tool_definition_ids": tool_definition_ids,
                },
                metric_update_definition_params.MetricUpdateDefinitionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricUpdateDefinitionResponse,
        )

    async def update_pronunciation_list(
        self,
        list_id: str,
        *,
        description: Optional[str] | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricUpdatePronunciationListResponse:
        """Renames a list or changes its description.

        Omitted fields stay as they are. The
        language can't change: make a new list for another language. Words are replaced
        with PUT /v1/metric/pronunciation-lists/{listId}/entries. A name another list in
        the organization has is a 409. Roark's SYSTEM lists can't be changed (403). A
        list managed by config as code (`configManaged: true`) returns 409: change it in
        the config file that declares it.

        Args:
          description: New description. Omit to keep it, or send null to clear it.

          name: New name. Omit to keep it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not list_id:
            raise ValueError(f"Expected a non-empty value for `list_id` but received {list_id!r}")
        return await self._put(
            f"/v1/metric/pronunciation-lists/{list_id}",
            body=await async_maybe_transform(
                {
                    "description": description,
                    "name": name,
                },
                metric_update_pronunciation_list_params.MetricUpdatePronunciationListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricUpdatePronunciationListResponse,
        )


class MetricResourceWithRawResponse:
    def __init__(self, metric: MetricResource) -> None:
        self._metric = metric

        self.create_definition = to_raw_response_wrapper(
            metric.create_definition,
        )
        self.create_pronunciation_list = to_raw_response_wrapper(
            metric.create_pronunciation_list,
        )
        self.delete_pronunciation_list = to_raw_response_wrapper(
            metric.delete_pronunciation_list,
        )
        self.get_pronunciation_list = to_raw_response_wrapper(
            metric.get_pronunciation_list,
        )
        self.list_definitions = to_raw_response_wrapper(
            metric.list_definitions,
        )
        self.list_pronunciation_lists = to_raw_response_wrapper(
            metric.list_pronunciation_lists,
        )
        self.replace_pronunciation_list_entries = to_raw_response_wrapper(
            metric.replace_pronunciation_list_entries,
        )
        self.update_definition = to_raw_response_wrapper(
            metric.update_definition,
        )
        self.update_pronunciation_list = to_raw_response_wrapper(
            metric.update_pronunciation_list,
        )


class AsyncMetricResourceWithRawResponse:
    def __init__(self, metric: AsyncMetricResource) -> None:
        self._metric = metric

        self.create_definition = async_to_raw_response_wrapper(
            metric.create_definition,
        )
        self.create_pronunciation_list = async_to_raw_response_wrapper(
            metric.create_pronunciation_list,
        )
        self.delete_pronunciation_list = async_to_raw_response_wrapper(
            metric.delete_pronunciation_list,
        )
        self.get_pronunciation_list = async_to_raw_response_wrapper(
            metric.get_pronunciation_list,
        )
        self.list_definitions = async_to_raw_response_wrapper(
            metric.list_definitions,
        )
        self.list_pronunciation_lists = async_to_raw_response_wrapper(
            metric.list_pronunciation_lists,
        )
        self.replace_pronunciation_list_entries = async_to_raw_response_wrapper(
            metric.replace_pronunciation_list_entries,
        )
        self.update_definition = async_to_raw_response_wrapper(
            metric.update_definition,
        )
        self.update_pronunciation_list = async_to_raw_response_wrapper(
            metric.update_pronunciation_list,
        )


class MetricResourceWithStreamingResponse:
    def __init__(self, metric: MetricResource) -> None:
        self._metric = metric

        self.create_definition = to_streamed_response_wrapper(
            metric.create_definition,
        )
        self.create_pronunciation_list = to_streamed_response_wrapper(
            metric.create_pronunciation_list,
        )
        self.delete_pronunciation_list = to_streamed_response_wrapper(
            metric.delete_pronunciation_list,
        )
        self.get_pronunciation_list = to_streamed_response_wrapper(
            metric.get_pronunciation_list,
        )
        self.list_definitions = to_streamed_response_wrapper(
            metric.list_definitions,
        )
        self.list_pronunciation_lists = to_streamed_response_wrapper(
            metric.list_pronunciation_lists,
        )
        self.replace_pronunciation_list_entries = to_streamed_response_wrapper(
            metric.replace_pronunciation_list_entries,
        )
        self.update_definition = to_streamed_response_wrapper(
            metric.update_definition,
        )
        self.update_pronunciation_list = to_streamed_response_wrapper(
            metric.update_pronunciation_list,
        )


class AsyncMetricResourceWithStreamingResponse:
    def __init__(self, metric: AsyncMetricResource) -> None:
        self._metric = metric

        self.create_definition = async_to_streamed_response_wrapper(
            metric.create_definition,
        )
        self.create_pronunciation_list = async_to_streamed_response_wrapper(
            metric.create_pronunciation_list,
        )
        self.delete_pronunciation_list = async_to_streamed_response_wrapper(
            metric.delete_pronunciation_list,
        )
        self.get_pronunciation_list = async_to_streamed_response_wrapper(
            metric.get_pronunciation_list,
        )
        self.list_definitions = async_to_streamed_response_wrapper(
            metric.list_definitions,
        )
        self.list_pronunciation_lists = async_to_streamed_response_wrapper(
            metric.list_pronunciation_lists,
        )
        self.replace_pronunciation_list_entries = async_to_streamed_response_wrapper(
            metric.replace_pronunciation_list_entries,
        )
        self.update_definition = async_to_streamed_response_wrapper(
            metric.update_definition,
        )
        self.update_pronunciation_list = async_to_streamed_response_wrapper(
            metric.update_pronunciation_list,
        )

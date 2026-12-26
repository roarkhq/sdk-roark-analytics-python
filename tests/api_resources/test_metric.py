# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    MetricListDefinitionsResponse,
    MetricCreateDefinitionResponse,
    MetricUpdateDefinitionResponse,
    MetricGetPronunciationListResponse,
    MetricListPronunciationListsResponse,
    MetricCreatePronunciationListResponse,
    MetricDeletePronunciationListResponse,
    MetricUpdatePronunciationListResponse,
    MetricReplacePronunciationListEntriesResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMetric:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create_definition_overload_1(self, client: Roark) -> None:
        metric = client.metric.create_definition(
            calculation_type="LLM_JUDGE",
            name="Customer Satisfaction",
            output_type="BOOLEAN",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_method_create_definition_with_all_params_overload_1(self, client: Roark) -> None:
        metric = client.metric.create_definition(
            calculation_type="LLM_JUDGE",
            name="Customer Satisfaction",
            output_type="BOOLEAN",
            analysis_package_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            applicability_condition="applicabilityCondition",
            boolean_false_label="booleanFalseLabel",
            boolean_true_label="booleanTrueLabel",
            classification_options=[{"description": "description", "display_order": 0, "label": "label"}],
            grades_short_calls=True,
            llm_prompt="Evaluate whether the customer expressed satisfaction with the service provided.\n\n{{transcript}}\n\nContext: {{world_context}}",
            max_classifications=1,
            metric_id="customer_satisfaction",
            participant_role="AGENT",
            scale_labels=[
                {
                    "display_order": 0,
                    "label": "label",
                    "range_max": 0,
                    "range_min": 0,
                    "color_hex": "colorHex",
                    "description": "description",
                }
            ],
            scale_max=0,
            scale_min=0,
            scope="GLOBAL",
            slug="customer_satisfaction",
            supported_contexts=["CALL", "TURN"],
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_create_definition_overload_1(self, client: Roark) -> None:
        response = client.metric.with_raw_response.create_definition(
            calculation_type="LLM_JUDGE",
            name="Customer Satisfaction",
            output_type="BOOLEAN",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_create_definition_overload_1(self, client: Roark) -> None:
        with client.metric.with_streaming_response.create_definition(
            calculation_type="LLM_JUDGE",
            name="Customer Satisfaction",
            output_type="BOOLEAN",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_definition_overload_2(self, client: Roark) -> None:
        metric = client.metric.create_definition(
            calculation_type="FORMULA",
            formula="{{id:00000000-0000-0000-0000-000000000001}} / {{id:00000000-0000-0000-0000-000000000002}}",
            name="Customer Satisfaction",
            output_type="NUMERIC",
            sources=[
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
            ],
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_method_create_definition_with_all_params_overload_2(self, client: Roark) -> None:
        metric = client.metric.create_definition(
            calculation_type="FORMULA",
            formula="{{id:00000000-0000-0000-0000-000000000001}} / {{id:00000000-0000-0000-0000-000000000002}}",
            name="Customer Satisfaction",
            output_type="NUMERIC",
            sources=[
                {
                    "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                },
                {
                    "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                },
            ],
            analysis_package_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            metric_id="customer_satisfaction",
            slug="customer_satisfaction",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_create_definition_overload_2(self, client: Roark) -> None:
        response = client.metric.with_raw_response.create_definition(
            calculation_type="FORMULA",
            formula="{{id:00000000-0000-0000-0000-000000000001}} / {{id:00000000-0000-0000-0000-000000000002}}",
            name="Customer Satisfaction",
            output_type="NUMERIC",
            sources=[
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_create_definition_overload_2(self, client: Roark) -> None:
        with client.metric.with_streaming_response.create_definition(
            calculation_type="FORMULA",
            formula="{{id:00000000-0000-0000-0000-000000000001}} / {{id:00000000-0000-0000-0000-000000000002}}",
            name="Customer Satisfaction",
            output_type="NUMERIC",
            sources=[
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_definition_overload_3(self, client: Roark) -> None:
        metric = client.metric.create_definition(
            calculation_type="PATTERN",
            name="Customer Satisfaction",
            operation="PATTERN_EXISTS",
            outcome={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "window_after": 0,
            },
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_method_create_definition_with_all_params_overload_3(self, client: Roark) -> None:
        metric = client.metric.create_definition(
            calculation_type="PATTERN",
            name="Customer Satisfaction",
            operation="PATTERN_EXISTS",
            outcome={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "window_after": 0,
                "source_participant_role": "AGENT",
                "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "window_before": 0,
            },
            analysis_package_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            metric_id="customer_satisfaction",
            slug="customer_satisfaction",
            trigger={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "source_participant_role": "AGENT",
                "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            },
            trigger_combinator="AND",
            triggers=[
                {
                    "operator": "GREATER_THAN",
                    "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "threshold_value": "x",
                    "source_participant_role": "AGENT",
                    "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                }
            ],
            window_mode="seconds",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_create_definition_overload_3(self, client: Roark) -> None:
        response = client.metric.with_raw_response.create_definition(
            calculation_type="PATTERN",
            name="Customer Satisfaction",
            operation="PATTERN_EXISTS",
            outcome={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "window_after": 0,
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_create_definition_overload_3(self, client: Roark) -> None:
        with client.metric.with_streaming_response.create_definition(
            calculation_type="PATTERN",
            name="Customer Satisfaction",
            operation="PATTERN_EXISTS",
            outcome={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "window_after": 0,
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_definition_overload_4(self, client: Roark) -> None:
        metric = client.metric.create_definition(
            calculation_type="HTTP_REQUEST",
            http_request={"url": "https://api.example.com/roark/checks/pin-changed"},
            name="Customer Satisfaction",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_method_create_definition_with_all_params_overload_4(self, client: Roark) -> None:
        metric = client.metric.create_definition(
            calculation_type="HTTP_REQUEST",
            http_request={
                "url": "https://api.example.com/roark/checks/pin-changed",
                "body": "x",
                "headers": {"authorization": "Bearer sk_live_..."},
                "max_attempts": 1,
                "method": "GET",
                "timeout_ms": 60000,
            },
            name="Customer Satisfaction",
            analysis_package_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            boolean_false_label="booleanFalseLabel",
            boolean_true_label="booleanTrueLabel",
            grades_short_calls=True,
            metric_id="customer_satisfaction",
            slug="customer_satisfaction",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_create_definition_overload_4(self, client: Roark) -> None:
        response = client.metric.with_raw_response.create_definition(
            calculation_type="HTTP_REQUEST",
            http_request={"url": "https://api.example.com/roark/checks/pin-changed"},
            name="Customer Satisfaction",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_create_definition_overload_4(self, client: Roark) -> None:
        with client.metric.with_streaming_response.create_definition(
            calculation_type="HTTP_REQUEST",
            http_request={"url": "https://api.example.com/roark/checks/pin-changed"},
            name="Customer Satisfaction",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_pronunciation_list(self, client: Roark) -> None:
        metric = client.metric.create_pronunciation_list(
            language="en-US",
            name="Brand names",
        )
        assert_matches_type(MetricCreatePronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_method_create_pronunciation_list_with_all_params(self, client: Roark) -> None:
        metric = client.metric.create_pronunciation_list(
            language="en-US",
            name="Brand names",
            description="x",
            entries=[{"word": "Roark", "pronunciations": [{"ipa": "ɹɔːɹk"}]}],
        )
        assert_matches_type(MetricCreatePronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_create_pronunciation_list(self, client: Roark) -> None:
        response = client.metric.with_raw_response.create_pronunciation_list(
            language="en-US",
            name="Brand names",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricCreatePronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_create_pronunciation_list(self, client: Roark) -> None:
        with client.metric.with_streaming_response.create_pronunciation_list(
            language="en-US",
            name="Brand names",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricCreatePronunciationListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete_pronunciation_list(self, client: Roark) -> None:
        metric = client.metric.delete_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(MetricDeletePronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_delete_pronunciation_list(self, client: Roark) -> None:
        response = client.metric.with_raw_response.delete_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricDeletePronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_delete_pronunciation_list(self, client: Roark) -> None:
        with client.metric.with_streaming_response.delete_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricDeletePronunciationListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_pronunciation_list(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `list_id` but received ''"):
            client.metric.with_raw_response.delete_pronunciation_list(
                "",
            )

    @parametrize
    def test_method_get_pronunciation_list(self, client: Roark) -> None:
        metric = client.metric.get_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(MetricGetPronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_get_pronunciation_list(self, client: Roark) -> None:
        response = client.metric.with_raw_response.get_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricGetPronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_get_pronunciation_list(self, client: Roark) -> None:
        with client.metric.with_streaming_response.get_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricGetPronunciationListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_pronunciation_list(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `list_id` but received ''"):
            client.metric.with_raw_response.get_pronunciation_list(
                "",
            )

    @parametrize
    def test_method_list_definitions(self, client: Roark) -> None:
        metric = client.metric.list_definitions()
        assert_matches_type(MetricListDefinitionsResponse, metric, path=["response"])

    @parametrize
    def test_method_list_definitions_with_all_params(self, client: Roark) -> None:
        metric = client.metric.list_definitions(
            after="after",
            limit=1,
        )
        assert_matches_type(MetricListDefinitionsResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_list_definitions(self, client: Roark) -> None:
        response = client.metric.with_raw_response.list_definitions()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricListDefinitionsResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_list_definitions(self, client: Roark) -> None:
        with client.metric.with_streaming_response.list_definitions() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricListDefinitionsResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list_pronunciation_lists(self, client: Roark) -> None:
        metric = client.metric.list_pronunciation_lists()
        assert_matches_type(MetricListPronunciationListsResponse, metric, path=["response"])

    @parametrize
    def test_method_list_pronunciation_lists_with_all_params(self, client: Roark) -> None:
        metric = client.metric.list_pronunciation_lists(
            after="after",
            language="xx",
            limit=1,
            search_text="x",
        )
        assert_matches_type(MetricListPronunciationListsResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_list_pronunciation_lists(self, client: Roark) -> None:
        response = client.metric.with_raw_response.list_pronunciation_lists()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricListPronunciationListsResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_list_pronunciation_lists(self, client: Roark) -> None:
        with client.metric.with_streaming_response.list_pronunciation_lists() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricListPronunciationListsResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_replace_pronunciation_list_entries(self, client: Roark) -> None:
        metric = client.metric.replace_pronunciation_list_entries(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            entries=[{"word": "Roark"}],
        )
        assert_matches_type(MetricReplacePronunciationListEntriesResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_replace_pronunciation_list_entries(self, client: Roark) -> None:
        response = client.metric.with_raw_response.replace_pronunciation_list_entries(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            entries=[{"word": "Roark"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricReplacePronunciationListEntriesResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_replace_pronunciation_list_entries(self, client: Roark) -> None:
        with client.metric.with_streaming_response.replace_pronunciation_list_entries(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            entries=[{"word": "Roark"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricReplacePronunciationListEntriesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_replace_pronunciation_list_entries(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `list_id` but received ''"):
            client.metric.with_raw_response.replace_pronunciation_list_entries(
                list_id="",
                entries=[{"word": "Roark"}],
            )

    @parametrize
    def test_method_update_definition(self, client: Roark) -> None:
        metric = client.metric.update_definition(
            id_or_slug="idOrSlug",
        )
        assert_matches_type(MetricUpdateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_method_update_definition_with_all_params(self, client: Roark) -> None:
        metric = client.metric.update_definition(
            id_or_slug="idOrSlug",
            analysis_package_id="analysisPackageId",
            applicability_condition="applicabilityCondition",
            boolean_false_label="booleanFalseLabel",
            boolean_true_label="booleanTrueLabel",
            calc_type="calcType",
            change_reason="changeReason",
            classification_options=[{"description": "description", "display_order": 0, "label": "label"}],
            formula="x",
            grades_short_calls=True,
            http_request={
                "url": "https://api.example.com/roark/checks/pin-changed",
                "body": "x",
                "headers": {"authorization": "Bearer sk_live_..."},
                "max_attempts": 1,
                "method": "GET",
                "timeout_ms": 60000,
            },
            llm_prompt="llmPrompt",
            max_classifications=1,
            metric_id="metricId",
            name="x",
            opens_issues=False,
            operator="LESS_THAN_OR_EQUALS",
            organization_id="organizationId",
            output_type="outputType",
            participant_role="participantRole",
            project_id="projectId",
            scale_labels=[
                {
                    "display_order": 0,
                    "label": "label",
                    "range_max": 0,
                    "range_min": 0,
                    "color_hex": "colorHex",
                    "description": "description",
                }
            ],
            scale_max=0,
            scale_min=0,
            scope="scope",
            slug="slug",
            source="source",
            sources=[
                {
                    "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                }
            ],
            supported_contexts=["CALL"],
            supports_multiple_variants="supportsMultipleVariants",
            threshold_value="8000",
            tool_definition_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        )
        assert_matches_type(MetricUpdateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_update_definition(self, client: Roark) -> None:
        response = client.metric.with_raw_response.update_definition(
            id_or_slug="idOrSlug",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricUpdateDefinitionResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_update_definition(self, client: Roark) -> None:
        with client.metric.with_streaming_response.update_definition(
            id_or_slug="idOrSlug",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricUpdateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_definition(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_slug` but received ''"):
            client.metric.with_raw_response.update_definition(
                id_or_slug="",
            )

    @parametrize
    def test_method_update_pronunciation_list(self, client: Roark) -> None:
        metric = client.metric.update_pronunciation_list(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(MetricUpdatePronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_method_update_pronunciation_list_with_all_params(self, client: Roark) -> None:
        metric = client.metric.update_pronunciation_list(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            description="x",
            name="x",
        )
        assert_matches_type(MetricUpdatePronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_update_pronunciation_list(self, client: Roark) -> None:
        response = client.metric.with_raw_response.update_pronunciation_list(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricUpdatePronunciationListResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_update_pronunciation_list(self, client: Roark) -> None:
        with client.metric.with_streaming_response.update_pronunciation_list(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricUpdatePronunciationListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_pronunciation_list(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `list_id` but received ''"):
            client.metric.with_raw_response.update_pronunciation_list(
                list_id="",
            )


class TestAsyncMetric:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create_definition_overload_1(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_definition(
            calculation_type="LLM_JUDGE",
            name="Customer Satisfaction",
            output_type="BOOLEAN",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_method_create_definition_with_all_params_overload_1(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_definition(
            calculation_type="LLM_JUDGE",
            name="Customer Satisfaction",
            output_type="BOOLEAN",
            analysis_package_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            applicability_condition="applicabilityCondition",
            boolean_false_label="booleanFalseLabel",
            boolean_true_label="booleanTrueLabel",
            classification_options=[{"description": "description", "display_order": 0, "label": "label"}],
            grades_short_calls=True,
            llm_prompt="Evaluate whether the customer expressed satisfaction with the service provided.\n\n{{transcript}}\n\nContext: {{world_context}}",
            max_classifications=1,
            metric_id="customer_satisfaction",
            participant_role="AGENT",
            scale_labels=[
                {
                    "display_order": 0,
                    "label": "label",
                    "range_max": 0,
                    "range_min": 0,
                    "color_hex": "colorHex",
                    "description": "description",
                }
            ],
            scale_max=0,
            scale_min=0,
            scope="GLOBAL",
            slug="customer_satisfaction",
            supported_contexts=["CALL", "TURN"],
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_create_definition_overload_1(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.create_definition(
            calculation_type="LLM_JUDGE",
            name="Customer Satisfaction",
            output_type="BOOLEAN",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_create_definition_overload_1(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.create_definition(
            calculation_type="LLM_JUDGE",
            name="Customer Satisfaction",
            output_type="BOOLEAN",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_definition_overload_2(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_definition(
            calculation_type="FORMULA",
            formula="{{id:00000000-0000-0000-0000-000000000001}} / {{id:00000000-0000-0000-0000-000000000002}}",
            name="Customer Satisfaction",
            output_type="NUMERIC",
            sources=[
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
            ],
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_method_create_definition_with_all_params_overload_2(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_definition(
            calculation_type="FORMULA",
            formula="{{id:00000000-0000-0000-0000-000000000001}} / {{id:00000000-0000-0000-0000-000000000002}}",
            name="Customer Satisfaction",
            output_type="NUMERIC",
            sources=[
                {
                    "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                },
                {
                    "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                },
            ],
            analysis_package_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            metric_id="customer_satisfaction",
            slug="customer_satisfaction",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_create_definition_overload_2(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.create_definition(
            calculation_type="FORMULA",
            formula="{{id:00000000-0000-0000-0000-000000000001}} / {{id:00000000-0000-0000-0000-000000000002}}",
            name="Customer Satisfaction",
            output_type="NUMERIC",
            sources=[
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_create_definition_overload_2(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.create_definition(
            calculation_type="FORMULA",
            formula="{{id:00000000-0000-0000-0000-000000000001}} / {{id:00000000-0000-0000-0000-000000000002}}",
            name="Customer Satisfaction",
            output_type="NUMERIC",
            sources=[
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                {"source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_definition_overload_3(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_definition(
            calculation_type="PATTERN",
            name="Customer Satisfaction",
            operation="PATTERN_EXISTS",
            outcome={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "window_after": 0,
            },
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_method_create_definition_with_all_params_overload_3(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_definition(
            calculation_type="PATTERN",
            name="Customer Satisfaction",
            operation="PATTERN_EXISTS",
            outcome={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "window_after": 0,
                "source_participant_role": "AGENT",
                "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "window_before": 0,
            },
            analysis_package_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            metric_id="customer_satisfaction",
            slug="customer_satisfaction",
            trigger={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "source_participant_role": "AGENT",
                "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            },
            trigger_combinator="AND",
            triggers=[
                {
                    "operator": "GREATER_THAN",
                    "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "threshold_value": "x",
                    "source_participant_role": "AGENT",
                    "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                }
            ],
            window_mode="seconds",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_create_definition_overload_3(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.create_definition(
            calculation_type="PATTERN",
            name="Customer Satisfaction",
            operation="PATTERN_EXISTS",
            outcome={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "window_after": 0,
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_create_definition_overload_3(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.create_definition(
            calculation_type="PATTERN",
            name="Customer Satisfaction",
            operation="PATTERN_EXISTS",
            outcome={
                "operator": "GREATER_THAN",
                "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "threshold_value": "x",
                "window_after": 0,
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_definition_overload_4(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_definition(
            calculation_type="HTTP_REQUEST",
            http_request={"url": "https://api.example.com/roark/checks/pin-changed"},
            name="Customer Satisfaction",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_method_create_definition_with_all_params_overload_4(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_definition(
            calculation_type="HTTP_REQUEST",
            http_request={
                "url": "https://api.example.com/roark/checks/pin-changed",
                "body": "x",
                "headers": {"authorization": "Bearer sk_live_..."},
                "max_attempts": 1,
                "method": "GET",
                "timeout_ms": 60000,
            },
            name="Customer Satisfaction",
            analysis_package_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            boolean_false_label="booleanFalseLabel",
            boolean_true_label="booleanTrueLabel",
            grades_short_calls=True,
            metric_id="customer_satisfaction",
            slug="customer_satisfaction",
        )
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_create_definition_overload_4(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.create_definition(
            calculation_type="HTTP_REQUEST",
            http_request={"url": "https://api.example.com/roark/checks/pin-changed"},
            name="Customer Satisfaction",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_create_definition_overload_4(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.create_definition(
            calculation_type="HTTP_REQUEST",
            http_request={"url": "https://api.example.com/roark/checks/pin-changed"},
            name="Customer Satisfaction",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricCreateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_pronunciation_list(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_pronunciation_list(
            language="en-US",
            name="Brand names",
        )
        assert_matches_type(MetricCreatePronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_method_create_pronunciation_list_with_all_params(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.create_pronunciation_list(
            language="en-US",
            name="Brand names",
            description="x",
            entries=[{"word": "Roark", "pronunciations": [{"ipa": "ɹɔːɹk"}]}],
        )
        assert_matches_type(MetricCreatePronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_create_pronunciation_list(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.create_pronunciation_list(
            language="en-US",
            name="Brand names",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricCreatePronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_create_pronunciation_list(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.create_pronunciation_list(
            language="en-US",
            name="Brand names",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricCreatePronunciationListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete_pronunciation_list(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.delete_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(MetricDeletePronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_delete_pronunciation_list(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.delete_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricDeletePronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_delete_pronunciation_list(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.delete_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricDeletePronunciationListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_pronunciation_list(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `list_id` but received ''"):
            await async_client.metric.with_raw_response.delete_pronunciation_list(
                "",
            )

    @parametrize
    async def test_method_get_pronunciation_list(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.get_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(MetricGetPronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_get_pronunciation_list(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.get_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricGetPronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_pronunciation_list(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.get_pronunciation_list(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricGetPronunciationListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_pronunciation_list(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `list_id` but received ''"):
            await async_client.metric.with_raw_response.get_pronunciation_list(
                "",
            )

    @parametrize
    async def test_method_list_definitions(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.list_definitions()
        assert_matches_type(MetricListDefinitionsResponse, metric, path=["response"])

    @parametrize
    async def test_method_list_definitions_with_all_params(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.list_definitions(
            after="after",
            limit=1,
        )
        assert_matches_type(MetricListDefinitionsResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_list_definitions(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.list_definitions()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricListDefinitionsResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_list_definitions(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.list_definitions() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricListDefinitionsResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list_pronunciation_lists(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.list_pronunciation_lists()
        assert_matches_type(MetricListPronunciationListsResponse, metric, path=["response"])

    @parametrize
    async def test_method_list_pronunciation_lists_with_all_params(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.list_pronunciation_lists(
            after="after",
            language="xx",
            limit=1,
            search_text="x",
        )
        assert_matches_type(MetricListPronunciationListsResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_list_pronunciation_lists(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.list_pronunciation_lists()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricListPronunciationListsResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_list_pronunciation_lists(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.list_pronunciation_lists() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricListPronunciationListsResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_replace_pronunciation_list_entries(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.replace_pronunciation_list_entries(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            entries=[{"word": "Roark"}],
        )
        assert_matches_type(MetricReplacePronunciationListEntriesResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_replace_pronunciation_list_entries(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.replace_pronunciation_list_entries(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            entries=[{"word": "Roark"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricReplacePronunciationListEntriesResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_replace_pronunciation_list_entries(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.replace_pronunciation_list_entries(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            entries=[{"word": "Roark"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricReplacePronunciationListEntriesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_replace_pronunciation_list_entries(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `list_id` but received ''"):
            await async_client.metric.with_raw_response.replace_pronunciation_list_entries(
                list_id="",
                entries=[{"word": "Roark"}],
            )

    @parametrize
    async def test_method_update_definition(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.update_definition(
            id_or_slug="idOrSlug",
        )
        assert_matches_type(MetricUpdateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_method_update_definition_with_all_params(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.update_definition(
            id_or_slug="idOrSlug",
            analysis_package_id="analysisPackageId",
            applicability_condition="applicabilityCondition",
            boolean_false_label="booleanFalseLabel",
            boolean_true_label="booleanTrueLabel",
            calc_type="calcType",
            change_reason="changeReason",
            classification_options=[{"description": "description", "display_order": 0, "label": "label"}],
            formula="x",
            grades_short_calls=True,
            http_request={
                "url": "https://api.example.com/roark/checks/pin-changed",
                "body": "x",
                "headers": {"authorization": "Bearer sk_live_..."},
                "max_attempts": 1,
                "method": "GET",
                "timeout_ms": 60000,
            },
            llm_prompt="llmPrompt",
            max_classifications=1,
            metric_id="metricId",
            name="x",
            opens_issues=False,
            operator="LESS_THAN_OR_EQUALS",
            organization_id="organizationId",
            output_type="outputType",
            participant_role="participantRole",
            project_id="projectId",
            scale_labels=[
                {
                    "display_order": 0,
                    "label": "label",
                    "range_max": 0,
                    "range_min": 0,
                    "color_hex": "colorHex",
                    "description": "description",
                }
            ],
            scale_max=0,
            scale_min=0,
            scope="scope",
            slug="slug",
            source="source",
            sources=[
                {
                    "source_metric_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "source_variant_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                }
            ],
            supported_contexts=["CALL"],
            supports_multiple_variants="supportsMultipleVariants",
            threshold_value="8000",
            tool_definition_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        )
        assert_matches_type(MetricUpdateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_update_definition(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.update_definition(
            id_or_slug="idOrSlug",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricUpdateDefinitionResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_update_definition(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.update_definition(
            id_or_slug="idOrSlug",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricUpdateDefinitionResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_definition(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id_or_slug` but received ''"):
            await async_client.metric.with_raw_response.update_definition(
                id_or_slug="",
            )

    @parametrize
    async def test_method_update_pronunciation_list(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.update_pronunciation_list(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(MetricUpdatePronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_method_update_pronunciation_list_with_all_params(self, async_client: AsyncRoark) -> None:
        metric = await async_client.metric.update_pronunciation_list(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            description="x",
            name="x",
        )
        assert_matches_type(MetricUpdatePronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_update_pronunciation_list(self, async_client: AsyncRoark) -> None:
        response = await async_client.metric.with_raw_response.update_pronunciation_list(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricUpdatePronunciationListResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_update_pronunciation_list(self, async_client: AsyncRoark) -> None:
        async with async_client.metric.with_streaming_response.update_pronunciation_list(
            list_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricUpdatePronunciationListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_pronunciation_list(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `list_id` but received ''"):
            await async_client.metric.with_raw_response.update_pronunciation_list(
                list_id="",
            )

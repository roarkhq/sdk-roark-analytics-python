# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    CallListResponse,
    CallCreateResponse,
    CallDeleteResponse,
    CallGetByIDResponse,
    CallGetCostResponse,
    CallBatchDeleteResponse,
    CallListMetricsResponse,
    CallGetTranscriptResponse,
    CallUpdatePropertiesResponse,
    CallListSentimentRunsResponse,
    CallAppendToolInvocationsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCall:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Roark) -> None:
        call = client.call.create(
            call_direction="INBOUND",
            interface_type="PHONE",
            recording_url="https://example.com",
            started_at="startedAt",
        )
        assert_matches_type(CallCreateResponse, call, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Roark) -> None:
        call = client.call.create(
            call_direction="INBOUND",
            interface_type="PHONE",
            recording_url="https://example.com",
            started_at="startedAt",
            agent={
                "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "endpoint": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                "models": [
                    {"kind": "LLM", "provider": "OPENAI", "model": "gpt-4.1"},
                    {"kind": "STT", "provider": "DEEPGRAM", "model": "nova-3"},
                    {
                        "kind": "TTS",
                        "provider": "CARTESIA",
                        "model": "sonic-3",
                        "voice_id": "a0e99841-438c-4a64-b679-ae501e7d6091",
                    },
                ],
                "prompt": {"resolved_prompt": "resolvedPrompt"},
            },
            agents=[
                {
                    "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "endpoint": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                    "models": [
                        {"kind": "LLM", "provider": "OPENAI", "model": "gpt-4.1"},
                        {"kind": "STT", "provider": "DEEPGRAM", "model": "nova-3"},
                        {
                            "kind": "TTS",
                            "provider": "CARTESIA",
                            "model": "sonic-3",
                            "voice_id": "a0e99841-438c-4a64-b679-ae501e7d6091",
                        },
                    ],
                    "prompt": {"resolved_prompt": "resolvedPrompt"},
                }
            ],
            customer={"phone_number_e164": "phoneNumberE164", "external_id": "x", "label": "label"},
            customers=[{"phone_number_e164": "phoneNumberE164", "external_id": "x", "label": "label"}],
            ended_status="PARTICIPANTS_DID_NOT_SPEAK",
            external_id="externalId",
            livekit_room_id="livekitRoomId",
            properties={"foo": "string"},
            stereo_recording_url="https://example.com",
            tool_invocations=[
                {
                    "name": "name",
                    "parameters": {"foo": "string"},
                    "result": "string",
                    "start_offset_ms": 0,
                    "agent": {"custom_id": "customId", "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                    "description": "description",
                    "end_offset_ms": 0,
                    "is_error": True,
                }
            ],
            transcript=[
                {
                    "end_offset_ms": 0,
                    "role": "AGENT",
                    "start_offset_ms": 0,
                    "text": "text",
                    "agent": {"custom_id": "customId", "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                    "language_code": "languageCode",
                    "payload": {"foo": "string"},
                }
            ],
            vapi_call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallCreateResponse, call, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Roark) -> None:
        response = client.call.with_raw_response.create(
            call_direction="INBOUND",
            interface_type="PHONE",
            recording_url="https://example.com",
            started_at="startedAt",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallCreateResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Roark) -> None:
        with client.call.with_streaming_response.create(
            call_direction="INBOUND",
            interface_type="PHONE",
            recording_url="https://example.com",
            started_at="startedAt",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallCreateResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list(self, client: Roark) -> None:
        call = client.call.list()
        assert_matches_type(CallListResponse, call, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Roark) -> None:
        call = client.call.list(
            after="eyJzb3J0VmFsdWUiOiIyMDI1LTAxLTE1VDEwOjAwOjAwLjAwMDAwMFoiLCJpZCI6IjU1MGU4NDAwLWUyOWItNDFkNC1hNzE2LTQ0NjY1NTQ0MDAwMCJ9",
            agent_id="550e8400-e29b-41d4-a716-446655440000,660e8400-e29b-41d4-a716-446655440001",
            counted_in_results="true",
            exclude_hidden_runs="true",
            interface_type="DEVICE",
            limit=20,
            properties={"plan_tier": {"exists": False}, "agent_name": {"eq": "Billing Bot"}},
            search_text="billing inquiry",
            simulation_run_plan_ids="770e8400-e29b-41d4-a716-446655440002",
            simulation_run_plan_job_id="550e8400-e29b-41d4-a716-446655440000",
            simulation_run_plan_job_ids="550e8400-e29b-41d4-a716-446655440000,660e8400-e29b-41d4-a716-446655440001",
            sort_by="createdAt",
            sort_direction="desc",
            status="ENDED",
        )
        assert_matches_type(CallListResponse, call, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Roark) -> None:
        response = client.call.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallListResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Roark) -> None:
        with client.call.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallListResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Roark) -> None:
        call = client.call.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallDeleteResponse, call, path=["response"])

    @parametrize
    def test_raw_response_delete(self, client: Roark) -> None:
        response = client.call.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallDeleteResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_delete(self, client: Roark) -> None:
        with client.call.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallDeleteResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_append_tool_invocations(self, client: Roark) -> None:
        call = client.call.append_tool_invocations(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tool_invocations=[
                {"name": "name", "parameters": {"foo": "string"}, "result": "string", "start_offset_ms": 0}
            ],
        )
        assert_matches_type(CallAppendToolInvocationsResponse, call, path=["response"])

    @parametrize
    def test_method_append_tool_invocations_with_all_params(self, client: Roark) -> None:
        call = client.call.append_tool_invocations(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tool_invocations=[
                {
                    "name": "name",
                    "parameters": {"foo": "string"},
                    "result": "string",
                    "start_offset_ms": 0,
                    "agent": {"custom_id": "customId", "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                    "description": "description",
                    "end_offset_ms": 0,
                    "is_error": True,
                }
            ],
            metrics=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
        )
        assert_matches_type(CallAppendToolInvocationsResponse, call, path=["response"])

    @parametrize
    def test_raw_response_append_tool_invocations(self, client: Roark) -> None:
        response = client.call.with_raw_response.append_tool_invocations(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tool_invocations=[
                {"name": "name", "parameters": {"foo": "string"}, "result": "string", "start_offset_ms": 0}
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallAppendToolInvocationsResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_append_tool_invocations(self, client: Roark) -> None:
        with client.call.with_streaming_response.append_tool_invocations(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tool_invocations=[
                {"name": "name", "parameters": {"foo": "string"}, "result": "string", "start_offset_ms": 0}
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallAppendToolInvocationsResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_append_tool_invocations(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.append_tool_invocations(
                call_id="",
                tool_invocations=[
                    {"name": "name", "parameters": {"foo": "string"}, "result": "string", "start_offset_ms": 0}
                ],
            )

    @parametrize
    def test_method_batch_delete(self, client: Roark) -> None:
        call = client.call.batch_delete(
            call_ids=["550e8400-e29b-41d4-a716-446655440000", "660e8400-e29b-41d4-a716-446655440001"],
        )
        assert_matches_type(CallBatchDeleteResponse, call, path=["response"])

    @parametrize
    def test_raw_response_batch_delete(self, client: Roark) -> None:
        response = client.call.with_raw_response.batch_delete(
            call_ids=["550e8400-e29b-41d4-a716-446655440000", "660e8400-e29b-41d4-a716-446655440001"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallBatchDeleteResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_batch_delete(self, client: Roark) -> None:
        with client.call.with_streaming_response.batch_delete(
            call_ids=["550e8400-e29b-41d4-a716-446655440000", "660e8400-e29b-41d4-a716-446655440001"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallBatchDeleteResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_by_id(self, client: Roark) -> None:
        call = client.call.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallGetByIDResponse, call, path=["response"])

    @parametrize
    def test_raw_response_get_by_id(self, client: Roark) -> None:
        response = client.call.with_raw_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallGetByIDResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_get_by_id(self, client: Roark) -> None:
        with client.call.with_streaming_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallGetByIDResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_by_id(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.get_by_id(
                "",
            )

    @parametrize
    def test_method_get_cost(self, client: Roark) -> None:
        call = client.call.get_cost(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallGetCostResponse, call, path=["response"])

    @parametrize
    def test_raw_response_get_cost(self, client: Roark) -> None:
        response = client.call.with_raw_response.get_cost(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallGetCostResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_get_cost(self, client: Roark) -> None:
        with client.call.with_streaming_response.get_cost(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallGetCostResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_cost(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.get_cost(
                "",
            )

    @parametrize
    def test_method_get_transcript(self, client: Roark) -> None:
        call = client.call.get_transcript(
            call_id="callId",
        )
        assert_matches_type(CallGetTranscriptResponse, call, path=["response"])

    @parametrize
    def test_method_get_transcript_with_all_params(self, client: Roark) -> None:
        call = client.call.get_transcript(
            call_id="callId",
            source="ROARK_POST_CALL",
        )
        assert_matches_type(CallGetTranscriptResponse, call, path=["response"])

    @parametrize
    def test_raw_response_get_transcript(self, client: Roark) -> None:
        response = client.call.with_raw_response.get_transcript(
            call_id="callId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallGetTranscriptResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_get_transcript(self, client: Roark) -> None:
        with client.call.with_streaming_response.get_transcript(
            call_id="callId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallGetTranscriptResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_transcript(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.get_transcript(
                call_id="",
            )

    @parametrize
    def test_method_list_metrics(self, client: Roark) -> None:
        call = client.call.list_metrics(
            call_id="callId",
        )
        assert_matches_type(CallListMetricsResponse, call, path=["response"])

    @parametrize
    def test_method_list_metrics_with_all_params(self, client: Roark) -> None:
        call = client.call.list_metrics(
            call_id="callId",
            flatten="flatten",
            status="success",
        )
        assert_matches_type(CallListMetricsResponse, call, path=["response"])

    @parametrize
    def test_raw_response_list_metrics(self, client: Roark) -> None:
        response = client.call.with_raw_response.list_metrics(
            call_id="callId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallListMetricsResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_list_metrics(self, client: Roark) -> None:
        with client.call.with_streaming_response.list_metrics(
            call_id="callId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallListMetricsResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list_metrics(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.list_metrics(
                call_id="",
            )

    @parametrize
    def test_method_list_sentiment_runs(self, client: Roark) -> None:
        call = client.call.list_sentiment_runs(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallListSentimentRunsResponse, call, path=["response"])

    @parametrize
    def test_raw_response_list_sentiment_runs(self, client: Roark) -> None:
        response = client.call.with_raw_response.list_sentiment_runs(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallListSentimentRunsResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_list_sentiment_runs(self, client: Roark) -> None:
        with client.call.with_streaming_response.list_sentiment_runs(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallListSentimentRunsResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list_sentiment_runs(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.list_sentiment_runs(
                "",
            )

    @parametrize
    def test_method_update_properties(self, client: Roark) -> None:
        call = client.call.update_properties(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
        )
        assert_matches_type(CallUpdatePropertiesResponse, call, path=["response"])

    @parametrize
    def test_method_update_properties_with_all_params(self, client: Roark) -> None:
        call = client.call.update_properties(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
            metrics=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
        )
        assert_matches_type(CallUpdatePropertiesResponse, call, path=["response"])

    @parametrize
    def test_raw_response_update_properties(self, client: Roark) -> None:
        response = client.call.with_raw_response.update_properties(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallUpdatePropertiesResponse, call, path=["response"])

    @parametrize
    def test_streaming_response_update_properties(self, client: Roark) -> None:
        with client.call.with_streaming_response.update_properties(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallUpdatePropertiesResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_properties(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.update_properties(
                call_id="",
                properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
            )


class TestAsyncCall:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.create(
            call_direction="INBOUND",
            interface_type="PHONE",
            recording_url="https://example.com",
            started_at="startedAt",
        )
        assert_matches_type(CallCreateResponse, call, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.create(
            call_direction="INBOUND",
            interface_type="PHONE",
            recording_url="https://example.com",
            started_at="startedAt",
            agent={
                "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "endpoint": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                "models": [
                    {"kind": "LLM", "provider": "OPENAI", "model": "gpt-4.1"},
                    {"kind": "STT", "provider": "DEEPGRAM", "model": "nova-3"},
                    {
                        "kind": "TTS",
                        "provider": "CARTESIA",
                        "model": "sonic-3",
                        "voice_id": "a0e99841-438c-4a64-b679-ae501e7d6091",
                    },
                ],
                "prompt": {"resolved_prompt": "resolvedPrompt"},
            },
            agents=[
                {
                    "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "endpoint": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                    "models": [
                        {"kind": "LLM", "provider": "OPENAI", "model": "gpt-4.1"},
                        {"kind": "STT", "provider": "DEEPGRAM", "model": "nova-3"},
                        {
                            "kind": "TTS",
                            "provider": "CARTESIA",
                            "model": "sonic-3",
                            "voice_id": "a0e99841-438c-4a64-b679-ae501e7d6091",
                        },
                    ],
                    "prompt": {"resolved_prompt": "resolvedPrompt"},
                }
            ],
            customer={"phone_number_e164": "phoneNumberE164", "external_id": "x", "label": "label"},
            customers=[{"phone_number_e164": "phoneNumberE164", "external_id": "x", "label": "label"}],
            ended_status="PARTICIPANTS_DID_NOT_SPEAK",
            external_id="externalId",
            livekit_room_id="livekitRoomId",
            properties={"foo": "string"},
            stereo_recording_url="https://example.com",
            tool_invocations=[
                {
                    "name": "name",
                    "parameters": {"foo": "string"},
                    "result": "string",
                    "start_offset_ms": 0,
                    "agent": {"custom_id": "customId", "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                    "description": "description",
                    "end_offset_ms": 0,
                    "is_error": True,
                }
            ],
            transcript=[
                {
                    "end_offset_ms": 0,
                    "role": "AGENT",
                    "start_offset_ms": 0,
                    "text": "text",
                    "agent": {"custom_id": "customId", "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                    "language_code": "languageCode",
                    "payload": {"foo": "string"},
                }
            ],
            vapi_call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallCreateResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.create(
            call_direction="INBOUND",
            interface_type="PHONE",
            recording_url="https://example.com",
            started_at="startedAt",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallCreateResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.create(
            call_direction="INBOUND",
            interface_type="PHONE",
            recording_url="https://example.com",
            started_at="startedAt",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallCreateResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.list()
        assert_matches_type(CallListResponse, call, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.list(
            after="eyJzb3J0VmFsdWUiOiIyMDI1LTAxLTE1VDEwOjAwOjAwLjAwMDAwMFoiLCJpZCI6IjU1MGU4NDAwLWUyOWItNDFkNC1hNzE2LTQ0NjY1NTQ0MDAwMCJ9",
            agent_id="550e8400-e29b-41d4-a716-446655440000,660e8400-e29b-41d4-a716-446655440001",
            counted_in_results="true",
            exclude_hidden_runs="true",
            interface_type="DEVICE",
            limit=20,
            properties={"plan_tier": {"exists": False}, "agent_name": {"eq": "Billing Bot"}},
            search_text="billing inquiry",
            simulation_run_plan_ids="770e8400-e29b-41d4-a716-446655440002",
            simulation_run_plan_job_id="550e8400-e29b-41d4-a716-446655440000",
            simulation_run_plan_job_ids="550e8400-e29b-41d4-a716-446655440000,660e8400-e29b-41d4-a716-446655440001",
            sort_by="createdAt",
            sort_direction="desc",
            status="ENDED",
        )
        assert_matches_type(CallListResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallListResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallListResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallDeleteResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallDeleteResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallDeleteResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_append_tool_invocations(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.append_tool_invocations(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tool_invocations=[
                {"name": "name", "parameters": {"foo": "string"}, "result": "string", "start_offset_ms": 0}
            ],
        )
        assert_matches_type(CallAppendToolInvocationsResponse, call, path=["response"])

    @parametrize
    async def test_method_append_tool_invocations_with_all_params(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.append_tool_invocations(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tool_invocations=[
                {
                    "name": "name",
                    "parameters": {"foo": "string"},
                    "result": "string",
                    "start_offset_ms": 0,
                    "agent": {"custom_id": "customId", "roark_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"},
                    "description": "description",
                    "end_offset_ms": 0,
                    "is_error": True,
                }
            ],
            metrics=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
        )
        assert_matches_type(CallAppendToolInvocationsResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_append_tool_invocations(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.append_tool_invocations(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tool_invocations=[
                {"name": "name", "parameters": {"foo": "string"}, "result": "string", "start_offset_ms": 0}
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallAppendToolInvocationsResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_append_tool_invocations(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.append_tool_invocations(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tool_invocations=[
                {"name": "name", "parameters": {"foo": "string"}, "result": "string", "start_offset_ms": 0}
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallAppendToolInvocationsResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_append_tool_invocations(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.append_tool_invocations(
                call_id="",
                tool_invocations=[
                    {"name": "name", "parameters": {"foo": "string"}, "result": "string", "start_offset_ms": 0}
                ],
            )

    @parametrize
    async def test_method_batch_delete(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.batch_delete(
            call_ids=["550e8400-e29b-41d4-a716-446655440000", "660e8400-e29b-41d4-a716-446655440001"],
        )
        assert_matches_type(CallBatchDeleteResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_batch_delete(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.batch_delete(
            call_ids=["550e8400-e29b-41d4-a716-446655440000", "660e8400-e29b-41d4-a716-446655440001"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallBatchDeleteResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_batch_delete(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.batch_delete(
            call_ids=["550e8400-e29b-41d4-a716-446655440000", "660e8400-e29b-41d4-a716-446655440001"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallBatchDeleteResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_by_id(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallGetByIDResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_get_by_id(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallGetByIDResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_get_by_id(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallGetByIDResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_by_id(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.get_by_id(
                "",
            )

    @parametrize
    async def test_method_get_cost(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.get_cost(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallGetCostResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_get_cost(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.get_cost(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallGetCostResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_get_cost(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.get_cost(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallGetCostResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_cost(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.get_cost(
                "",
            )

    @parametrize
    async def test_method_get_transcript(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.get_transcript(
            call_id="callId",
        )
        assert_matches_type(CallGetTranscriptResponse, call, path=["response"])

    @parametrize
    async def test_method_get_transcript_with_all_params(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.get_transcript(
            call_id="callId",
            source="ROARK_POST_CALL",
        )
        assert_matches_type(CallGetTranscriptResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_get_transcript(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.get_transcript(
            call_id="callId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallGetTranscriptResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_get_transcript(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.get_transcript(
            call_id="callId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallGetTranscriptResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_transcript(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.get_transcript(
                call_id="",
            )

    @parametrize
    async def test_method_list_metrics(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.list_metrics(
            call_id="callId",
        )
        assert_matches_type(CallListMetricsResponse, call, path=["response"])

    @parametrize
    async def test_method_list_metrics_with_all_params(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.list_metrics(
            call_id="callId",
            flatten="flatten",
            status="success",
        )
        assert_matches_type(CallListMetricsResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_list_metrics(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.list_metrics(
            call_id="callId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallListMetricsResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_list_metrics(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.list_metrics(
            call_id="callId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallListMetricsResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list_metrics(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.list_metrics(
                call_id="",
            )

    @parametrize
    async def test_method_list_sentiment_runs(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.list_sentiment_runs(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CallListSentimentRunsResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_list_sentiment_runs(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.list_sentiment_runs(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallListSentimentRunsResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_list_sentiment_runs(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.list_sentiment_runs(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallListSentimentRunsResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list_sentiment_runs(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.list_sentiment_runs(
                "",
            )

    @parametrize
    async def test_method_update_properties(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.update_properties(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
        )
        assert_matches_type(CallUpdatePropertiesResponse, call, path=["response"])

    @parametrize
    async def test_method_update_properties_with_all_params(self, async_client: AsyncRoark) -> None:
        call = await async_client.call.update_properties(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
            metrics=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
        )
        assert_matches_type(CallUpdatePropertiesResponse, call, path=["response"])

    @parametrize
    async def test_raw_response_update_properties(self, async_client: AsyncRoark) -> None:
        response = await async_client.call.with_raw_response.update_properties(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallUpdatePropertiesResponse, call, path=["response"])

    @parametrize
    async def test_streaming_response_update_properties(self, async_client: AsyncRoark) -> None:
        async with async_client.call.with_streaming_response.update_properties(
            call_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallUpdatePropertiesResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_properties(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.update_properties(
                call_id="",
                properties={"partner_outcome": "apr_returned", "delivered_apr": "21.99"},
            )

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import AgentConversationCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAgentConversation:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create_overload_1(self, client: Roark) -> None:
        agent_conversation = client.agent_conversation.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            allowed_origins=["https://app.example.com"],
            channel="web",
            modality="voice",
        )
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: Roark) -> None:
        agent_conversation = client.agent_conversation.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            allowed_origins=["https://app.example.com"],
            channel="web",
            modality="voice",
            client_token_ttl_seconds=120,
        )
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    def test_raw_response_create_overload_1(self, client: Roark) -> None:
        response = client.agent_conversation.with_raw_response.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            allowed_origins=["https://app.example.com"],
            channel="web",
            modality="voice",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_conversation = response.parse()
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_1(self, client: Roark) -> None:
        with client.agent_conversation.with_streaming_response.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            allowed_origins=["https://app.example.com"],
            channel="web",
            modality="voice",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_conversation = response.parse()
            assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agent_conversation.with_raw_response.create(
                agent_id="",
                allowed_origins=["https://app.example.com"],
                channel="web",
                modality="voice",
            )

    @parametrize
    def test_method_create_overload_2(self, client: Roark) -> None:
        agent_conversation = client.agent_conversation.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            channel="device",
            modality="voice",
        )
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: Roark) -> None:
        agent_conversation = client.agent_conversation.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            channel="device",
            modality="voice",
            client_token_ttl_seconds=120,
            context="Rooms: kitchen, living room. Lights: light.kitchen (on), light.living_room (off). Home: Anna.",
            timezone="Europe/Malta",
            tools=[
                {
                    "description": "x",
                    "name": "x",
                    "changes_data": True,
                    "parameters": {
                        "type": "object",
                        "defs": {"foo": {"foo": "string"}},
                        "definitions": {"foo": {"foo": "string"}},
                        "properties": {"foo": {"foo": "string"}},
                        "required": ["required"],
                    },
                    "timeout_ms": 1000,
                }
            ],
            utc_offset_minutes=60,
        )
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    def test_raw_response_create_overload_2(self, client: Roark) -> None:
        response = client.agent_conversation.with_raw_response.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            channel="device",
            modality="voice",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_conversation = response.parse()
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_2(self, client: Roark) -> None:
        with client.agent_conversation.with_streaming_response.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            channel="device",
            modality="voice",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_conversation = response.parse()
            assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncAgentConversation:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncRoark) -> None:
        agent_conversation = await async_client.agent_conversation.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            allowed_origins=["https://app.example.com"],
            channel="web",
            modality="voice",
        )
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncRoark) -> None:
        agent_conversation = await async_client.agent_conversation.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            allowed_origins=["https://app.example.com"],
            channel="web",
            modality="voice",
            client_token_ttl_seconds=120,
        )
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent_conversation.with_raw_response.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            allowed_origins=["https://app.example.com"],
            channel="web",
            modality="voice",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_conversation = await response.parse()
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncRoark) -> None:
        async with async_client.agent_conversation.with_streaming_response.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            allowed_origins=["https://app.example.com"],
            channel="web",
            modality="voice",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_conversation = await response.parse()
            assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agent_conversation.with_raw_response.create(
                agent_id="",
                allowed_origins=["https://app.example.com"],
                channel="web",
                modality="voice",
            )

    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncRoark) -> None:
        agent_conversation = await async_client.agent_conversation.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            channel="device",
            modality="voice",
        )
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncRoark) -> None:
        agent_conversation = await async_client.agent_conversation.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            channel="device",
            modality="voice",
            client_token_ttl_seconds=120,
            context="Rooms: kitchen, living room. Lights: light.kitchen (on), light.living_room (off). Home: Anna.",
            timezone="Europe/Malta",
            tools=[
                {
                    "description": "x",
                    "name": "x",
                    "changes_data": True,
                    "parameters": {
                        "type": "object",
                        "defs": {"foo": {"foo": "string"}},
                        "definitions": {"foo": {"foo": "string"}},
                        "properties": {"foo": {"foo": "string"}},
                        "required": ["required"],
                    },
                    "timeout_ms": 1000,
                }
            ],
            utc_offset_minutes=60,
        )
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent_conversation.with_raw_response.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            channel="device",
            modality="voice",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_conversation = await response.parse()
        assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncRoark) -> None:
        async with async_client.agent_conversation.with_streaming_response.create(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            channel="device",
            modality="voice",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_conversation = await response.parse()
            assert_matches_type(AgentConversationCreateResponse, agent_conversation, path=["response"])

        assert cast(Any, response.is_closed) is True

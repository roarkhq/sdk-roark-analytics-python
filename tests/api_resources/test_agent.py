# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    AgentListResponse,
    AgentBuildResponse,
    AgentCreateResponse,
    AgentUpdateResponse,
    AgentGetByIDResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAgent:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Roark) -> None:
        agent = client.agent.create(
            name="x",
        )
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Roark) -> None:
        agent = client.agent.create(
            name="x",
            capabilities=["APPOINTMENT_BOOKING"],
            custom_id="customId",
            description="description",
            endpoint={
                "direction": "INCOMING",
                "environment": "environment",
                "outbound_dial_http_request_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "outbound_dial_type": "NONE",
                "value": "value",
            },
            industry="HEALTHCARE",
            industry_description="industryDescription",
            prompt="x",
            set_up_tests=True,
            website_url="https://example.com",
        )
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Roark) -> None:
        response = client.agent.with_raw_response.create(
            name="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Roark) -> None:
        with client.agent.with_streaming_response.create(
            name="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentCreateResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_update(self, client: Roark) -> None:
        agent = client.agent.update(
            agent_id="agentId",
        )
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Roark) -> None:
        agent = client.agent.update(
            agent_id="agentId",
            autoimprove={
                "autopilot": "FIX_AND_GO_LIVE",
                "autopilot_go_live": "TEST_THEN_DEPLOY",
                "go_live": "TEST_THEN_DEPLOY",
                "locked": ["PROMPT"],
            },
            capabilities=["APPOINTMENT_BOOKING"],
            description="description",
            industry="HEALTHCARE",
            industry_description="industryDescription",
            name="x",
            website_url="https://example.com",
        )
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Roark) -> None:
        response = client.agent.with_raw_response.update(
            agent_id="agentId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Roark) -> None:
        with client.agent.with_streaming_response.update(
            agent_id="agentId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentUpdateResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agent.with_raw_response.update(
                agent_id="",
            )

    @parametrize
    def test_method_list(self, client: Roark) -> None:
        agent = client.agent.list()
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Roark) -> None:
        agent = client.agent.list(
            after="after",
            limit=1,
            search_text="searchText",
        )
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Roark) -> None:
        response = client.agent.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Roark) -> None:
        with client.agent.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentListResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_build(self, client: Roark) -> None:
        agent = client.agent.build(
            job_description="x",
            name="x",
        )
        assert_matches_type(AgentBuildResponse, agent, path=["response"])

    @parametrize
    def test_method_build_with_all_params(self, client: Roark) -> None:
        agent = client.agent.build(
            job_description="x",
            name="x",
            capabilities=["APPOINTMENT_BOOKING"],
            industry="HEALTHCARE",
            industry_description="industryDescription",
            llm={"model": "x", "provider": "OPENAI"},
            skip_test_setup=True,
            stt={"model": "x", "provider": "DEEPGRAM"},
            template="HOME_ASSISTANT",
            tts={"provider": "CARTESIA", "voice_id": "x", "model": "x"},
            voice="voice",
            website_url="https://example.com",
        )
        assert_matches_type(AgentBuildResponse, agent, path=["response"])

    @parametrize
    def test_raw_response_build(self, client: Roark) -> None:
        response = client.agent.with_raw_response.build(
            job_description="x",
            name="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentBuildResponse, agent, path=["response"])

    @parametrize
    def test_streaming_response_build(self, client: Roark) -> None:
        with client.agent.with_streaming_response.build(
            job_description="x",
            name="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentBuildResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_by_id(self, client: Roark) -> None:
        agent = client.agent.get_by_id(
            "agentId",
        )
        assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

    @parametrize
    def test_raw_response_get_by_id(self, client: Roark) -> None:
        response = client.agent.with_raw_response.get_by_id(
            "agentId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

    @parametrize
    def test_streaming_response_get_by_id(self, client: Roark) -> None:
        with client.agent.with_streaming_response.get_by_id(
            "agentId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_by_id(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agent.with_raw_response.get_by_id(
                "",
            )


class TestAsyncAgent:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.create(
            name="x",
        )
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.create(
            name="x",
            capabilities=["APPOINTMENT_BOOKING"],
            custom_id="customId",
            description="description",
            endpoint={
                "direction": "INCOMING",
                "environment": "environment",
                "outbound_dial_http_request_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "outbound_dial_type": "NONE",
                "value": "value",
            },
            industry="HEALTHCARE",
            industry_description="industryDescription",
            prompt="x",
            set_up_tests=True,
            website_url="https://example.com",
        )
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent.with_raw_response.create(
            name="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncRoark) -> None:
        async with async_client.agent.with_streaming_response.create(
            name="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentCreateResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_update(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.update(
            agent_id="agentId",
        )
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.update(
            agent_id="agentId",
            autoimprove={
                "autopilot": "FIX_AND_GO_LIVE",
                "autopilot_go_live": "TEST_THEN_DEPLOY",
                "go_live": "TEST_THEN_DEPLOY",
                "locked": ["PROMPT"],
            },
            capabilities=["APPOINTMENT_BOOKING"],
            description="description",
            industry="HEALTHCARE",
            industry_description="industryDescription",
            name="x",
            website_url="https://example.com",
        )
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent.with_raw_response.update(
            agent_id="agentId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncRoark) -> None:
        async with async_client.agent.with_streaming_response.update(
            agent_id="agentId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentUpdateResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agent.with_raw_response.update(
                agent_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.list()
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.list(
            after="after",
            limit=1,
            search_text="searchText",
        )
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRoark) -> None:
        async with async_client.agent.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentListResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_build(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.build(
            job_description="x",
            name="x",
        )
        assert_matches_type(AgentBuildResponse, agent, path=["response"])

    @parametrize
    async def test_method_build_with_all_params(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.build(
            job_description="x",
            name="x",
            capabilities=["APPOINTMENT_BOOKING"],
            industry="HEALTHCARE",
            industry_description="industryDescription",
            llm={"model": "x", "provider": "OPENAI"},
            skip_test_setup=True,
            stt={"model": "x", "provider": "DEEPGRAM"},
            template="HOME_ASSISTANT",
            tts={"provider": "CARTESIA", "voice_id": "x", "model": "x"},
            voice="voice",
            website_url="https://example.com",
        )
        assert_matches_type(AgentBuildResponse, agent, path=["response"])

    @parametrize
    async def test_raw_response_build(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent.with_raw_response.build(
            job_description="x",
            name="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentBuildResponse, agent, path=["response"])

    @parametrize
    async def test_streaming_response_build(self, async_client: AsyncRoark) -> None:
        async with async_client.agent.with_streaming_response.build(
            job_description="x",
            name="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentBuildResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_by_id(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.get_by_id(
            "agentId",
        )
        assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

    @parametrize
    async def test_raw_response_get_by_id(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent.with_raw_response.get_by_id(
            "agentId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

    @parametrize
    async def test_streaming_response_get_by_id(self, async_client: AsyncRoark) -> None:
        async with async_client.agent.with_streaming_response.get_by_id(
            "agentId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_by_id(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agent.with_raw_response.get_by_id(
                "",
            )

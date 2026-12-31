# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    AgentDeviceToolListGetResponse,
    AgentDeviceToolListDeleteResponse,
    AgentDeviceToolListUpdateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAgentDeviceToolList:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_update(self, client: Roark) -> None:
        agent_device_tool_list = client.agent_device_tool_list.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tools=[{"changes_data": True, "description": "x", "name": "x", "timeout_ms": 1000}],
        )
        assert_matches_type(AgentDeviceToolListUpdateResponse, agent_device_tool_list, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Roark) -> None:
        agent_device_tool_list = client.agent_device_tool_list.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tools=[
                {
                    "changes_data": True,
                    "description": "x",
                    "name": "x",
                    "timeout_ms": 1000,
                    "parameters": {
                        "type": "object",
                        "defs": {"foo": {"foo": "string"}},
                        "definitions": {"foo": {"foo": "string"}},
                        "properties": {"foo": {"foo": "string"}},
                        "required": ["required"],
                    },
                }
            ],
            name="Room 12",
            place="Hotel room 12. Lamps: desk (off), bed (on). Blinds: closed.",
            timezone="Europe/Malta",
        )
        assert_matches_type(AgentDeviceToolListUpdateResponse, agent_device_tool_list, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Roark) -> None:
        response = client.agent_device_tool_list.with_raw_response.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tools=[{"changes_data": True, "description": "x", "name": "x", "timeout_ms": 1000}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_device_tool_list = response.parse()
        assert_matches_type(AgentDeviceToolListUpdateResponse, agent_device_tool_list, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Roark) -> None:
        with client.agent_device_tool_list.with_streaming_response.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tools=[{"changes_data": True, "description": "x", "name": "x", "timeout_ms": 1000}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_device_tool_list = response.parse()
            assert_matches_type(AgentDeviceToolListUpdateResponse, agent_device_tool_list, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agent_device_tool_list.with_raw_response.update(
                agent_id="",
                tools=[{"changes_data": True, "description": "x", "name": "x", "timeout_ms": 1000}],
            )

    @parametrize
    def test_method_delete(self, client: Roark) -> None:
        agent_device_tool_list = client.agent_device_tool_list.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentDeviceToolListDeleteResponse, agent_device_tool_list, path=["response"])

    @parametrize
    def test_raw_response_delete(self, client: Roark) -> None:
        response = client.agent_device_tool_list.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_device_tool_list = response.parse()
        assert_matches_type(AgentDeviceToolListDeleteResponse, agent_device_tool_list, path=["response"])

    @parametrize
    def test_streaming_response_delete(self, client: Roark) -> None:
        with client.agent_device_tool_list.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_device_tool_list = response.parse()
            assert_matches_type(AgentDeviceToolListDeleteResponse, agent_device_tool_list, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agent_device_tool_list.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_get(self, client: Roark) -> None:
        agent_device_tool_list = client.agent_device_tool_list.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentDeviceToolListGetResponse, agent_device_tool_list, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Roark) -> None:
        response = client.agent_device_tool_list.with_raw_response.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_device_tool_list = response.parse()
        assert_matches_type(AgentDeviceToolListGetResponse, agent_device_tool_list, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Roark) -> None:
        with client.agent_device_tool_list.with_streaming_response.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_device_tool_list = response.parse()
            assert_matches_type(AgentDeviceToolListGetResponse, agent_device_tool_list, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agent_device_tool_list.with_raw_response.get(
                "",
            )


class TestAsyncAgentDeviceToolList:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_update(self, async_client: AsyncRoark) -> None:
        agent_device_tool_list = await async_client.agent_device_tool_list.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tools=[{"changes_data": True, "description": "x", "name": "x", "timeout_ms": 1000}],
        )
        assert_matches_type(AgentDeviceToolListUpdateResponse, agent_device_tool_list, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncRoark) -> None:
        agent_device_tool_list = await async_client.agent_device_tool_list.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tools=[
                {
                    "changes_data": True,
                    "description": "x",
                    "name": "x",
                    "timeout_ms": 1000,
                    "parameters": {
                        "type": "object",
                        "defs": {"foo": {"foo": "string"}},
                        "definitions": {"foo": {"foo": "string"}},
                        "properties": {"foo": {"foo": "string"}},
                        "required": ["required"],
                    },
                }
            ],
            name="Room 12",
            place="Hotel room 12. Lamps: desk (off), bed (on). Blinds: closed.",
            timezone="Europe/Malta",
        )
        assert_matches_type(AgentDeviceToolListUpdateResponse, agent_device_tool_list, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent_device_tool_list.with_raw_response.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tools=[{"changes_data": True, "description": "x", "name": "x", "timeout_ms": 1000}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_device_tool_list = await response.parse()
        assert_matches_type(AgentDeviceToolListUpdateResponse, agent_device_tool_list, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncRoark) -> None:
        async with async_client.agent_device_tool_list.with_streaming_response.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tools=[{"changes_data": True, "description": "x", "name": "x", "timeout_ms": 1000}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_device_tool_list = await response.parse()
            assert_matches_type(AgentDeviceToolListUpdateResponse, agent_device_tool_list, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agent_device_tool_list.with_raw_response.update(
                agent_id="",
                tools=[{"changes_data": True, "description": "x", "name": "x", "timeout_ms": 1000}],
            )

    @parametrize
    async def test_method_delete(self, async_client: AsyncRoark) -> None:
        agent_device_tool_list = await async_client.agent_device_tool_list.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentDeviceToolListDeleteResponse, agent_device_tool_list, path=["response"])

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent_device_tool_list.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_device_tool_list = await response.parse()
        assert_matches_type(AgentDeviceToolListDeleteResponse, agent_device_tool_list, path=["response"])

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncRoark) -> None:
        async with async_client.agent_device_tool_list.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_device_tool_list = await response.parse()
            assert_matches_type(AgentDeviceToolListDeleteResponse, agent_device_tool_list, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agent_device_tool_list.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_get(self, async_client: AsyncRoark) -> None:
        agent_device_tool_list = await async_client.agent_device_tool_list.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentDeviceToolListGetResponse, agent_device_tool_list, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent_device_tool_list.with_raw_response.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_device_tool_list = await response.parse()
        assert_matches_type(AgentDeviceToolListGetResponse, agent_device_tool_list, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncRoark) -> None:
        async with async_client.agent_device_tool_list.with_streaming_response.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_device_tool_list = await response.parse()
            assert_matches_type(AgentDeviceToolListGetResponse, agent_device_tool_list, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agent_device_tool_list.with_raw_response.get(
                "",
            )

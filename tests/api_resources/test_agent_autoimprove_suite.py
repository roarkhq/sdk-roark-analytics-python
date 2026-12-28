# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import AgentAutoimproveSuiteGetResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAgentAutoimproveSuite:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_get(self, client: Roark) -> None:
        agent_autoimprove_suite = client.agent_autoimprove_suite.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentAutoimproveSuiteGetResponse, agent_autoimprove_suite, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Roark) -> None:
        response = client.agent_autoimprove_suite.with_raw_response.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_autoimprove_suite = response.parse()
        assert_matches_type(AgentAutoimproveSuiteGetResponse, agent_autoimprove_suite, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Roark) -> None:
        with client.agent_autoimprove_suite.with_streaming_response.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_autoimprove_suite = response.parse()
            assert_matches_type(AgentAutoimproveSuiteGetResponse, agent_autoimprove_suite, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agent_autoimprove_suite.with_raw_response.get(
                "",
            )


class TestAsyncAgentAutoimproveSuite:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_get(self, async_client: AsyncRoark) -> None:
        agent_autoimprove_suite = await async_client.agent_autoimprove_suite.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentAutoimproveSuiteGetResponse, agent_autoimprove_suite, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent_autoimprove_suite.with_raw_response.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_autoimprove_suite = await response.parse()
        assert_matches_type(AgentAutoimproveSuiteGetResponse, agent_autoimprove_suite, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncRoark) -> None:
        async with async_client.agent_autoimprove_suite.with_streaming_response.get(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_autoimprove_suite = await response.parse()
            assert_matches_type(AgentAutoimproveSuiteGetResponse, agent_autoimprove_suite, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agent_autoimprove_suite.with_raw_response.get(
                "",
            )

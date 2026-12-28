# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    VoiceComplianceGetResponse,
    VoiceComplianceUpdateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestVoiceCompliance:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_update(self, client: Roark) -> None:
        voice_compliance = client.voice_compliance.update(
            jurisdictions=["US", "US-CA"],
        )
        assert_matches_type(VoiceComplianceUpdateResponse, voice_compliance, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Roark) -> None:
        response = client.voice_compliance.with_raw_response.update(
            jurisdictions=["US", "US-CA"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_compliance = response.parse()
        assert_matches_type(VoiceComplianceUpdateResponse, voice_compliance, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Roark) -> None:
        with client.voice_compliance.with_streaming_response.update(
            jurisdictions=["US", "US-CA"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_compliance = response.parse()
            assert_matches_type(VoiceComplianceUpdateResponse, voice_compliance, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get(self, client: Roark) -> None:
        voice_compliance = client.voice_compliance.get()
        assert_matches_type(VoiceComplianceGetResponse, voice_compliance, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Roark) -> None:
        response = client.voice_compliance.with_raw_response.get()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_compliance = response.parse()
        assert_matches_type(VoiceComplianceGetResponse, voice_compliance, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Roark) -> None:
        with client.voice_compliance.with_streaming_response.get() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_compliance = response.parse()
            assert_matches_type(VoiceComplianceGetResponse, voice_compliance, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncVoiceCompliance:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_update(self, async_client: AsyncRoark) -> None:
        voice_compliance = await async_client.voice_compliance.update(
            jurisdictions=["US", "US-CA"],
        )
        assert_matches_type(VoiceComplianceUpdateResponse, voice_compliance, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncRoark) -> None:
        response = await async_client.voice_compliance.with_raw_response.update(
            jurisdictions=["US", "US-CA"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_compliance = await response.parse()
        assert_matches_type(VoiceComplianceUpdateResponse, voice_compliance, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncRoark) -> None:
        async with async_client.voice_compliance.with_streaming_response.update(
            jurisdictions=["US", "US-CA"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_compliance = await response.parse()
            assert_matches_type(VoiceComplianceUpdateResponse, voice_compliance, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get(self, async_client: AsyncRoark) -> None:
        voice_compliance = await async_client.voice_compliance.get()
        assert_matches_type(VoiceComplianceGetResponse, voice_compliance, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncRoark) -> None:
        response = await async_client.voice_compliance.with_raw_response.get()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_compliance = await response.parse()
        assert_matches_type(VoiceComplianceGetResponse, voice_compliance, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncRoark) -> None:
        async with async_client.voice_compliance.with_streaming_response.get() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_compliance = await response.parse()
            assert_matches_type(VoiceComplianceGetResponse, voice_compliance, path=["response"])

        assert cast(Any, response.is_closed) is True

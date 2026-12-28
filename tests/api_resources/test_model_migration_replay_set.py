# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    ModelMigrationReplaySetListResponse,
    ModelMigrationReplaySetCreateResponse,
    ModelMigrationReplaySetSubmitResponse,
    ModelMigrationReplaySetGetByIDResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestModelMigrationReplaySet:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Roark) -> None:
        model_migration_replay_set = client.model_migration_replay_set.create(
            byte_count=482113,
            name="name",
        )
        assert_matches_type(ModelMigrationReplaySetCreateResponse, model_migration_replay_set, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Roark) -> None:
        response = client.model_migration_replay_set.with_raw_response.create(
            byte_count=482113,
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration_replay_set = response.parse()
        assert_matches_type(ModelMigrationReplaySetCreateResponse, model_migration_replay_set, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Roark) -> None:
        with client.model_migration_replay_set.with_streaming_response.create(
            byte_count=482113,
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration_replay_set = response.parse()
            assert_matches_type(ModelMigrationReplaySetCreateResponse, model_migration_replay_set, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list(self, client: Roark) -> None:
        model_migration_replay_set = client.model_migration_replay_set.list()
        assert_matches_type(ModelMigrationReplaySetListResponse, model_migration_replay_set, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Roark) -> None:
        response = client.model_migration_replay_set.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration_replay_set = response.parse()
        assert_matches_type(ModelMigrationReplaySetListResponse, model_migration_replay_set, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Roark) -> None:
        with client.model_migration_replay_set.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration_replay_set = response.parse()
            assert_matches_type(ModelMigrationReplaySetListResponse, model_migration_replay_set, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_by_id(self, client: Roark) -> None:
        model_migration_replay_set = client.model_migration_replay_set.get_by_id(
            "replaySetId",
        )
        assert_matches_type(ModelMigrationReplaySetGetByIDResponse, model_migration_replay_set, path=["response"])

    @parametrize
    def test_raw_response_get_by_id(self, client: Roark) -> None:
        response = client.model_migration_replay_set.with_raw_response.get_by_id(
            "replaySetId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration_replay_set = response.parse()
        assert_matches_type(ModelMigrationReplaySetGetByIDResponse, model_migration_replay_set, path=["response"])

    @parametrize
    def test_streaming_response_get_by_id(self, client: Roark) -> None:
        with client.model_migration_replay_set.with_streaming_response.get_by_id(
            "replaySetId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration_replay_set = response.parse()
            assert_matches_type(ModelMigrationReplaySetGetByIDResponse, model_migration_replay_set, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_by_id(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `replay_set_id` but received ''"):
            client.model_migration_replay_set.with_raw_response.get_by_id(
                "",
            )

    @parametrize
    def test_method_submit(self, client: Roark) -> None:
        model_migration_replay_set = client.model_migration_replay_set.submit(
            "replaySetId",
        )
        assert_matches_type(ModelMigrationReplaySetSubmitResponse, model_migration_replay_set, path=["response"])

    @parametrize
    def test_raw_response_submit(self, client: Roark) -> None:
        response = client.model_migration_replay_set.with_raw_response.submit(
            "replaySetId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration_replay_set = response.parse()
        assert_matches_type(ModelMigrationReplaySetSubmitResponse, model_migration_replay_set, path=["response"])

    @parametrize
    def test_streaming_response_submit(self, client: Roark) -> None:
        with client.model_migration_replay_set.with_streaming_response.submit(
            "replaySetId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration_replay_set = response.parse()
            assert_matches_type(ModelMigrationReplaySetSubmitResponse, model_migration_replay_set, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_submit(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `replay_set_id` but received ''"):
            client.model_migration_replay_set.with_raw_response.submit(
                "",
            )


class TestAsyncModelMigrationReplaySet:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncRoark) -> None:
        model_migration_replay_set = await async_client.model_migration_replay_set.create(
            byte_count=482113,
            name="name",
        )
        assert_matches_type(ModelMigrationReplaySetCreateResponse, model_migration_replay_set, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration_replay_set.with_raw_response.create(
            byte_count=482113,
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration_replay_set = await response.parse()
        assert_matches_type(ModelMigrationReplaySetCreateResponse, model_migration_replay_set, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration_replay_set.with_streaming_response.create(
            byte_count=482113,
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration_replay_set = await response.parse()
            assert_matches_type(ModelMigrationReplaySetCreateResponse, model_migration_replay_set, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list(self, async_client: AsyncRoark) -> None:
        model_migration_replay_set = await async_client.model_migration_replay_set.list()
        assert_matches_type(ModelMigrationReplaySetListResponse, model_migration_replay_set, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration_replay_set.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration_replay_set = await response.parse()
        assert_matches_type(ModelMigrationReplaySetListResponse, model_migration_replay_set, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration_replay_set.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration_replay_set = await response.parse()
            assert_matches_type(ModelMigrationReplaySetListResponse, model_migration_replay_set, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_by_id(self, async_client: AsyncRoark) -> None:
        model_migration_replay_set = await async_client.model_migration_replay_set.get_by_id(
            "replaySetId",
        )
        assert_matches_type(ModelMigrationReplaySetGetByIDResponse, model_migration_replay_set, path=["response"])

    @parametrize
    async def test_raw_response_get_by_id(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration_replay_set.with_raw_response.get_by_id(
            "replaySetId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration_replay_set = await response.parse()
        assert_matches_type(ModelMigrationReplaySetGetByIDResponse, model_migration_replay_set, path=["response"])

    @parametrize
    async def test_streaming_response_get_by_id(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration_replay_set.with_streaming_response.get_by_id(
            "replaySetId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration_replay_set = await response.parse()
            assert_matches_type(ModelMigrationReplaySetGetByIDResponse, model_migration_replay_set, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_by_id(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `replay_set_id` but received ''"):
            await async_client.model_migration_replay_set.with_raw_response.get_by_id(
                "",
            )

    @parametrize
    async def test_method_submit(self, async_client: AsyncRoark) -> None:
        model_migration_replay_set = await async_client.model_migration_replay_set.submit(
            "replaySetId",
        )
        assert_matches_type(ModelMigrationReplaySetSubmitResponse, model_migration_replay_set, path=["response"])

    @parametrize
    async def test_raw_response_submit(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration_replay_set.with_raw_response.submit(
            "replaySetId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration_replay_set = await response.parse()
        assert_matches_type(ModelMigrationReplaySetSubmitResponse, model_migration_replay_set, path=["response"])

    @parametrize
    async def test_streaming_response_submit(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration_replay_set.with_streaming_response.submit(
            "replaySetId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration_replay_set = await response.parse()
            assert_matches_type(ModelMigrationReplaySetSubmitResponse, model_migration_replay_set, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_submit(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `replay_set_id` but received ''"):
            await async_client.model_migration_replay_set.with_raw_response.submit(
                "",
            )

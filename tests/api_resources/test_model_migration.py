# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    ModelMigrationListResponse,
    ModelMigrationCancelResponse,
    ModelMigrationCreateResponse,
    ModelMigrationFinishResponse,
    ModelMigrationGetByIDResponse,
    ModelMigrationEstimateResponse,
    ModelMigrationListModelsResponse,
    ModelMigrationClearAnswerResponse,
    ModelMigrationContinueRunResponse,
    ModelMigrationGetDownloadResponse,
    ModelMigrationAnswerQuestionResponse,
    ModelMigrationUpdateSpendCapResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestModelMigration:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Roark) -> None:
        model_migration = client.model_migration.create(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            name="Move the payments agent",
            no_caller_details_confirmed=True,
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
            spend_cap_usd_micros=120000000,
        )
        assert_matches_type(ModelMigrationCreateResponse, model_migration, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Roark) -> None:
        model_migration = client.model_migration.create(
            candidates=[{"model": "gpt-5.1", "helper_reasoning_effort": "none", "reasoning_effort": "low"}],
            current_model="gpt-4.1",
            name="Move the payments agent",
            no_caller_details_confirmed=True,
            platform_answers={
                "api_family_may_change": "YES",
                "reasoning_effort_per_prompt": "YES",
                "handover_to_self": "CARRIES_ON",
            },
            replay_set_id="replaySetId",
            spend_cap_usd_micros=120000000,
            named_models=[{"model": "gpt-4.1", "recorded_name": "quillmere-prod-deployment"}],
            simulation_answers=[{"answer": "YES", "question_id": "questionId"}],
        )
        assert_matches_type(ModelMigrationCreateResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.create(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            name="Move the payments agent",
            no_caller_details_confirmed=True,
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
            spend_cap_usd_micros=120000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationCreateResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.create(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            name="Move the payments agent",
            no_caller_details_confirmed=True,
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
            spend_cap_usd_micros=120000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationCreateResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list(self, client: Roark) -> None:
        model_migration = client.model_migration.list()
        assert_matches_type(ModelMigrationListResponse, model_migration, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Roark) -> None:
        model_migration = client.model_migration.list(
            after="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            limit=20,
        )
        assert_matches_type(ModelMigrationListResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationListResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationListResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_answer_question(self, client: Roark) -> None:
        model_migration = client.model_migration.answer_question(
            question_id="questionId",
            migration_id="migrationId",
            result_version="resultVersion",
        )
        assert_matches_type(ModelMigrationAnswerQuestionResponse, model_migration, path=["response"])

    @parametrize
    def test_method_answer_question_with_all_params(self, client: Roark) -> None:
        model_migration = client.model_migration.answer_question(
            question_id="questionId",
            migration_id="migrationId",
            result_version="resultVersion",
            answer_id="refuse",
            confirmed_rerun_usd_micros=840000,
            note="note",
        )
        assert_matches_type(ModelMigrationAnswerQuestionResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_answer_question(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.answer_question(
            question_id="questionId",
            migration_id="migrationId",
            result_version="resultVersion",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationAnswerQuestionResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_answer_question(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.answer_question(
            question_id="questionId",
            migration_id="migrationId",
            result_version="resultVersion",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationAnswerQuestionResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_answer_question(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `question_id` but received ''"):
            client.model_migration.with_raw_response.answer_question(
                question_id="",
                migration_id="migrationId",
                result_version="resultVersion",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            client.model_migration.with_raw_response.answer_question(
                question_id="questionId",
                migration_id="",
                result_version="resultVersion",
            )

    @parametrize
    def test_method_cancel(self, client: Roark) -> None:
        model_migration = client.model_migration.cancel(
            "migrationId",
        )
        assert_matches_type(ModelMigrationCancelResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_cancel(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.cancel(
            "migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationCancelResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_cancel(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.cancel(
            "migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationCancelResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_cancel(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            client.model_migration.with_raw_response.cancel(
                "",
            )

    @parametrize
    def test_method_clear_answer(self, client: Roark) -> None:
        model_migration = client.model_migration.clear_answer(
            "questionId",
            migration_id="migrationId",
        )
        assert_matches_type(ModelMigrationClearAnswerResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_clear_answer(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.clear_answer(
            "questionId",
            migration_id="migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationClearAnswerResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_clear_answer(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.clear_answer(
            "questionId",
            migration_id="migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationClearAnswerResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_clear_answer(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `question_id` but received ''"):
            client.model_migration.with_raw_response.clear_answer(
                "",
                migration_id="migrationId",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            client.model_migration.with_raw_response.clear_answer(
                "questionId",
                migration_id="",
            )

    @parametrize
    def test_method_continue_run(self, client: Roark) -> None:
        model_migration = client.model_migration.continue_run(
            migration_id="migrationId",
        )
        assert_matches_type(ModelMigrationContinueRunResponse, model_migration, path=["response"])

    @parametrize
    def test_method_continue_run_with_all_params(self, client: Roark) -> None:
        model_migration = client.model_migration.continue_run(
            migration_id="migrationId",
            spend_cap_usd_micros=150000000,
        )
        assert_matches_type(ModelMigrationContinueRunResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_continue_run(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.continue_run(
            migration_id="migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationContinueRunResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_continue_run(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.continue_run(
            migration_id="migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationContinueRunResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_continue_run(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            client.model_migration.with_raw_response.continue_run(
                migration_id="",
            )

    @parametrize
    def test_method_estimate(self, client: Roark) -> None:
        model_migration = client.model_migration.estimate(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
        )
        assert_matches_type(ModelMigrationEstimateResponse, model_migration, path=["response"])

    @parametrize
    def test_method_estimate_with_all_params(self, client: Roark) -> None:
        model_migration = client.model_migration.estimate(
            candidates=[{"model": "gpt-5.1", "helper_reasoning_effort": "none", "reasoning_effort": "low"}],
            current_model="gpt-4.1",
            platform_answers={
                "api_family_may_change": "YES",
                "reasoning_effort_per_prompt": "YES",
                "handover_to_self": "CARRIES_ON",
            },
            replay_set_id="replaySetId",
            named_models=[{"model": "gpt-4.1", "recorded_name": "quillmere-prod-deployment"}],
        )
        assert_matches_type(ModelMigrationEstimateResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_estimate(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.estimate(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationEstimateResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_estimate(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.estimate(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationEstimateResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_finish(self, client: Roark) -> None:
        model_migration = client.model_migration.finish(
            "migrationId",
        )
        assert_matches_type(ModelMigrationFinishResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_finish(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.finish(
            "migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationFinishResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_finish(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.finish(
            "migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationFinishResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_finish(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            client.model_migration.with_raw_response.finish(
                "",
            )

    @parametrize
    def test_method_get_by_id(self, client: Roark) -> None:
        model_migration = client.model_migration.get_by_id(
            "migrationId",
        )
        assert_matches_type(ModelMigrationGetByIDResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_get_by_id(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.get_by_id(
            "migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationGetByIDResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_get_by_id(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.get_by_id(
            "migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationGetByIDResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_by_id(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            client.model_migration.with_raw_response.get_by_id(
                "",
            )

    @parametrize
    def test_method_get_download(self, client: Roark) -> None:
        model_migration = client.model_migration.get_download(
            "PROMPTS",
            migration_id="migrationId",
        )
        assert_matches_type(ModelMigrationGetDownloadResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_get_download(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.get_download(
            "PROMPTS",
            migration_id="migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationGetDownloadResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_get_download(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.get_download(
            "PROMPTS",
            migration_id="migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationGetDownloadResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_download(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind` but received ''"):
            client.model_migration.with_raw_response.get_download(
                "",
                migration_id="migrationId",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            client.model_migration.with_raw_response.get_download(
                "PROMPTS",
                migration_id="",
            )

    @parametrize
    def test_method_list_models(self, client: Roark) -> None:
        model_migration = client.model_migration.list_models()
        assert_matches_type(ModelMigrationListModelsResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_list_models(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.list_models()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationListModelsResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_list_models(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.list_models() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationListModelsResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_update_spend_cap(self, client: Roark) -> None:
        model_migration = client.model_migration.update_spend_cap(
            migration_id="migrationId",
            spend_cap_usd_micros=150000000,
        )
        assert_matches_type(ModelMigrationUpdateSpendCapResponse, model_migration, path=["response"])

    @parametrize
    def test_raw_response_update_spend_cap(self, client: Roark) -> None:
        response = client.model_migration.with_raw_response.update_spend_cap(
            migration_id="migrationId",
            spend_cap_usd_micros=150000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = response.parse()
        assert_matches_type(ModelMigrationUpdateSpendCapResponse, model_migration, path=["response"])

    @parametrize
    def test_streaming_response_update_spend_cap(self, client: Roark) -> None:
        with client.model_migration.with_streaming_response.update_spend_cap(
            migration_id="migrationId",
            spend_cap_usd_micros=150000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = response.parse()
            assert_matches_type(ModelMigrationUpdateSpendCapResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_spend_cap(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            client.model_migration.with_raw_response.update_spend_cap(
                migration_id="",
                spend_cap_usd_micros=150000000,
            )


class TestAsyncModelMigration:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.create(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            name="Move the payments agent",
            no_caller_details_confirmed=True,
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
            spend_cap_usd_micros=120000000,
        )
        assert_matches_type(ModelMigrationCreateResponse, model_migration, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.create(
            candidates=[{"model": "gpt-5.1", "helper_reasoning_effort": "none", "reasoning_effort": "low"}],
            current_model="gpt-4.1",
            name="Move the payments agent",
            no_caller_details_confirmed=True,
            platform_answers={
                "api_family_may_change": "YES",
                "reasoning_effort_per_prompt": "YES",
                "handover_to_self": "CARRIES_ON",
            },
            replay_set_id="replaySetId",
            spend_cap_usd_micros=120000000,
            named_models=[{"model": "gpt-4.1", "recorded_name": "quillmere-prod-deployment"}],
            simulation_answers=[{"answer": "YES", "question_id": "questionId"}],
        )
        assert_matches_type(ModelMigrationCreateResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.create(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            name="Move the payments agent",
            no_caller_details_confirmed=True,
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
            spend_cap_usd_micros=120000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationCreateResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.create(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            name="Move the payments agent",
            no_caller_details_confirmed=True,
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
            spend_cap_usd_micros=120000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationCreateResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.list()
        assert_matches_type(ModelMigrationListResponse, model_migration, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.list(
            after="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            limit=20,
        )
        assert_matches_type(ModelMigrationListResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationListResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationListResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_answer_question(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.answer_question(
            question_id="questionId",
            migration_id="migrationId",
            result_version="resultVersion",
        )
        assert_matches_type(ModelMigrationAnswerQuestionResponse, model_migration, path=["response"])

    @parametrize
    async def test_method_answer_question_with_all_params(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.answer_question(
            question_id="questionId",
            migration_id="migrationId",
            result_version="resultVersion",
            answer_id="refuse",
            confirmed_rerun_usd_micros=840000,
            note="note",
        )
        assert_matches_type(ModelMigrationAnswerQuestionResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_answer_question(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.answer_question(
            question_id="questionId",
            migration_id="migrationId",
            result_version="resultVersion",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationAnswerQuestionResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_answer_question(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.answer_question(
            question_id="questionId",
            migration_id="migrationId",
            result_version="resultVersion",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationAnswerQuestionResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_answer_question(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `question_id` but received ''"):
            await async_client.model_migration.with_raw_response.answer_question(
                question_id="",
                migration_id="migrationId",
                result_version="resultVersion",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            await async_client.model_migration.with_raw_response.answer_question(
                question_id="questionId",
                migration_id="",
                result_version="resultVersion",
            )

    @parametrize
    async def test_method_cancel(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.cancel(
            "migrationId",
        )
        assert_matches_type(ModelMigrationCancelResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_cancel(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.cancel(
            "migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationCancelResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_cancel(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.cancel(
            "migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationCancelResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_cancel(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            await async_client.model_migration.with_raw_response.cancel(
                "",
            )

    @parametrize
    async def test_method_clear_answer(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.clear_answer(
            "questionId",
            migration_id="migrationId",
        )
        assert_matches_type(ModelMigrationClearAnswerResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_clear_answer(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.clear_answer(
            "questionId",
            migration_id="migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationClearAnswerResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_clear_answer(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.clear_answer(
            "questionId",
            migration_id="migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationClearAnswerResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_clear_answer(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `question_id` but received ''"):
            await async_client.model_migration.with_raw_response.clear_answer(
                "",
                migration_id="migrationId",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            await async_client.model_migration.with_raw_response.clear_answer(
                "questionId",
                migration_id="",
            )

    @parametrize
    async def test_method_continue_run(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.continue_run(
            migration_id="migrationId",
        )
        assert_matches_type(ModelMigrationContinueRunResponse, model_migration, path=["response"])

    @parametrize
    async def test_method_continue_run_with_all_params(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.continue_run(
            migration_id="migrationId",
            spend_cap_usd_micros=150000000,
        )
        assert_matches_type(ModelMigrationContinueRunResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_continue_run(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.continue_run(
            migration_id="migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationContinueRunResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_continue_run(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.continue_run(
            migration_id="migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationContinueRunResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_continue_run(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            await async_client.model_migration.with_raw_response.continue_run(
                migration_id="",
            )

    @parametrize
    async def test_method_estimate(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.estimate(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
        )
        assert_matches_type(ModelMigrationEstimateResponse, model_migration, path=["response"])

    @parametrize
    async def test_method_estimate_with_all_params(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.estimate(
            candidates=[{"model": "gpt-5.1", "helper_reasoning_effort": "none", "reasoning_effort": "low"}],
            current_model="gpt-4.1",
            platform_answers={
                "api_family_may_change": "YES",
                "reasoning_effort_per_prompt": "YES",
                "handover_to_self": "CARRIES_ON",
            },
            replay_set_id="replaySetId",
            named_models=[{"model": "gpt-4.1", "recorded_name": "quillmere-prod-deployment"}],
        )
        assert_matches_type(ModelMigrationEstimateResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_estimate(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.estimate(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationEstimateResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_estimate(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.estimate(
            candidates=[{"model": "gpt-5.1"}],
            current_model="gpt-4.1",
            platform_answers={"api_family_may_change": "YES", "reasoning_effort_per_prompt": "YES"},
            replay_set_id="replaySetId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationEstimateResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_finish(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.finish(
            "migrationId",
        )
        assert_matches_type(ModelMigrationFinishResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_finish(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.finish(
            "migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationFinishResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_finish(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.finish(
            "migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationFinishResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_finish(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            await async_client.model_migration.with_raw_response.finish(
                "",
            )

    @parametrize
    async def test_method_get_by_id(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.get_by_id(
            "migrationId",
        )
        assert_matches_type(ModelMigrationGetByIDResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_get_by_id(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.get_by_id(
            "migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationGetByIDResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_get_by_id(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.get_by_id(
            "migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationGetByIDResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_by_id(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            await async_client.model_migration.with_raw_response.get_by_id(
                "",
            )

    @parametrize
    async def test_method_get_download(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.get_download(
            "PROMPTS",
            migration_id="migrationId",
        )
        assert_matches_type(ModelMigrationGetDownloadResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_get_download(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.get_download(
            "PROMPTS",
            migration_id="migrationId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationGetDownloadResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_get_download(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.get_download(
            "PROMPTS",
            migration_id="migrationId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationGetDownloadResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_download(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind` but received ''"):
            await async_client.model_migration.with_raw_response.get_download(
                "",
                migration_id="migrationId",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            await async_client.model_migration.with_raw_response.get_download(
                "PROMPTS",
                migration_id="",
            )

    @parametrize
    async def test_method_list_models(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.list_models()
        assert_matches_type(ModelMigrationListModelsResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_list_models(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.list_models()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationListModelsResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_list_models(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.list_models() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationListModelsResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_update_spend_cap(self, async_client: AsyncRoark) -> None:
        model_migration = await async_client.model_migration.update_spend_cap(
            migration_id="migrationId",
            spend_cap_usd_micros=150000000,
        )
        assert_matches_type(ModelMigrationUpdateSpendCapResponse, model_migration, path=["response"])

    @parametrize
    async def test_raw_response_update_spend_cap(self, async_client: AsyncRoark) -> None:
        response = await async_client.model_migration.with_raw_response.update_spend_cap(
            migration_id="migrationId",
            spend_cap_usd_micros=150000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_migration = await response.parse()
        assert_matches_type(ModelMigrationUpdateSpendCapResponse, model_migration, path=["response"])

    @parametrize
    async def test_streaming_response_update_spend_cap(self, async_client: AsyncRoark) -> None:
        async with async_client.model_migration.with_streaming_response.update_spend_cap(
            migration_id="migrationId",
            spend_cap_usd_micros=150000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_migration = await response.parse()
            assert_matches_type(ModelMigrationUpdateSpendCapResponse, model_migration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_spend_cap(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `migration_id` but received ''"):
            await async_client.model_migration.with_raw_response.update_spend_cap(
                migration_id="",
                spend_cap_usd_micros=150000000,
            )

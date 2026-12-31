# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    SimulationAutoOptimizationListResponse,
    SimulationAutoOptimizationStartResponse,
    SimulationAutoOptimizationCancelResponse,
    SimulationAutoOptimizationGetByIDResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSimulationAutoOptimization:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.list()
        assert_matches_type(SimulationAutoOptimizationListResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.list(
            after="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            limit=1,
            simulation_run_plan_job_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            status="RUNNING",
        )
        assert_matches_type(SimulationAutoOptimizationListResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Roark) -> None:
        response = client.simulation_auto_optimization.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = response.parse()
        assert_matches_type(SimulationAutoOptimizationListResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Roark) -> None:
        with client.simulation_auto_optimization.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = response.parse()
            assert_matches_type(SimulationAutoOptimizationListResponse, simulation_auto_optimization, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_cancel(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.cancel(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(SimulationAutoOptimizationCancelResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_raw_response_cancel(self, client: Roark) -> None:
        response = client.simulation_auto_optimization.with_raw_response.cancel(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = response.parse()
        assert_matches_type(SimulationAutoOptimizationCancelResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_streaming_response_cancel(self, client: Roark) -> None:
        with client.simulation_auto_optimization.with_streaming_response.cancel(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = response.parse()
            assert_matches_type(
                SimulationAutoOptimizationCancelResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_cancel(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `auto_optimization_id` but received ''"):
            client.simulation_auto_optimization.with_raw_response.cancel(
                "",
            )

    @parametrize
    def test_method_get_by_id(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(SimulationAutoOptimizationGetByIDResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_raw_response_get_by_id(self, client: Roark) -> None:
        response = client.simulation_auto_optimization.with_raw_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = response.parse()
        assert_matches_type(SimulationAutoOptimizationGetByIDResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_streaming_response_get_by_id(self, client: Roark) -> None:
        with client.simulation_auto_optimization.with_streaming_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = response.parse()
            assert_matches_type(
                SimulationAutoOptimizationGetByIDResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_by_id(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `auto_optimization_id` but received ''"):
            client.simulation_auto_optimization.with_raw_response.get_by_id(
                "",
            )

    @parametrize
    def test_method_start_overload_1(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.start(
            max_rounds=4,
            plan={
                "agent_endpoints": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "direction": "INBOUND",
                "max_simulation_duration_seconds": 300,
            },
            spend_cap_usd_micros=50000000,
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_method_start_with_all_params_overload_1(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.start(
            max_rounds=4,
            plan={
                "agent_endpoints": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "direction": "INBOUND",
                "max_simulation_duration_seconds": 300,
                "calls_per_second": 0.5,
                "comparison_baseline": "NONE",
                "comparison_property": "BACKGROUND_NOISE",
                "comparison_values": [
                    "NONE",
                    {"value": "OFFICE", "background_noise_volume": 0.6},
                    {"value": "DRIVING", "background_noise_volume": 0.7},
                    {"value": "DRIVING", "background_noise_volume": 1},
                ],
                "description": "A run plan for testing inbound calls",
                "end_call_phrases": ["goodbye"],
                "end_call_reasons": ["Order has been confirmed by the agent"],
                "enrich_with_live_conversation": False,
                "execution_mode": "PARALLEL",
                "flow_sequences": [
                    {
                        "name": "Book, modify, cancel",
                        "steps": [
                            {
                                "edge_case": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "slug": "x"},
                                "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "slug": "x",
                                "variables": {"account_number": "10042"},
                            },
                            {
                                "edge_case": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "slug": "x"},
                                "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "slug": "x",
                                "variables": {"account_number": "10042"},
                            },
                        ],
                        "customers": [
                            {
                                "persona_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "label": "Emma Johnson",
                                "variables": {"account_number": "10042"},
                            }
                        ],
                        "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "iteration_count": 1,
                        "on_step_failure": "STOP",
                        "wait_between_steps_seconds": 30,
                    }
                ],
                "flows": [
                    {
                        "edge_cases": "ALL",
                        "environment_override_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "happy_path": True,
                        "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "overrides": [
                            {"property": "ACCENT", "value": "IN"},
                            {"property": "BACKGROUND_NOISE", "value": "TRAIN"},
                        ],
                        "persona_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "persona_override_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "slug": "sf-prompt-injection",
                        "variables": {"customer_name": "John Doe", "appointment_date": "2024-02-15"},
                    }
                ],
                "include_automatic_metrics": True,
                "include_flow_metrics": True,
                "iteration_count": 1,
                "max_concurrent_jobs": 5,
                "max_invalidated_retries": 2,
                "max_no_response_retries": 0,
                "metrics": [
                    {
                        "conversation_source": "SIMULATED",
                        "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "metric_id": "x",
                        "min_pass_rate": 80,
                        "runs_on_flows": "SYSTEM",
                        "settings": {
                            "pronunciation": {"list_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "strictness": "STRICT"}
                        },
                        "slug": "x",
                    }
                ],
                "name": "Billing regression",
                "no_response_retry_backoff_seconds": 90,
                "personas": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "ramp_up_seconds": 60,
                "scenarios": [
                    {
                        "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "variables": {"customer_name": "John Doe", "appointment_date": "2024-02-15"},
                    }
                ],
                "silence_timeout_seconds": 30,
            },
            spend_cap_usd_micros=50000000,
            capabilities=["ADD_METRICS", "EDIT_METRICS"],
            save_as_plan=True,
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_raw_response_start_overload_1(self, client: Roark) -> None:
        response = client.simulation_auto_optimization.with_raw_response.start(
            max_rounds=4,
            plan={
                "agent_endpoints": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "direction": "INBOUND",
                "max_simulation_duration_seconds": 300,
            },
            spend_cap_usd_micros=50000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = response.parse()
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_streaming_response_start_overload_1(self, client: Roark) -> None:
        with client.simulation_auto_optimization.with_streaming_response.start(
            max_rounds=4,
            plan={
                "agent_endpoints": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "direction": "INBOUND",
                "max_simulation_duration_seconds": 300,
            },
            spend_cap_usd_micros=50000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = response.parse()
            assert_matches_type(
                SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_start_overload_2(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.start(
            max_rounds=4,
            plan_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_cap_usd_micros=50000000,
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_method_start_with_all_params_overload_2(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.start(
            max_rounds=4,
            plan_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_cap_usd_micros=50000000,
            capabilities=["ADD_METRICS", "EDIT_METRICS"],
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_raw_response_start_overload_2(self, client: Roark) -> None:
        response = client.simulation_auto_optimization.with_raw_response.start(
            max_rounds=4,
            plan_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_cap_usd_micros=50000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = response.parse()
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_streaming_response_start_overload_2(self, client: Roark) -> None:
        with client.simulation_auto_optimization.with_streaming_response.start(
            max_rounds=4,
            plan_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_cap_usd_micros=50000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = response.parse()
            assert_matches_type(
                SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_start_overload_3(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.start(
            max_rounds=4,
            plan_config_key="simulationPlan/nightly-screener-suite",
            spend_cap_usd_micros=50000000,
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_method_start_with_all_params_overload_3(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.start(
            max_rounds=4,
            plan_config_key="simulationPlan/nightly-screener-suite",
            spend_cap_usd_micros=50000000,
            capabilities=["ADD_METRICS", "EDIT_METRICS"],
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_raw_response_start_overload_3(self, client: Roark) -> None:
        response = client.simulation_auto_optimization.with_raw_response.start(
            max_rounds=4,
            plan_config_key="simulationPlan/nightly-screener-suite",
            spend_cap_usd_micros=50000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = response.parse()
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_streaming_response_start_overload_3(self, client: Roark) -> None:
        with client.simulation_auto_optimization.with_streaming_response.start(
            max_rounds=4,
            plan_config_key="simulationPlan/nightly-screener-suite",
            spend_cap_usd_micros=50000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = response.parse()
            assert_matches_type(
                SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_start_overload_4(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.start(
            agent_endpoints=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
            direction="INBOUND",
            max_rounds=4,
            spend_cap_usd_micros=50000000,
            template="health-check",
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_method_start_with_all_params_overload_4(self, client: Roark) -> None:
        simulation_auto_optimization = client.simulation_auto_optimization.start(
            agent_endpoints=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
            direction="INBOUND",
            max_rounds=4,
            spend_cap_usd_micros=50000000,
            template="health-check",
            additional_metrics=[{"slug": "call_ended_prematurely"}],
            calls_per_second=0.5,
            capabilities=["ADD_METRICS", "EDIT_METRICS"],
            code_switching=True,
            comparison_baseline="US",
            comparison_values=["US", "GB", "IN"],
            end_call_phrases=["goodbye"],
            end_call_reasons=["Order has been confirmed by the agent"],
            enrich_with_live_conversation=False,
            environment_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            execution_mode="PARALLEL",
            flow_sequences=[
                {
                    "name": "Book, modify, cancel",
                    "steps": [
                        {
                            "edge_case": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "slug": "x"},
                            "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "slug": "x",
                            "variables": {"account_number": "10042"},
                        },
                        {
                            "edge_case": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "slug": "x"},
                            "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "slug": "x",
                            "variables": {"account_number": "10042"},
                        },
                    ],
                    "customers": [
                        {
                            "persona_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "label": "Emma Johnson",
                            "variables": {"account_number": "10042"},
                        }
                    ],
                    "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "iteration_count": 1,
                    "on_step_failure": "STOP",
                    "wait_between_steps_seconds": 30,
                }
            ],
            flows=[
                {"slug": "sf-prompt-injection", "edge_cases": [{"slug": "data-embedded-injection"}]},
                {"id": "3a1d5e7c-9b2f-4a6d-8c31-5f7e9d0a2b4c", "happy_path": True},
            ],
            iteration_count=6,
            knowledge_base_document_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            languages=["es", "fr"],
            max_concurrent_jobs=5,
            max_invalidated_retries=2,
            max_no_response_retries=0,
            max_simulation_duration_seconds=1,
            name="x",
            no_response_retry_backoff_seconds=90,
            persona_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            questions=[{"ask": "What are your holiday hours?", "expect": "We're closed on public holidays."}],
            ramp_up_seconds=60,
            save_as_plan=True,
            screening_expected_responses="x",
            silence_timeout_seconds=30,
            tool_definition_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            voicemail_expected_script="x",
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_raw_response_start_overload_4(self, client: Roark) -> None:
        response = client.simulation_auto_optimization.with_raw_response.start(
            agent_endpoints=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
            direction="INBOUND",
            max_rounds=4,
            spend_cap_usd_micros=50000000,
            template="health-check",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = response.parse()
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    def test_streaming_response_start_overload_4(self, client: Roark) -> None:
        with client.simulation_auto_optimization.with_streaming_response.start(
            agent_endpoints=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
            direction="INBOUND",
            max_rounds=4,
            spend_cap_usd_micros=50000000,
            template="health-check",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = response.parse()
            assert_matches_type(
                SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True


class TestAsyncSimulationAutoOptimization:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.list()
        assert_matches_type(SimulationAutoOptimizationListResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.list(
            after="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            limit=1,
            simulation_run_plan_job_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            status="RUNNING",
        )
        assert_matches_type(SimulationAutoOptimizationListResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRoark) -> None:
        response = await async_client.simulation_auto_optimization.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = await response.parse()
        assert_matches_type(SimulationAutoOptimizationListResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRoark) -> None:
        async with async_client.simulation_auto_optimization.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = await response.parse()
            assert_matches_type(SimulationAutoOptimizationListResponse, simulation_auto_optimization, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_cancel(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.cancel(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(SimulationAutoOptimizationCancelResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_raw_response_cancel(self, async_client: AsyncRoark) -> None:
        response = await async_client.simulation_auto_optimization.with_raw_response.cancel(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = await response.parse()
        assert_matches_type(SimulationAutoOptimizationCancelResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_streaming_response_cancel(self, async_client: AsyncRoark) -> None:
        async with async_client.simulation_auto_optimization.with_streaming_response.cancel(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = await response.parse()
            assert_matches_type(
                SimulationAutoOptimizationCancelResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_cancel(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `auto_optimization_id` but received ''"):
            await async_client.simulation_auto_optimization.with_raw_response.cancel(
                "",
            )

    @parametrize
    async def test_method_get_by_id(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(SimulationAutoOptimizationGetByIDResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_raw_response_get_by_id(self, async_client: AsyncRoark) -> None:
        response = await async_client.simulation_auto_optimization.with_raw_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = await response.parse()
        assert_matches_type(SimulationAutoOptimizationGetByIDResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_streaming_response_get_by_id(self, async_client: AsyncRoark) -> None:
        async with async_client.simulation_auto_optimization.with_streaming_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = await response.parse()
            assert_matches_type(
                SimulationAutoOptimizationGetByIDResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_by_id(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `auto_optimization_id` but received ''"):
            await async_client.simulation_auto_optimization.with_raw_response.get_by_id(
                "",
            )

    @parametrize
    async def test_method_start_overload_1(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.start(
            max_rounds=4,
            plan={
                "agent_endpoints": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "direction": "INBOUND",
                "max_simulation_duration_seconds": 300,
            },
            spend_cap_usd_micros=50000000,
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_method_start_with_all_params_overload_1(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.start(
            max_rounds=4,
            plan={
                "agent_endpoints": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "direction": "INBOUND",
                "max_simulation_duration_seconds": 300,
                "calls_per_second": 0.5,
                "comparison_baseline": "NONE",
                "comparison_property": "BACKGROUND_NOISE",
                "comparison_values": [
                    "NONE",
                    {"value": "OFFICE", "background_noise_volume": 0.6},
                    {"value": "DRIVING", "background_noise_volume": 0.7},
                    {"value": "DRIVING", "background_noise_volume": 1},
                ],
                "description": "A run plan for testing inbound calls",
                "end_call_phrases": ["goodbye"],
                "end_call_reasons": ["Order has been confirmed by the agent"],
                "enrich_with_live_conversation": False,
                "execution_mode": "PARALLEL",
                "flow_sequences": [
                    {
                        "name": "Book, modify, cancel",
                        "steps": [
                            {
                                "edge_case": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "slug": "x"},
                                "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "slug": "x",
                                "variables": {"account_number": "10042"},
                            },
                            {
                                "edge_case": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "slug": "x"},
                                "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "slug": "x",
                                "variables": {"account_number": "10042"},
                            },
                        ],
                        "customers": [
                            {
                                "persona_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "label": "Emma Johnson",
                                "variables": {"account_number": "10042"},
                            }
                        ],
                        "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "iteration_count": 1,
                        "on_step_failure": "STOP",
                        "wait_between_steps_seconds": 30,
                    }
                ],
                "flows": [
                    {
                        "edge_cases": "ALL",
                        "environment_override_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "happy_path": True,
                        "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "overrides": [
                            {"property": "ACCENT", "value": "IN"},
                            {"property": "BACKGROUND_NOISE", "value": "TRAIN"},
                        ],
                        "persona_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "persona_override_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "slug": "sf-prompt-injection",
                        "variables": {"customer_name": "John Doe", "appointment_date": "2024-02-15"},
                    }
                ],
                "include_automatic_metrics": True,
                "include_flow_metrics": True,
                "iteration_count": 1,
                "max_concurrent_jobs": 5,
                "max_invalidated_retries": 2,
                "max_no_response_retries": 0,
                "metrics": [
                    {
                        "conversation_source": "SIMULATED",
                        "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "metric_id": "x",
                        "min_pass_rate": 80,
                        "runs_on_flows": "SYSTEM",
                        "settings": {
                            "pronunciation": {"list_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "strictness": "STRICT"}
                        },
                        "slug": "x",
                    }
                ],
                "name": "Billing regression",
                "no_response_retry_backoff_seconds": 90,
                "personas": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "ramp_up_seconds": 60,
                "scenarios": [
                    {
                        "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "variables": {"customer_name": "John Doe", "appointment_date": "2024-02-15"},
                    }
                ],
                "silence_timeout_seconds": 30,
            },
            spend_cap_usd_micros=50000000,
            capabilities=["ADD_METRICS", "EDIT_METRICS"],
            save_as_plan=True,
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_raw_response_start_overload_1(self, async_client: AsyncRoark) -> None:
        response = await async_client.simulation_auto_optimization.with_raw_response.start(
            max_rounds=4,
            plan={
                "agent_endpoints": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "direction": "INBOUND",
                "max_simulation_duration_seconds": 300,
            },
            spend_cap_usd_micros=50000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = await response.parse()
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_streaming_response_start_overload_1(self, async_client: AsyncRoark) -> None:
        async with async_client.simulation_auto_optimization.with_streaming_response.start(
            max_rounds=4,
            plan={
                "agent_endpoints": [{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                "direction": "INBOUND",
                "max_simulation_duration_seconds": 300,
            },
            spend_cap_usd_micros=50000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = await response.parse()
            assert_matches_type(
                SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_start_overload_2(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.start(
            max_rounds=4,
            plan_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_cap_usd_micros=50000000,
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_method_start_with_all_params_overload_2(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.start(
            max_rounds=4,
            plan_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_cap_usd_micros=50000000,
            capabilities=["ADD_METRICS", "EDIT_METRICS"],
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_raw_response_start_overload_2(self, async_client: AsyncRoark) -> None:
        response = await async_client.simulation_auto_optimization.with_raw_response.start(
            max_rounds=4,
            plan_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_cap_usd_micros=50000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = await response.parse()
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_streaming_response_start_overload_2(self, async_client: AsyncRoark) -> None:
        async with async_client.simulation_auto_optimization.with_streaming_response.start(
            max_rounds=4,
            plan_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_cap_usd_micros=50000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = await response.parse()
            assert_matches_type(
                SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_start_overload_3(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.start(
            max_rounds=4,
            plan_config_key="simulationPlan/nightly-screener-suite",
            spend_cap_usd_micros=50000000,
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_method_start_with_all_params_overload_3(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.start(
            max_rounds=4,
            plan_config_key="simulationPlan/nightly-screener-suite",
            spend_cap_usd_micros=50000000,
            capabilities=["ADD_METRICS", "EDIT_METRICS"],
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_raw_response_start_overload_3(self, async_client: AsyncRoark) -> None:
        response = await async_client.simulation_auto_optimization.with_raw_response.start(
            max_rounds=4,
            plan_config_key="simulationPlan/nightly-screener-suite",
            spend_cap_usd_micros=50000000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = await response.parse()
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_streaming_response_start_overload_3(self, async_client: AsyncRoark) -> None:
        async with async_client.simulation_auto_optimization.with_streaming_response.start(
            max_rounds=4,
            plan_config_key="simulationPlan/nightly-screener-suite",
            spend_cap_usd_micros=50000000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = await response.parse()
            assert_matches_type(
                SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_start_overload_4(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.start(
            agent_endpoints=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
            direction="INBOUND",
            max_rounds=4,
            spend_cap_usd_micros=50000000,
            template="health-check",
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_method_start_with_all_params_overload_4(self, async_client: AsyncRoark) -> None:
        simulation_auto_optimization = await async_client.simulation_auto_optimization.start(
            agent_endpoints=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
            direction="INBOUND",
            max_rounds=4,
            spend_cap_usd_micros=50000000,
            template="health-check",
            additional_metrics=[{"slug": "call_ended_prematurely"}],
            calls_per_second=0.5,
            capabilities=["ADD_METRICS", "EDIT_METRICS"],
            code_switching=True,
            comparison_baseline="US",
            comparison_values=["US", "GB", "IN"],
            end_call_phrases=["goodbye"],
            end_call_reasons=["Order has been confirmed by the agent"],
            enrich_with_live_conversation=False,
            environment_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            execution_mode="PARALLEL",
            flow_sequences=[
                {
                    "name": "Book, modify, cancel",
                    "steps": [
                        {
                            "edge_case": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "slug": "x"},
                            "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "slug": "x",
                            "variables": {"account_number": "10042"},
                        },
                        {
                            "edge_case": {"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "slug": "x"},
                            "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "slug": "x",
                            "variables": {"account_number": "10042"},
                        },
                    ],
                    "customers": [
                        {
                            "persona_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "label": "Emma Johnson",
                            "variables": {"account_number": "10042"},
                        }
                    ],
                    "id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "iteration_count": 1,
                    "on_step_failure": "STOP",
                    "wait_between_steps_seconds": 30,
                }
            ],
            flows=[
                {"slug": "sf-prompt-injection", "edge_cases": [{"slug": "data-embedded-injection"}]},
                {"id": "3a1d5e7c-9b2f-4a6d-8c31-5f7e9d0a2b4c", "happy_path": True},
            ],
            iteration_count=6,
            knowledge_base_document_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            languages=["es", "fr"],
            max_concurrent_jobs=5,
            max_invalidated_retries=2,
            max_no_response_retries=0,
            max_simulation_duration_seconds=1,
            name="x",
            no_response_retry_backoff_seconds=90,
            persona_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            questions=[{"ask": "What are your holiday hours?", "expect": "We're closed on public holidays."}],
            ramp_up_seconds=60,
            save_as_plan=True,
            screening_expected_responses="x",
            silence_timeout_seconds=30,
            tool_definition_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            voicemail_expected_script="x",
        )
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_raw_response_start_overload_4(self, async_client: AsyncRoark) -> None:
        response = await async_client.simulation_auto_optimization.with_raw_response.start(
            agent_endpoints=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
            direction="INBOUND",
            max_rounds=4,
            spend_cap_usd_micros=50000000,
            template="health-check",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        simulation_auto_optimization = await response.parse()
        assert_matches_type(SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"])

    @parametrize
    async def test_streaming_response_start_overload_4(self, async_client: AsyncRoark) -> None:
        async with async_client.simulation_auto_optimization.with_streaming_response.start(
            agent_endpoints=[{"id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
            direction="INBOUND",
            max_rounds=4,
            spend_cap_usd_micros=50000000,
            template="health-check",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            simulation_auto_optimization = await response.parse()
            assert_matches_type(
                SimulationAutoOptimizationStartResponse, simulation_auto_optimization, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

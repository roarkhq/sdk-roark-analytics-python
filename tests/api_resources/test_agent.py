# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    AgentListResponse,
    AgentCreateResponse,
    AgentDeleteResponse,
    AgentUpdateResponse,
    AgentGetByIDResponse,
    AgentListOptionsResponse,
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
            greeting="x",
            industry="HEALTHCARE",
            industry_description="industryDescription",
            job_description="x",
            knowledge_bases=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            language="xx",
            llm={"model": "x", "provider": "OPENAI"},
            modalities=["voice"],
            prompt="x",
            provider="roark",
            set_up_metrics=True,
            set_up_tests=True,
            settings={
                "background_noise": "NONE",
                "background_noise_url": "https://example.com",
                "background_noise_volume": 0,
                "call_max_duration_seconds": 30,
                "call_silence_timeout_seconds": 5,
                "chat_inactivity_timeout_seconds": 60,
                "chat_max_duration_seconds": 30,
                "device_tool_source": "AGENT",
                "end_call_goodbye_message": "x",
                "end_call_goodbye_mode": "MODEL_DECIDES",
                "end_detection_phrases": ["x"],
                "end_detection_reasons": ["x"],
                "first_message": "x",
                "first_message_audio_url": "https://example.com",
                "first_message_mode": "SPEAK_TEXT",
                "idle_max_count": 1,
                "idle_messages": ["x"],
                "idle_timeout_seconds": 1,
                "interruption_mode": "ALLOW",
                "knowledge_bases": [
                    {
                        "knowledge_base_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "pinned_content_hash": "pinnedContentHash",
                    }
                ],
                "language": "xx",
                "modalities": ["voice"],
                "sub_agents": [
                    {
                        "handoffs": [
                            {"description": "x", "history": "SHARED", "note": "x", "once": True, "to": "main"}
                        ],
                        "is_initial": True,
                        "key": "main",
                        "model_configs": [
                            {
                                "llm": [{"model": "x", "provider": "OPENAI", "max_tokens": 1, "temperature": 0}],
                                "stt": [
                                    {
                                        "model": "x",
                                        "provider": "DEEPGRAM",
                                        "endpointing_ms": 10,
                                        "keyterms": ["x"],
                                        "smart_format": True,
                                        "turn_detection": "pipeline",
                                    }
                                ],
                                "tts": [
                                    {
                                        "model": "x",
                                        "provider": "CARTESIA",
                                        "voice_id": "x",
                                        "similarity_boost": 0,
                                        "speed": 0.5,
                                        "stability": 0,
                                    }
                                ],
                                "type": "CASCADE",
                            }
                        ],
                        "name": "x",
                        "system_prompt": "x",
                        "tools": [{"pinned_version": 1, "tool_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                    }
                ],
                "turn_taking": {
                    "aircaps": {
                        "end_certainty": 0.2,
                        "max_silence_secs": 0.5,
                        "speech_eagerness": "high",
                        "speech_level": 0.3,
                        "stop_secs": 0,
                    },
                    "deepgram_flux": {"end_certainty": 0.5, "max_silence_secs": 0.5},
                    "eleven_realtime": {"detector": "roark"},
                    "gemini_live": {
                        "detector": "roark",
                        "pre_speech_secs": 0,
                        "speech_eagerness": "high",
                        "speech_pickup": "easily",
                        "stop_secs": 0.1,
                    },
                    "grok_voice": {"detector": "roark"},
                    "nova_sonic": {"detector": "roark", "speech_eagerness": "high"},
                    "openai_live": {"detector": "roark", "speech_eagerness": "high"},
                    "openai_realtime": {
                        "detector": "roark",
                        "noise_filter": "none",
                        "noise_filter_strength": 0,
                        "pre_speech_secs": 0,
                        "speech_level": 0,
                        "stop_secs": 0.2,
                        "type": "pauses",
                    },
                    "phonic": {"detector": "roark", "interrupt_min_words": 1, "speech_eagerness": "high"},
                    "rime_prism": {
                        "detector": "roark",
                        "interrupt_min_words": 1,
                        "interrupt_phrases": ["x"],
                        "max_silence_secs": 1,
                        "never_interrupt_phrases": ["x"],
                        "reply_opener": "none",
                        "speech_eagerness": "auto",
                        "stop_secs": 0,
                    },
                    "roark": {"interrupt_min_speech_secs": 0.2, "interrupt_min_words": 1, "interrupt_phrases": ["x"]},
                    "smallest_hydra": {"detector": "roark"},
                    "smallest_pulse": {},
                    "soniox": {"end_readiness": -1, "end_sooner": "none", "max_silence_secs": 0.5},
                    "speechmatics_agent": {"stop_secs": 0.2},
                    "ultravox": {
                        "detector": "roark",
                        "interrupt_min_speech_secs": 0,
                        "speech_level": 0.1,
                        "start_secs": 0,
                        "stop_secs": 0.096,
                    },
                },
                "vad_max_silence_secs": 0,
                "vad_start_secs": 0,
                "vad_stop_secs": 0,
                "voice_isolation_mode": "OFF",
                "voice_isolation_provider": "NEARFIELD",
                "while_tool_runs_after_seconds": 1,
                "while_tool_runs_message": "x",
                "while_tool_runs_mode": "MODEL_DECIDES",
            },
            stt={"model": "x", "provider": "DEEPGRAM"},
            template="HOME_ASSISTANT",
            tools=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            tts={"provider": "CARTESIA", "voice_id": "x", "model": "x"},
            voice="x",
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
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Roark) -> None:
        agent = client.agent.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            add_knowledge_bases=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            add_tools=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            autoimprove={
                "autopilot": "FIX_AND_GO_LIVE",
                "autopilot_go_live": "TEST_THEN_DEPLOY",
                "go_live": "TEST_THEN_DEPLOY",
                "locked": ["PROMPT"],
            },
            capabilities=["APPOINTMENT_BOOKING"],
            custom_id="customId",
            description="description",
            expected_live_version_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            greeting="x",
            industry="HEALTHCARE",
            industry_description="industryDescription",
            knowledge_bases=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            language="xx",
            llm={"model": "x", "provider": "OPENAI"},
            modalities=["voice"],
            name="x",
            prompt="prompt",
            provider="roark",
            remove_knowledge_bases=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            remove_tools=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            save_as_draft=True,
            settings={
                "background_noise": "NONE",
                "background_noise_url": "https://example.com",
                "background_noise_volume": 0,
                "call_max_duration_seconds": 30,
                "call_silence_timeout_seconds": 5,
                "chat_inactivity_timeout_seconds": 60,
                "chat_max_duration_seconds": 30,
                "device_tool_source": "AGENT",
                "end_call_goodbye_message": "x",
                "end_call_goodbye_mode": "MODEL_DECIDES",
                "end_detection_phrases": ["x"],
                "end_detection_reasons": ["x"],
                "first_message": "x",
                "first_message_audio_url": "https://example.com",
                "first_message_mode": "SPEAK_TEXT",
                "idle_max_count": 1,
                "idle_messages": ["x"],
                "idle_timeout_seconds": 1,
                "interruption_mode": "ALLOW",
                "knowledge_bases": [
                    {
                        "knowledge_base_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "pinned_content_hash": "pinnedContentHash",
                    }
                ],
                "language": "xx",
                "modalities": ["voice"],
                "sub_agents": [
                    {
                        "handoffs": [
                            {"description": "x", "history": "SHARED", "note": "x", "once": True, "to": "main"}
                        ],
                        "is_initial": True,
                        "key": "main",
                        "model_configs": [
                            {
                                "llm": [{"model": "x", "provider": "OPENAI", "max_tokens": 1, "temperature": 0}],
                                "stt": [
                                    {
                                        "model": "x",
                                        "provider": "DEEPGRAM",
                                        "endpointing_ms": 10,
                                        "keyterms": ["x"],
                                        "smart_format": True,
                                        "turn_detection": "pipeline",
                                    }
                                ],
                                "tts": [
                                    {
                                        "model": "x",
                                        "provider": "CARTESIA",
                                        "voice_id": "x",
                                        "similarity_boost": 0,
                                        "speed": 0.5,
                                        "stability": 0,
                                    }
                                ],
                                "type": "CASCADE",
                            }
                        ],
                        "name": "x",
                        "system_prompt": "x",
                        "tools": [{"pinned_version": 1, "tool_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                    }
                ],
                "turn_taking": {
                    "aircaps": {
                        "end_certainty": 0.2,
                        "max_silence_secs": 0.5,
                        "speech_eagerness": "high",
                        "speech_level": 0.3,
                        "stop_secs": 0,
                    },
                    "deepgram_flux": {"end_certainty": 0.5, "max_silence_secs": 0.5},
                    "eleven_realtime": {"detector": "roark"},
                    "gemini_live": {
                        "detector": "roark",
                        "pre_speech_secs": 0,
                        "speech_eagerness": "high",
                        "speech_pickup": "easily",
                        "stop_secs": 0.1,
                    },
                    "grok_voice": {"detector": "roark"},
                    "nova_sonic": {"detector": "roark", "speech_eagerness": "high"},
                    "openai_live": {"detector": "roark", "speech_eagerness": "high"},
                    "openai_realtime": {
                        "detector": "roark",
                        "noise_filter": "none",
                        "noise_filter_strength": 0,
                        "pre_speech_secs": 0,
                        "speech_level": 0,
                        "stop_secs": 0.2,
                        "type": "pauses",
                    },
                    "phonic": {"detector": "roark", "interrupt_min_words": 1, "speech_eagerness": "high"},
                    "rime_prism": {
                        "detector": "roark",
                        "interrupt_min_words": 1,
                        "interrupt_phrases": ["x"],
                        "max_silence_secs": 1,
                        "never_interrupt_phrases": ["x"],
                        "reply_opener": "none",
                        "speech_eagerness": "auto",
                        "stop_secs": 0,
                    },
                    "roark": {"interrupt_min_speech_secs": 0.2, "interrupt_min_words": 1, "interrupt_phrases": ["x"]},
                    "smallest_hydra": {"detector": "roark"},
                    "smallest_pulse": {},
                    "soniox": {"end_readiness": -1, "end_sooner": "none", "max_silence_secs": 0.5},
                    "speechmatics_agent": {"stop_secs": 0.2},
                    "ultravox": {
                        "detector": "roark",
                        "interrupt_min_speech_secs": 0,
                        "speech_level": 0.1,
                        "start_secs": 0,
                        "stop_secs": 0.096,
                    },
                },
                "vad_max_silence_secs": 0,
                "vad_start_secs": 0,
                "vad_stop_secs": 0,
                "voice_isolation_mode": "OFF",
                "voice_isolation_provider": "NEARFIELD",
                "while_tool_runs_after_seconds": 1,
                "while_tool_runs_message": "x",
                "while_tool_runs_mode": "MODEL_DECIDES",
            },
            stt={"model": "x", "provider": "DEEPGRAM"},
            summary="x",
            tools=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            tts={"provider": "CARTESIA", "voice_id": "x", "model": "x"},
            website_url="https://example.com",
        )
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Roark) -> None:
        response = client.agent.with_raw_response.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Roark) -> None:
        with client.agent.with_streaming_response.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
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
            provider="roark",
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
    def test_method_delete(self, client: Roark) -> None:
        agent = client.agent.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentDeleteResponse, agent, path=["response"])

    @parametrize
    def test_raw_response_delete(self, client: Roark) -> None:
        response = client.agent.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentDeleteResponse, agent, path=["response"])

    @parametrize
    def test_streaming_response_delete(self, client: Roark) -> None:
        with client.agent.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentDeleteResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Roark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agent.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_get_by_id(self, client: Roark) -> None:
        agent = client.agent.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

    @parametrize
    def test_raw_response_get_by_id(self, client: Roark) -> None:
        response = client.agent.with_raw_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

    @parametrize
    def test_streaming_response_get_by_id(self, client: Roark) -> None:
        with client.agent.with_streaming_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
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

    @parametrize
    def test_method_list_options(self, client: Roark) -> None:
        agent = client.agent.list_options()
        assert_matches_type(AgentListOptionsResponse, agent, path=["response"])

    @parametrize
    def test_raw_response_list_options(self, client: Roark) -> None:
        response = client.agent.with_raw_response.list_options()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentListOptionsResponse, agent, path=["response"])

    @parametrize
    def test_streaming_response_list_options(self, client: Roark) -> None:
        with client.agent.with_streaming_response.list_options() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentListOptionsResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True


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
            greeting="x",
            industry="HEALTHCARE",
            industry_description="industryDescription",
            job_description="x",
            knowledge_bases=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            language="xx",
            llm={"model": "x", "provider": "OPENAI"},
            modalities=["voice"],
            prompt="x",
            provider="roark",
            set_up_metrics=True,
            set_up_tests=True,
            settings={
                "background_noise": "NONE",
                "background_noise_url": "https://example.com",
                "background_noise_volume": 0,
                "call_max_duration_seconds": 30,
                "call_silence_timeout_seconds": 5,
                "chat_inactivity_timeout_seconds": 60,
                "chat_max_duration_seconds": 30,
                "device_tool_source": "AGENT",
                "end_call_goodbye_message": "x",
                "end_call_goodbye_mode": "MODEL_DECIDES",
                "end_detection_phrases": ["x"],
                "end_detection_reasons": ["x"],
                "first_message": "x",
                "first_message_audio_url": "https://example.com",
                "first_message_mode": "SPEAK_TEXT",
                "idle_max_count": 1,
                "idle_messages": ["x"],
                "idle_timeout_seconds": 1,
                "interruption_mode": "ALLOW",
                "knowledge_bases": [
                    {
                        "knowledge_base_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "pinned_content_hash": "pinnedContentHash",
                    }
                ],
                "language": "xx",
                "modalities": ["voice"],
                "sub_agents": [
                    {
                        "handoffs": [
                            {"description": "x", "history": "SHARED", "note": "x", "once": True, "to": "main"}
                        ],
                        "is_initial": True,
                        "key": "main",
                        "model_configs": [
                            {
                                "llm": [{"model": "x", "provider": "OPENAI", "max_tokens": 1, "temperature": 0}],
                                "stt": [
                                    {
                                        "model": "x",
                                        "provider": "DEEPGRAM",
                                        "endpointing_ms": 10,
                                        "keyterms": ["x"],
                                        "smart_format": True,
                                        "turn_detection": "pipeline",
                                    }
                                ],
                                "tts": [
                                    {
                                        "model": "x",
                                        "provider": "CARTESIA",
                                        "voice_id": "x",
                                        "similarity_boost": 0,
                                        "speed": 0.5,
                                        "stability": 0,
                                    }
                                ],
                                "type": "CASCADE",
                            }
                        ],
                        "name": "x",
                        "system_prompt": "x",
                        "tools": [{"pinned_version": 1, "tool_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                    }
                ],
                "turn_taking": {
                    "aircaps": {
                        "end_certainty": 0.2,
                        "max_silence_secs": 0.5,
                        "speech_eagerness": "high",
                        "speech_level": 0.3,
                        "stop_secs": 0,
                    },
                    "deepgram_flux": {"end_certainty": 0.5, "max_silence_secs": 0.5},
                    "eleven_realtime": {"detector": "roark"},
                    "gemini_live": {
                        "detector": "roark",
                        "pre_speech_secs": 0,
                        "speech_eagerness": "high",
                        "speech_pickup": "easily",
                        "stop_secs": 0.1,
                    },
                    "grok_voice": {"detector": "roark"},
                    "nova_sonic": {"detector": "roark", "speech_eagerness": "high"},
                    "openai_live": {"detector": "roark", "speech_eagerness": "high"},
                    "openai_realtime": {
                        "detector": "roark",
                        "noise_filter": "none",
                        "noise_filter_strength": 0,
                        "pre_speech_secs": 0,
                        "speech_level": 0,
                        "stop_secs": 0.2,
                        "type": "pauses",
                    },
                    "phonic": {"detector": "roark", "interrupt_min_words": 1, "speech_eagerness": "high"},
                    "rime_prism": {
                        "detector": "roark",
                        "interrupt_min_words": 1,
                        "interrupt_phrases": ["x"],
                        "max_silence_secs": 1,
                        "never_interrupt_phrases": ["x"],
                        "reply_opener": "none",
                        "speech_eagerness": "auto",
                        "stop_secs": 0,
                    },
                    "roark": {"interrupt_min_speech_secs": 0.2, "interrupt_min_words": 1, "interrupt_phrases": ["x"]},
                    "smallest_hydra": {"detector": "roark"},
                    "smallest_pulse": {},
                    "soniox": {"end_readiness": -1, "end_sooner": "none", "max_silence_secs": 0.5},
                    "speechmatics_agent": {"stop_secs": 0.2},
                    "ultravox": {
                        "detector": "roark",
                        "interrupt_min_speech_secs": 0,
                        "speech_level": 0.1,
                        "start_secs": 0,
                        "stop_secs": 0.096,
                    },
                },
                "vad_max_silence_secs": 0,
                "vad_start_secs": 0,
                "vad_stop_secs": 0,
                "voice_isolation_mode": "OFF",
                "voice_isolation_provider": "NEARFIELD",
                "while_tool_runs_after_seconds": 1,
                "while_tool_runs_message": "x",
                "while_tool_runs_mode": "MODEL_DECIDES",
            },
            stt={"model": "x", "provider": "DEEPGRAM"},
            template="HOME_ASSISTANT",
            tools=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            tts={"provider": "CARTESIA", "voice_id": "x", "model": "x"},
            voice="x",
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
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            add_knowledge_bases=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            add_tools=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            autoimprove={
                "autopilot": "FIX_AND_GO_LIVE",
                "autopilot_go_live": "TEST_THEN_DEPLOY",
                "go_live": "TEST_THEN_DEPLOY",
                "locked": ["PROMPT"],
            },
            capabilities=["APPOINTMENT_BOOKING"],
            custom_id="customId",
            description="description",
            expected_live_version_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            greeting="x",
            industry="HEALTHCARE",
            industry_description="industryDescription",
            knowledge_bases=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            language="xx",
            llm={"model": "x", "provider": "OPENAI"},
            modalities=["voice"],
            name="x",
            prompt="prompt",
            provider="roark",
            remove_knowledge_bases=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            remove_tools=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            save_as_draft=True,
            settings={
                "background_noise": "NONE",
                "background_noise_url": "https://example.com",
                "background_noise_volume": 0,
                "call_max_duration_seconds": 30,
                "call_silence_timeout_seconds": 5,
                "chat_inactivity_timeout_seconds": 60,
                "chat_max_duration_seconds": 30,
                "device_tool_source": "AGENT",
                "end_call_goodbye_message": "x",
                "end_call_goodbye_mode": "MODEL_DECIDES",
                "end_detection_phrases": ["x"],
                "end_detection_reasons": ["x"],
                "first_message": "x",
                "first_message_audio_url": "https://example.com",
                "first_message_mode": "SPEAK_TEXT",
                "idle_max_count": 1,
                "idle_messages": ["x"],
                "idle_timeout_seconds": 1,
                "interruption_mode": "ALLOW",
                "knowledge_bases": [
                    {
                        "knowledge_base_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "pinned_content_hash": "pinnedContentHash",
                    }
                ],
                "language": "xx",
                "modalities": ["voice"],
                "sub_agents": [
                    {
                        "handoffs": [
                            {"description": "x", "history": "SHARED", "note": "x", "once": True, "to": "main"}
                        ],
                        "is_initial": True,
                        "key": "main",
                        "model_configs": [
                            {
                                "llm": [{"model": "x", "provider": "OPENAI", "max_tokens": 1, "temperature": 0}],
                                "stt": [
                                    {
                                        "model": "x",
                                        "provider": "DEEPGRAM",
                                        "endpointing_ms": 10,
                                        "keyterms": ["x"],
                                        "smart_format": True,
                                        "turn_detection": "pipeline",
                                    }
                                ],
                                "tts": [
                                    {
                                        "model": "x",
                                        "provider": "CARTESIA",
                                        "voice_id": "x",
                                        "similarity_boost": 0,
                                        "speed": 0.5,
                                        "stability": 0,
                                    }
                                ],
                                "type": "CASCADE",
                            }
                        ],
                        "name": "x",
                        "system_prompt": "x",
                        "tools": [{"pinned_version": 1, "tool_definition_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"}],
                    }
                ],
                "turn_taking": {
                    "aircaps": {
                        "end_certainty": 0.2,
                        "max_silence_secs": 0.5,
                        "speech_eagerness": "high",
                        "speech_level": 0.3,
                        "stop_secs": 0,
                    },
                    "deepgram_flux": {"end_certainty": 0.5, "max_silence_secs": 0.5},
                    "eleven_realtime": {"detector": "roark"},
                    "gemini_live": {
                        "detector": "roark",
                        "pre_speech_secs": 0,
                        "speech_eagerness": "high",
                        "speech_pickup": "easily",
                        "stop_secs": 0.1,
                    },
                    "grok_voice": {"detector": "roark"},
                    "nova_sonic": {"detector": "roark", "speech_eagerness": "high"},
                    "openai_live": {"detector": "roark", "speech_eagerness": "high"},
                    "openai_realtime": {
                        "detector": "roark",
                        "noise_filter": "none",
                        "noise_filter_strength": 0,
                        "pre_speech_secs": 0,
                        "speech_level": 0,
                        "stop_secs": 0.2,
                        "type": "pauses",
                    },
                    "phonic": {"detector": "roark", "interrupt_min_words": 1, "speech_eagerness": "high"},
                    "rime_prism": {
                        "detector": "roark",
                        "interrupt_min_words": 1,
                        "interrupt_phrases": ["x"],
                        "max_silence_secs": 1,
                        "never_interrupt_phrases": ["x"],
                        "reply_opener": "none",
                        "speech_eagerness": "auto",
                        "stop_secs": 0,
                    },
                    "roark": {"interrupt_min_speech_secs": 0.2, "interrupt_min_words": 1, "interrupt_phrases": ["x"]},
                    "smallest_hydra": {"detector": "roark"},
                    "smallest_pulse": {},
                    "soniox": {"end_readiness": -1, "end_sooner": "none", "max_silence_secs": 0.5},
                    "speechmatics_agent": {"stop_secs": 0.2},
                    "ultravox": {
                        "detector": "roark",
                        "interrupt_min_speech_secs": 0,
                        "speech_level": 0.1,
                        "start_secs": 0,
                        "stop_secs": 0.096,
                    },
                },
                "vad_max_silence_secs": 0,
                "vad_start_secs": 0,
                "vad_stop_secs": 0,
                "voice_isolation_mode": "OFF",
                "voice_isolation_provider": "NEARFIELD",
                "while_tool_runs_after_seconds": 1,
                "while_tool_runs_message": "x",
                "while_tool_runs_mode": "MODEL_DECIDES",
            },
            stt={"model": "x", "provider": "DEEPGRAM"},
            summary="x",
            tools=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            tts={"provider": "CARTESIA", "voice_id": "x", "model": "x"},
            website_url="https://example.com",
        )
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent.with_raw_response.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentUpdateResponse, agent, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncRoark) -> None:
        async with async_client.agent.with_streaming_response.update(
            agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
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
            provider="roark",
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
    async def test_method_delete(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentDeleteResponse, agent, path=["response"])

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentDeleteResponse, agent, path=["response"])

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncRoark) -> None:
        async with async_client.agent.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentDeleteResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncRoark) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agent.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_get_by_id(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

    @parametrize
    async def test_raw_response_get_by_id(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent.with_raw_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentGetByIDResponse, agent, path=["response"])

    @parametrize
    async def test_streaming_response_get_by_id(self, async_client: AsyncRoark) -> None:
        async with async_client.agent.with_streaming_response.get_by_id(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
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

    @parametrize
    async def test_method_list_options(self, async_client: AsyncRoark) -> None:
        agent = await async_client.agent.list_options()
        assert_matches_type(AgentListOptionsResponse, agent, path=["response"])

    @parametrize
    async def test_raw_response_list_options(self, async_client: AsyncRoark) -> None:
        response = await async_client.agent.with_raw_response.list_options()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentListOptionsResponse, agent, path=["response"])

    @parametrize
    async def test_streaming_response_list_options(self, async_client: AsyncRoark) -> None:
        async with async_client.agent.with_streaming_response.list_options() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentListOptionsResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

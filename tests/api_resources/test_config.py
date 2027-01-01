# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    ConfigDiffResponse,
    ConfigApplyResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestConfig:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_apply(self, client: Roark) -> None:
        config = client.config.apply(
            resources=[{"kind": "agent", "name": "x"}],
        )
        assert_matches_type(ConfigApplyResponse, config, path=["response"])

    @parametrize
    def test_method_apply_with_all_params(self, client: Roark) -> None:
        config = client.config.apply(
            resources=[
                {
                    "kind": "agent",
                    "name": "x",
                    "autoimprove": {"autopilot": "PREPARE", "locked": ["PROMPT"]},
                    "custom_id": "customId",
                    "description": "description",
                    "device_tools": {
                        "tools": [
                            {
                                "description": "x",
                                "name": "x",
                                "answers": [
                                    {
                                        "argument_match": {"foo": "string"},
                                        "message": "message",
                                        "outcome": "ANSWERS",
                                        "response": "response",
                                        "responses": ["responses"],
                                    }
                                ],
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
                        "name": "Room 12",
                        "place": "Hotel room 12. Lamps: desk (off), bed (on). Blinds: closed.",
                        "timezone": "Europe/Malta",
                    },
                    "display_name": "displayName",
                    "endpoints": [
                        {
                            "direction": "INCOMING",
                            "environment": "environment",
                            "outbound_dial_http_request_definition": "x",
                            "outbound_dial_type": "NONE",
                            "type": "PHONE",
                            "value": "x",
                        }
                    ],
                    "greeting": "x",
                    "job_description": "x",
                    "knowledge_bases": ["x"],
                    "language": "xx",
                    "llm": {"model": "x", "provider": "OPENAI"},
                    "modalities": ["voice"],
                    "prompt": "prompt",
                    "provider": "roark",
                    "set_up_metrics": True,
                    "set_up_tests": True,
                    "settings": {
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
                        "knowledge_bases": ["x"],
                        "language": "xx",
                        "modalities": ["voice"],
                        "sub_agents": [
                            {
                                "key": "x",
                                "handoffs": [
                                    {"description": "x", "to": "x", "history": "SHARED", "note": "x", "once": True}
                                ],
                                "is_initial": True,
                                "model_configs": [
                                    {
                                        "llm": [{"model": "x", "provider": "OPENAI"}],
                                        "stt": [{"model": "x", "provider": "DEEPGRAM"}],
                                        "tts": [{"model": "x", "provider": "CARTESIA", "voice_id": "x"}],
                                        "type": "CASCADE",
                                    }
                                ],
                                "name": "x",
                                "system_prompt": "systemPrompt",
                                "tools": ["x"],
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
                            "roark": {
                                "interrupt_min_speech_secs": 0.2,
                                "interrupt_min_words": 1,
                                "interrupt_phrases": ["x"],
                            },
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
                    "stt": {"model": "x", "provider": "DEEPGRAM"},
                    "tools": ["x"],
                    "tts": {"provider": "CARTESIA", "voice_id": "x", "model": "x"},
                    "voice": "x",
                }
            ],
            prune=True,
            save_as_draft=True,
            source={
                "agents": [
                    {
                        "name": "name",
                        "file": "roark/agents/lobby.yaml",
                        "project": "project",
                        "value_files": [{"at": "at", "file": "file"}],
                    }
                ],
                "branch": "branch",
                "commit_sha": "commitSha",
                "origin": "GITHUB_ACTIONS",
                "repository": "acme/voice-agents",
                "repository_host": "github.com",
                "root": "roark",
                "when_unchanged": "SAVE_BRANCH",
            },
        )
        assert_matches_type(ConfigApplyResponse, config, path=["response"])

    @parametrize
    def test_raw_response_apply(self, client: Roark) -> None:
        response = client.config.with_raw_response.apply(
            resources=[{"kind": "agent", "name": "x"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        config = response.parse()
        assert_matches_type(ConfigApplyResponse, config, path=["response"])

    @parametrize
    def test_streaming_response_apply(self, client: Roark) -> None:
        with client.config.with_streaming_response.apply(
            resources=[{"kind": "agent", "name": "x"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            config = response.parse()
            assert_matches_type(ConfigApplyResponse, config, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_diff(self, client: Roark) -> None:
        config = client.config.diff(
            resources=[{"kind": "agent", "name": "x"}],
        )
        assert_matches_type(ConfigDiffResponse, config, path=["response"])

    @parametrize
    def test_method_diff_with_all_params(self, client: Roark) -> None:
        config = client.config.diff(
            resources=[
                {
                    "kind": "agent",
                    "name": "x",
                    "autoimprove": {"autopilot": "PREPARE", "locked": ["PROMPT"]},
                    "custom_id": "customId",
                    "description": "description",
                    "device_tools": {
                        "tools": [
                            {
                                "description": "x",
                                "name": "x",
                                "answers": [
                                    {
                                        "argument_match": {"foo": "string"},
                                        "message": "message",
                                        "outcome": "ANSWERS",
                                        "response": "response",
                                        "responses": ["responses"],
                                    }
                                ],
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
                        "name": "Room 12",
                        "place": "Hotel room 12. Lamps: desk (off), bed (on). Blinds: closed.",
                        "timezone": "Europe/Malta",
                    },
                    "display_name": "displayName",
                    "endpoints": [
                        {
                            "direction": "INCOMING",
                            "environment": "environment",
                            "outbound_dial_http_request_definition": "x",
                            "outbound_dial_type": "NONE",
                            "type": "PHONE",
                            "value": "x",
                        }
                    ],
                    "greeting": "x",
                    "job_description": "x",
                    "knowledge_bases": ["x"],
                    "language": "xx",
                    "llm": {"model": "x", "provider": "OPENAI"},
                    "modalities": ["voice"],
                    "prompt": "prompt",
                    "provider": "roark",
                    "set_up_metrics": True,
                    "set_up_tests": True,
                    "settings": {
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
                        "knowledge_bases": ["x"],
                        "language": "xx",
                        "modalities": ["voice"],
                        "sub_agents": [
                            {
                                "key": "x",
                                "handoffs": [
                                    {"description": "x", "to": "x", "history": "SHARED", "note": "x", "once": True}
                                ],
                                "is_initial": True,
                                "model_configs": [
                                    {
                                        "llm": [{"model": "x", "provider": "OPENAI"}],
                                        "stt": [{"model": "x", "provider": "DEEPGRAM"}],
                                        "tts": [{"model": "x", "provider": "CARTESIA", "voice_id": "x"}],
                                        "type": "CASCADE",
                                    }
                                ],
                                "name": "x",
                                "system_prompt": "systemPrompt",
                                "tools": ["x"],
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
                            "roark": {
                                "interrupt_min_speech_secs": 0.2,
                                "interrupt_min_words": 1,
                                "interrupt_phrases": ["x"],
                            },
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
                    "stt": {"model": "x", "provider": "DEEPGRAM"},
                    "tools": ["x"],
                    "tts": {"provider": "CARTESIA", "voice_id": "x", "model": "x"},
                    "voice": "x",
                }
            ],
            prune=True,
            save_as_draft=True,
            source={
                "agents": [
                    {
                        "name": "name",
                        "file": "roark/agents/lobby.yaml",
                        "project": "project",
                        "value_files": [{"at": "at", "file": "file"}],
                    }
                ],
                "branch": "branch",
                "commit_sha": "commitSha",
                "origin": "GITHUB_ACTIONS",
                "repository": "acme/voice-agents",
                "repository_host": "github.com",
                "root": "roark",
                "when_unchanged": "SAVE_BRANCH",
            },
        )
        assert_matches_type(ConfigDiffResponse, config, path=["response"])

    @parametrize
    def test_raw_response_diff(self, client: Roark) -> None:
        response = client.config.with_raw_response.diff(
            resources=[{"kind": "agent", "name": "x"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        config = response.parse()
        assert_matches_type(ConfigDiffResponse, config, path=["response"])

    @parametrize
    def test_streaming_response_diff(self, client: Roark) -> None:
        with client.config.with_streaming_response.diff(
            resources=[{"kind": "agent", "name": "x"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            config = response.parse()
            assert_matches_type(ConfigDiffResponse, config, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncConfig:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_apply(self, async_client: AsyncRoark) -> None:
        config = await async_client.config.apply(
            resources=[{"kind": "agent", "name": "x"}],
        )
        assert_matches_type(ConfigApplyResponse, config, path=["response"])

    @parametrize
    async def test_method_apply_with_all_params(self, async_client: AsyncRoark) -> None:
        config = await async_client.config.apply(
            resources=[
                {
                    "kind": "agent",
                    "name": "x",
                    "autoimprove": {"autopilot": "PREPARE", "locked": ["PROMPT"]},
                    "custom_id": "customId",
                    "description": "description",
                    "device_tools": {
                        "tools": [
                            {
                                "description": "x",
                                "name": "x",
                                "answers": [
                                    {
                                        "argument_match": {"foo": "string"},
                                        "message": "message",
                                        "outcome": "ANSWERS",
                                        "response": "response",
                                        "responses": ["responses"],
                                    }
                                ],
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
                        "name": "Room 12",
                        "place": "Hotel room 12. Lamps: desk (off), bed (on). Blinds: closed.",
                        "timezone": "Europe/Malta",
                    },
                    "display_name": "displayName",
                    "endpoints": [
                        {
                            "direction": "INCOMING",
                            "environment": "environment",
                            "outbound_dial_http_request_definition": "x",
                            "outbound_dial_type": "NONE",
                            "type": "PHONE",
                            "value": "x",
                        }
                    ],
                    "greeting": "x",
                    "job_description": "x",
                    "knowledge_bases": ["x"],
                    "language": "xx",
                    "llm": {"model": "x", "provider": "OPENAI"},
                    "modalities": ["voice"],
                    "prompt": "prompt",
                    "provider": "roark",
                    "set_up_metrics": True,
                    "set_up_tests": True,
                    "settings": {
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
                        "knowledge_bases": ["x"],
                        "language": "xx",
                        "modalities": ["voice"],
                        "sub_agents": [
                            {
                                "key": "x",
                                "handoffs": [
                                    {"description": "x", "to": "x", "history": "SHARED", "note": "x", "once": True}
                                ],
                                "is_initial": True,
                                "model_configs": [
                                    {
                                        "llm": [{"model": "x", "provider": "OPENAI"}],
                                        "stt": [{"model": "x", "provider": "DEEPGRAM"}],
                                        "tts": [{"model": "x", "provider": "CARTESIA", "voice_id": "x"}],
                                        "type": "CASCADE",
                                    }
                                ],
                                "name": "x",
                                "system_prompt": "systemPrompt",
                                "tools": ["x"],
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
                            "roark": {
                                "interrupt_min_speech_secs": 0.2,
                                "interrupt_min_words": 1,
                                "interrupt_phrases": ["x"],
                            },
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
                    "stt": {"model": "x", "provider": "DEEPGRAM"},
                    "tools": ["x"],
                    "tts": {"provider": "CARTESIA", "voice_id": "x", "model": "x"},
                    "voice": "x",
                }
            ],
            prune=True,
            save_as_draft=True,
            source={
                "agents": [
                    {
                        "name": "name",
                        "file": "roark/agents/lobby.yaml",
                        "project": "project",
                        "value_files": [{"at": "at", "file": "file"}],
                    }
                ],
                "branch": "branch",
                "commit_sha": "commitSha",
                "origin": "GITHUB_ACTIONS",
                "repository": "acme/voice-agents",
                "repository_host": "github.com",
                "root": "roark",
                "when_unchanged": "SAVE_BRANCH",
            },
        )
        assert_matches_type(ConfigApplyResponse, config, path=["response"])

    @parametrize
    async def test_raw_response_apply(self, async_client: AsyncRoark) -> None:
        response = await async_client.config.with_raw_response.apply(
            resources=[{"kind": "agent", "name": "x"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        config = await response.parse()
        assert_matches_type(ConfigApplyResponse, config, path=["response"])

    @parametrize
    async def test_streaming_response_apply(self, async_client: AsyncRoark) -> None:
        async with async_client.config.with_streaming_response.apply(
            resources=[{"kind": "agent", "name": "x"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            config = await response.parse()
            assert_matches_type(ConfigApplyResponse, config, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_diff(self, async_client: AsyncRoark) -> None:
        config = await async_client.config.diff(
            resources=[{"kind": "agent", "name": "x"}],
        )
        assert_matches_type(ConfigDiffResponse, config, path=["response"])

    @parametrize
    async def test_method_diff_with_all_params(self, async_client: AsyncRoark) -> None:
        config = await async_client.config.diff(
            resources=[
                {
                    "kind": "agent",
                    "name": "x",
                    "autoimprove": {"autopilot": "PREPARE", "locked": ["PROMPT"]},
                    "custom_id": "customId",
                    "description": "description",
                    "device_tools": {
                        "tools": [
                            {
                                "description": "x",
                                "name": "x",
                                "answers": [
                                    {
                                        "argument_match": {"foo": "string"},
                                        "message": "message",
                                        "outcome": "ANSWERS",
                                        "response": "response",
                                        "responses": ["responses"],
                                    }
                                ],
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
                        "name": "Room 12",
                        "place": "Hotel room 12. Lamps: desk (off), bed (on). Blinds: closed.",
                        "timezone": "Europe/Malta",
                    },
                    "display_name": "displayName",
                    "endpoints": [
                        {
                            "direction": "INCOMING",
                            "environment": "environment",
                            "outbound_dial_http_request_definition": "x",
                            "outbound_dial_type": "NONE",
                            "type": "PHONE",
                            "value": "x",
                        }
                    ],
                    "greeting": "x",
                    "job_description": "x",
                    "knowledge_bases": ["x"],
                    "language": "xx",
                    "llm": {"model": "x", "provider": "OPENAI"},
                    "modalities": ["voice"],
                    "prompt": "prompt",
                    "provider": "roark",
                    "set_up_metrics": True,
                    "set_up_tests": True,
                    "settings": {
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
                        "knowledge_bases": ["x"],
                        "language": "xx",
                        "modalities": ["voice"],
                        "sub_agents": [
                            {
                                "key": "x",
                                "handoffs": [
                                    {"description": "x", "to": "x", "history": "SHARED", "note": "x", "once": True}
                                ],
                                "is_initial": True,
                                "model_configs": [
                                    {
                                        "llm": [{"model": "x", "provider": "OPENAI"}],
                                        "stt": [{"model": "x", "provider": "DEEPGRAM"}],
                                        "tts": [{"model": "x", "provider": "CARTESIA", "voice_id": "x"}],
                                        "type": "CASCADE",
                                    }
                                ],
                                "name": "x",
                                "system_prompt": "systemPrompt",
                                "tools": ["x"],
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
                            "roark": {
                                "interrupt_min_speech_secs": 0.2,
                                "interrupt_min_words": 1,
                                "interrupt_phrases": ["x"],
                            },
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
                    "stt": {"model": "x", "provider": "DEEPGRAM"},
                    "tools": ["x"],
                    "tts": {"provider": "CARTESIA", "voice_id": "x", "model": "x"},
                    "voice": "x",
                }
            ],
            prune=True,
            save_as_draft=True,
            source={
                "agents": [
                    {
                        "name": "name",
                        "file": "roark/agents/lobby.yaml",
                        "project": "project",
                        "value_files": [{"at": "at", "file": "file"}],
                    }
                ],
                "branch": "branch",
                "commit_sha": "commitSha",
                "origin": "GITHUB_ACTIONS",
                "repository": "acme/voice-agents",
                "repository_host": "github.com",
                "root": "roark",
                "when_unchanged": "SAVE_BRANCH",
            },
        )
        assert_matches_type(ConfigDiffResponse, config, path=["response"])

    @parametrize
    async def test_raw_response_diff(self, async_client: AsyncRoark) -> None:
        response = await async_client.config.with_raw_response.diff(
            resources=[{"kind": "agent", "name": "x"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        config = await response.parse()
        assert_matches_type(ConfigDiffResponse, config, path=["response"])

    @parametrize
    async def test_streaming_response_diff(self, async_client: AsyncRoark) -> None:
        async with async_client.config.with_streaming_response.diff(
            resources=[{"kind": "agent", "name": "x"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            config = await response.parse()
            assert_matches_type(ConfigDiffResponse, config, path=["response"])

        assert cast(Any, response.is_closed) is True

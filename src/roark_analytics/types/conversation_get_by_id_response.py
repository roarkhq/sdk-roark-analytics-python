# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["ConversationGetByIDResponse", "Data", "DataAgent", "DataAgentModel", "DataAgentVoiceIsolation"]


class DataAgentModel(BaseModel):
    kind: Literal["LLM", "STT", "TTS", "SPEECH_TO_SPEECH"]
    """
    What the model does: `LLM` writes the replies, `STT` transcribes the caller,
    `TTS` speaks, and `SPEECH_TO_SPEECH` does all three.
    """

    model: str
    """The model id, as reported"""

    provider: str
    """Who serves the model, in upper case with underscores. Always set."""

    failover: Optional[bool] = None
    """
    Present and true when this model is a backup that took over after another of its
    kind failed
    """

    voice_id: Optional[str] = FieldInfo(alias="voiceId", default=None)
    """The voice of a `TTS` or `SPEECH_TO_SPEECH` model"""


class DataAgentVoiceIsolation(BaseModel):
    provider: Optional[str]
    """The provider that isolated the voice. Null when none did."""

    removed_speech_ms: Optional[int] = FieldInfo(alias="removedSpeechMs")
    """
    How much speech in the call as it came in had nothing left of it once isolated,
    in milliseconds. It counts background voices, and the caller if they were lost.
    Null when it was not measured, which is not the same as 0.
    """

    status: Literal["OFF", "ON", "STEPPED_ASIDE"]
    """
    `ON`: the agent listened to the isolated voice for the whole call.
    `STEPPED_ASIDE`: it started so, then heard the rest of the call as it came in.
    `OFF`: not used. A model's own noise filter is not reported here.
    """

    stepped_aside_at_ms: Optional[int] = FieldInfo(alias="steppedAsideAtMs")
    """
    With `STEPPED_ASIDE`, where in the recording the agent started to hear the call
    as it came in, in milliseconds. Null otherwise.
    """

    stepped_aside_reason: Optional[str] = FieldInfo(alias="steppedAsideReason")
    """
    With `STEPPED_ASIDE`, why: `ERROR` when isolating failed, `TOO_SLOW` when it
    fell behind the call. Others may be added. Null otherwise.
    """


class DataAgent(BaseModel):
    id: str

    agent_version_id: Optional[str] = FieldInfo(alias="agentVersionId", default=None)
    """For an agent hosted on Roark, the version of it that handled the conversation"""

    deleted: Optional[bool] = None
    """
    Present and true when the agent has been deleted since. Its id then no longer
    reads at `/v1/agent/{agentId}`.
    """

    models: Optional[List[DataAgentModel]] = None
    """
    The models the agent ran on, in order of first use where that is known, the rest
    by kind: `LLM`, `STT`, `TTS`, `SPEECH_TO_SPEECH`. Empty when `modelsSource` is
    null.
    """

    models_source: Optional[Literal["REPORTED", "VERSION"]] = FieldInfo(alias="modelsSource", default=None)
    """
    Where `models` comes from. `REPORTED`: the models the conversation ran on.
    `VERSION`: nothing was reported, so these are the models the agent version is
    configured with, which a failover or a test of unsaved changes can differ from.
    Null when neither is known.
    """

    voice_isolation: Optional[DataAgentVoiceIsolation] = FieldInfo(alias="voiceIsolation", default=None)
    """
    For an agent hosted on Roark, what voice isolation did on the call. The
    recording keeps the call as it came in either way. Null on a chat, while the
    call is in progress, and on a call nothing was reported for.
    """


class Data(BaseModel):
    id: str
    """
    The conversation id: its call id or chat id. `modality` says which, and where to
    read its transcript and metrics (`/v1/call/{callId}` or `/v1/chat/{id}`).
    """

    agents: List[DataAgent]
    """The agents that handled it, and what each ran on."""

    created_at: str = FieldInfo(alias="createdAt")

    duration_ms: Optional[int] = FieldInfo(alias="durationMs")
    """How long it ran. Null until it ends."""

    ended_at: Optional[str] = FieldInfo(alias="endedAt")
    """When it ended (ISO 8601). Null until it ends."""

    external_id: Optional[str] = FieldInfo(alias="externalId")
    """Your own id for it, if one was given."""

    modality: Literal["voice", "chat"]
    """
    `voice` or `chat`. A voice conversation is recorded as a call
    (`/v1/call/{callId}`), a chat as a chat (`/v1/chat/{id}`).
    """

    project_id: str = FieldInfo(alias="projectId")

    started_at: str = FieldInfo(alias="startedAt")
    """When it started, or was created while pending (ISO 8601)."""

    status: Literal["PENDING", "IN_PROGRESS", "ENDED"]
    """
    `PENDING` until it starts (a call ringing, a chat nobody has joined yet),
    `IN_PROGRESS`, then `ENDED`.
    """

    summary: Optional[str]

    title: Optional[str]


class ConversationGetByIDResponse(BaseModel):
    data: Data

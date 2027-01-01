# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "CallCreateResponse",
    "Data",
    "DataAgent",
    "DataAgentEndpoint",
    "DataAgentModel",
    "DataAgentVoiceIsolation",
    "DataCustomer",
]


class DataAgentEndpoint(BaseModel):
    id: str

    environment: str

    phone_number_e164: Optional[str] = FieldInfo(alias="phoneNumberE164", default=None)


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

    endpoint: Optional[DataAgentEndpoint] = None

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


class DataCustomer(BaseModel):
    customer_profile_id: Optional[str] = FieldInfo(alias="customerProfileId", default=None)

    label: Optional[str] = None

    phone_number_e164: Optional[str] = FieldInfo(alias="phoneNumberE164", default=None)


class Data(BaseModel):
    """Response after creating a call"""

    id: str
    """Unique identifier for the call"""

    agents: Optional[List[DataAgent]]

    call_direction: Literal["INBOUND", "OUTBOUND"] = FieldInfo(alias="callDirection")
    """Direction of the call (inbound or outbound)"""

    created_at: Optional[str] = FieldInfo(alias="createdAt")

    customers: Optional[List[DataCustomer]]

    external_id: Optional[str] = FieldInfo(alias="externalId")

    project_id: str = FieldInfo(alias="projectId")
    """ID of the project this call belongs to"""

    started_at: str = FieldInfo(alias="startedAt")
    """Timestamp when the call started"""

    status: Optional[Literal["RINGING", "IN_PROGRESS", "ENDED"]]


class CallCreateResponse(BaseModel):
    data: Data
    """Response after creating a call"""

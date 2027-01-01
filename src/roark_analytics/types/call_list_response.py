# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "CallListResponse",
    "Data",
    "DataAgent",
    "DataAgentEndpoint",
    "DataAgentModel",
    "DataAgentVoiceIsolation",
    "DataCustomer",
    "Pagination",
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
    """Response containing call information"""

    id: str
    """Unique identifier for the call"""

    call_direction: Literal["INBOUND", "OUTBOUND"] = FieldInfo(alias="callDirection")
    """Direction of the call (inbound or outbound)"""

    interface_type: Literal["PHONE", "WEB", "DEVICE"] = FieldInfo(alias="interfaceType")
    """
    What the call came through: PHONE for a phone line, WEB for a browser, DEVICE
    for a device that started it with POST /v1/agent/{agentId}/conversations and
    channel "device"
    """

    project_id: str = FieldInfo(alias="projectId")
    """ID of the project this call belongs to"""

    recording_url_access: Literal["AVAILABLE", "NOT_AVAILABLE", "RESTRICTED"] = FieldInfo(alias="recordingUrlAccess")
    """
    Indicates the status of `recordingUrl`. `AVAILABLE`: signed URL returned.
    `NOT_AVAILABLE`: no recording on file yet (e.g. still processing). `RESTRICTED`:
    the calling API key does not have the `recording:read` permission and the URL
    has been withheld.
    """

    started_at: str = FieldInfo(alias="startedAt")
    """Timestamp when the call started"""

    agents: Optional[List[DataAgent]] = None
    """Agent information"""

    created_at: Optional[str] = FieldInfo(alias="createdAt", default=None)
    """Timestamp when the call record was created"""

    customers: Optional[List[DataCustomer]] = None
    """Customer information"""

    duration_ms: Optional[float] = FieldInfo(alias="durationMs", default=None)
    """Duration of the call in milliseconds"""

    ended_at: Optional[str] = FieldInfo(alias="endedAt", default=None)
    """Timestamp when the call ended"""

    ended_status: Optional[
        Literal[
            "PARTICIPANTS_DID_NOT_SPEAK",
            "AGENT_DID_NOT_ANSWER",
            "AGENT_DID_NOT_SPEAK",
            "AGENT_STOPPED_SPEAKING",
            "AGENT_ENDED_CALL",
            "AGENT_SAID_END_CALL_PHRASE",
            "AGENT_TRANSFERRED_CALL",
            "AGENT_BUSY",
            "AGENT_ERROR",
            "CUSTOMER_ENDED_CALL",
            "VOICE_MAIL_REACHED",
            "SILENCE_TIME_OUT",
            "PHONE_CALL_PROVIDER_CONNECTION_ERROR",
            "CUSTOMER_DID_NOT_ANSWER",
            "CUSTOMER_DID_NOT_SPEAK",
            "CUSTOMER_STOPPED_SPEAKING",
            "CUSTOMER_BUSY",
            "DIAL_ERROR",
            "MAX_DURATION_REACHED",
            "UNKNOWN",
        ]
    ] = FieldInfo(alias="endedStatus", default=None)
    """Status indicating how the call ended"""

    external_id: Optional[str] = FieldInfo(alias="externalId", default=None)
    """
    Caller-supplied correlation ID echoed back from the create request, if any was
    provided
    """

    policy_ids: Optional[List[str]] = FieldInfo(alias="policyIds", default=None)
    """IDs of metric policies that have been applied to this call"""

    properties: Optional[Dict[str, object]] = None
    """Custom properties associated with the call"""

    recording_url: Optional[str] = FieldInfo(alias="recordingUrl", default=None)
    """Pre-signed URL to the call recording (expires in 1 hour)"""

    simulation_job_id: Optional[str] = FieldInfo(alias="simulationJobId", default=None)
    """ID of the simulation job if this call was generated by a simulation"""

    status: Optional[Literal["RINGING", "IN_PROGRESS", "ENDED"]] = None
    """Current status of the call"""

    summary: Optional[str] = None
    """Auto-generated summary of the call conversation"""

    superseded_by_call_id: Optional[str] = FieldInfo(alias="supersededByCallId", default=None)
    """ID of the call that superseded this one (if applicable)"""

    title: Optional[str] = None
    """Auto-generated title for the call based on content"""

    updated_at: Optional[str] = FieldInfo(alias="updatedAt", default=None)
    """Timestamp when the call record was last updated"""


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class CallListResponse(BaseModel):
    data: List[Data]

    pagination: Pagination

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "AgentListOptionsResponse",
    "Data",
    "DataLlm",
    "DataLlmModel",
    "DataLlmModelVoice",
    "DataStt",
    "DataSttModel",
    "DataTt",
    "DataTtModel",
    "DataTtModelSpeed",
    "DataVoiceIsolation",
    "DataVoiceIsolationProvider",
]


class DataLlmModelVoice(BaseModel):
    """A voice an agent can speak with."""

    id: str
    """The provider's id for the voice, sent as `tts.voiceId`"""

    accent: Optional[str]

    age: Literal["child", "teen", "adult", "senior"]

    description: Optional[str]

    gender: Optional[Literal["female", "male"]]

    label: str
    """Its name as people know it"""

    languages: List[str]
    """The languages it speaks, as ISO 639-1"""

    preview_url: Optional[str] = FieldInfo(alias="previewUrl")
    """A recording of the voice. Null when there is none."""


class DataLlmModel(BaseModel):
    id: str
    """Sent as `llm.model`"""

    cascade: bool
    """Runs between a transcriber and a voice, so it can be sent as `llm`"""

    chat: bool
    """Can run chats"""

    label: str
    """Its name as people know it"""

    realtime: bool
    """
    Hears and speaks by itself, so it can be a speech-to-speech model config in
    `settings.subAgents`
    """

    voices: List[DataLlmModelVoice]
    """A speech-to-speech model's own voices. Empty for the others."""


class DataLlm(BaseModel):
    label: str
    """Its name as people know it"""

    models: List[DataLlmModel]

    provider: str
    """Sent as `llm.provider`"""


class DataSttModel(BaseModel):
    id: str
    """Sent as `stt.model`"""

    label: str
    """Its name as people know it"""


class DataStt(BaseModel):
    default_model: str = FieldInfo(alias="defaultModel")
    """The id of the provider's current model"""

    label: str
    """Its name as people know it"""

    models: List[DataSttModel]

    provider: str
    """Sent as `stt.provider`"""


class DataTtModelSpeed(BaseModel):
    """The speeds the model takes. Null when its speed cannot be changed."""

    max: float

    min: float


class DataTtModel(BaseModel):
    id: str
    """Sent as `tts.model`"""

    label: str
    """Its name as people know it"""

    speed: Optional[DataTtModelSpeed]
    """The speeds the model takes. Null when its speed cannot be changed."""


class DataTt(BaseModel):
    default_model: str = FieldInfo(alias="defaultModel")
    """The id of the provider's current voice model"""

    default_voice: str = FieldInfo(alias="defaultVoice")
    """The id of the voice to start with"""

    label: str
    """Its name as people know it"""

    models: List[DataTtModel]

    provider: str
    """Sent as `tts.provider`"""

    voices: List[DataLlmModelVoice]
    """Voices to choose from. Your own voices with the provider work too, by their id."""


class DataVoiceIsolationProvider(BaseModel):
    added_delay_ms: int = FieldInfo(alias="addedDelayMs")
    """How much later each answer comes, in milliseconds"""

    description: str
    """What it does"""

    label: str
    """Its name as people know it"""

    limitation: str
    """Who it can leave out, in one short sentence"""

    price_per_minute_usd_micros: int = FieldInfo(alias="pricePerMinuteUsdMicros")
    """
    What a minute of a call costs on top, in millionths of a dollar. 0 is no extra
    charge.
    """

    provider: str
    """Sent as `settings.voiceIsolationProvider`"""


class DataVoiceIsolation(BaseModel):
    """What can isolate the caller's voice while `settings.voiceIsolationMode` is `ON`"""

    providers: List[DataVoiceIsolationProvider]


class Data(BaseModel):
    """What an agent Roark runs can be made of in this project."""

    llm: List[DataLlm]
    """The models an agent can think with"""

    stt: List[DataStt]
    """The transcribers an agent can hear with"""

    tts: List[DataTt]
    """The voices an agent can speak with"""

    voice_isolation: DataVoiceIsolation = FieldInfo(alias="voiceIsolation")
    """What can isolate the caller's voice while `settings.voiceIsolationMode` is `ON`"""


class AgentListOptionsResponse(BaseModel):
    data: Data
    """What an agent Roark runs can be made of in this project."""

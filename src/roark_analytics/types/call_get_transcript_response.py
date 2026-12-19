# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "CallGetTranscriptResponse",
    "Data",
    "DataEntry",
    "DataEntryOffScript",
    "DataEntryOffScriptStep",
    "DataParticipantUnionMember0",
    "DataParticipantUnionMember1",
    "DataParticipantUnionMember2",
    "DataParticipantUnionMember3",
]


class DataEntryOffScriptStep(BaseModel):
    """The flow step the attempt happened at. Null when the run’s flow cannot be read."""

    node_id: str = FieldInfo(alias="nodeId")
    """The step’s ID in the customer flow"""

    text: Optional[str]
    """What the step expected the agent to say or press"""


class DataEntryOffScript(BaseModel):
    """
    Only used for simulations: present only on entries of a simulation call that
    followed a strict scripted flow, never on production calls or chats. Set on the
    agent entry where your agent went off script (`part: ATTEMPT`) and on the
    simulated caller’s reaction to it (`part: REACTION`). A moment with no speech
    (the agent silent, keys pressed without a transcript line, the caller staying
    silent) gets its own entry with empty `text` and `startOffsetMs` equal to
    `endOffsetMs`. Absent on every other entry.
    """

    action: Optional[Literal["HANG_UP", "MOVE_ON", "ADAPT", "HANG_UP_INVALIDATE"]]
    """
    On the attempt that used up the policy: `HANG_UP` ended the call,
    `HANG_UP_INVALIDATE` ended it and invalidated the call, `MOVE_ON` went on to the
    next step, `ADAPT` let the caller improvise from there. Null otherwise, and
    always null on a `REACTION`.
    """

    attempt: Optional[int]
    """
    Which attempt at the step this was, from 1. Null for silence and on a keypad
    step that does not repeat.
    """

    cause: Optional[Literal["AGENT_SAID", "AGENT_PRESSED", "SILENCE"]]
    """
    On an `ATTEMPT`: `AGENT_SAID` the agent said something else, `AGENT_PRESSED` it
    pressed other keys, `SILENCE` it said nothing. Null on a `REACTION`.
    """

    max_attempts: Optional[int] = FieldInfo(alias="maxAttempts")
    """
    How many attempts the off-script policy allows at this step before its action
    runs
    """

    occurred_at: str = FieldInfo(alias="occurredAt")
    """
    When the attempt was judged off script. On a `REACTION`, that of the attempt it
    answers.
    """

    part: Literal["ATTEMPT", "REACTION"]
    """
    `ATTEMPT` on an agent entry: the agent said or pressed something other than what
    the step expects, or stayed silent where the step expects a line. `REACTION` on
    a caller entry: the simulated caller reacting to that attempt instead of
    following the script.
    """

    reaction: Optional[Literal["STAY_SILENT", "REPEAT", "RESPOND", "SAY"]]
    """
    How the simulated caller reacted: `REPEAT` said its last scripted line again,
    `RESPOND` answered in character, `SAY` spoke the policy’s fixed line,
    `STAY_SILENT` waited for the agent to try again. On an `ATTEMPT`, null when the
    attempt ended the step instead (see `action`).
    """

    step: Optional[DataEntryOffScriptStep]
    """The flow step the attempt happened at. Null when the run’s flow cannot be read."""


class DataEntry(BaseModel):
    """A single transcript entry"""

    end_offset_ms: int = FieldInfo(alias="endOffsetMs")
    """End time offset in milliseconds from the start of the conversation"""

    participant_id: Optional[str] = FieldInfo(alias="participantId")
    """
    ID of the conversation participant who produced this entry. References
    participants[].id.
    """

    role: Optional[Literal["AGENT", "CUSTOMER"]]
    """Convenience role derived from participant type"""

    start_offset_ms: int = FieldInfo(alias="startOffsetMs")
    """Start time offset in milliseconds from the start of the conversation"""

    text: str
    """Transcript text for this entry"""

    off_script: Optional[DataEntryOffScript] = FieldInfo(alias="offScript", default=None)
    """
    Only used for simulations: present only on entries of a simulation call that
    followed a strict scripted flow, never on production calls or chats. Set on the
    agent entry where your agent went off script (`part: ATTEMPT`) and on the
    simulated caller’s reaction to it (`part: REACTION`). A moment with no speech
    (the agent silent, keys pressed without a transcript line, the caller staying
    silent) gets its own entry with empty `text` and `startOffsetMs` equal to
    `endOffsetMs`. Absent on every other entry.
    """


class DataParticipantUnionMember0(BaseModel):
    """An agent participant"""

    id: str
    """Conversation participant ID"""

    agent_id: Optional[str] = FieldInfo(alias="agentId")
    """ID of the agent entity"""

    type: Literal["AGENT"]


class DataParticipantUnionMember1(BaseModel):
    """A customer participant"""

    id: str
    """Conversation participant ID"""

    customer_id: Optional[str] = FieldInfo(alias="customerId")
    """ID of the conversation customer record"""

    type: Literal["CUSTOMER"]


class DataParticipantUnionMember2(BaseModel):
    """A simulated customer participant"""

    id: str
    """Conversation participant ID"""

    customer_id: Optional[str] = FieldInfo(alias="customerId")
    """ID of the conversation customer record"""

    type: Literal["SIMULATED_CUSTOMER"]


class DataParticipantUnionMember3(BaseModel):
    """A background speaker participant"""

    id: str
    """Conversation participant ID"""

    type: Literal["BACKGROUND_SPEAKER"]


class Data(BaseModel):
    """Call transcript response"""

    entries: List[DataEntry]
    """Ordered list of transcript entries from the call"""

    participants: List[
        Union[
            DataParticipantUnionMember0,
            DataParticipantUnionMember1,
            DataParticipantUnionMember2,
            DataParticipantUnionMember3,
        ]
    ]
    """All participants in this transcript, referenced by participantId on each entry"""

    transcription_source: Optional[
        Literal["ROARK_POST_CALL", "SIMULATION_AGENT_REALTIME", "CUSTOMER_AGENT_REALTIME"]
    ] = FieldInfo(alias="transcriptionSource")
    """
    The transcription source used for this transcript. Null if no transcript is
    available.
    """


class CallGetTranscriptResponse(BaseModel):
    data: Data
    """Call transcript response"""

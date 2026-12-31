# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "ToolUpdateParams",
    "Calendar",
    "CalendarAppointmentType",
    "CalendarMessage",
    "Device",
    "Input",
    "Mcp",
    "Runtime",
    "RuntimeRequest",
    "RuntimeRequestHeader",
    "Transfer",
    "TransferBriefingUnionMember0",
    "TransferBriefingUnionMember1",
    "TransferDestinationUnionMember0",
    "TransferDestinationUnionMember1",
    "TransferDestinationUnionMember2",
    "TransferMessage",
]


class CalendarAppointmentType(TypedDict, total=False):
    name: Required[str]

    calendar_target_id: Annotated[Optional[str], PropertyInfo(alias="calendarTargetId")]
    """For a calendar with no scheduling of its own: the bookable target to book into"""

    duration_minutes: Annotated[Optional[int], PropertyInfo(alias="durationMinutes")]

    event_type_id: Annotated[Optional[int], PropertyInfo(alias="eventTypeId")]
    """For Cal.com: the event type to book"""

    event_type_uri: Annotated[Optional[str], PropertyInfo(alias="eventTypeUri")]
    """For Calendly: the event type to book, by URI"""

    go_high_level_calendar: Annotated[Optional[str], PropertyInfo(alias="goHighLevelCalendar")]
    """For GoHighLevel: the calendar to book into, by its own id"""

    when_to_use: Annotated[Optional[str], PropertyInfo(alias="whenToUse")]


class CalendarMessage(TypedDict, total=False):
    before: Optional[str]

    failure: Optional[str]

    slow: Optional[str]


class Calendar(TypedDict, total=False):
    """
    Makes this a calendar tool, which Roark runs against a connected calendar: it
    takes no runtime and no inputs. Omit or null for any other tool; on update,
    omitting it makes the tool an ordinary one.
    """

    appointment_types: Required[Annotated[Iterable[CalendarAppointmentType], PropertyInfo(alias="appointmentTypes")]]

    calendar_connection_id: Required[Annotated[str, PropertyInfo(alias="calendarConnectionId")]]

    operation: Required[
        Literal["CHECK_AVAILABILITY", "BOOK", "LOOKUP_BOOKING", "RESCHEDULE", "CANCEL", "LIST_BOOKINGS"]
    ]

    messages: CalendarMessage

    simulate: bool


class Device(TypedDict, total=False):
    """
    Makes this a device tool: the device the conversation is on runs it, with the
    inputs the agent fills in. It takes no runtime, no calendar, no MCP server and
    no transfer. Only a conversation started with channel device can use it. On
    update, omitting it makes the tool an ordinary one.
    """

    changes_data: Annotated[bool, PropertyInfo(alias="changesData")]

    messages: CalendarMessage

    timeout_ms: Annotated[Optional[int], PropertyInfo(alias="timeoutMs")]
    """How long the agent waits for the device, 1000 to 30000 ms. Omit for 10 seconds."""


class Input(TypedDict, total=False):
    name: Required[str]

    type: Required[Literal["string", "number", "boolean"]]

    description: str

    required: bool


class Mcp(TypedDict, total=False):
    """
    Makes this a tool on one of the project's MCP servers: it takes no runtime, no
    inputs and no calendar, and the description replaces the server's own. On
    update, omitting it makes the tool an ordinary one.
    """

    mcp_server_id: Required[Annotated[str, PropertyInfo(alias="mcpServerId")]]

    tool: Required[str]
    """The tool as the server names it"""

    messages: CalendarMessage


class RuntimeRequestHeader(TypedDict, total=False):
    name: Required[str]

    value: Required[str]


class RuntimeRequest(TypedDict, total=False):
    url: Required[str]

    body: Optional[str]

    headers: Iterable[RuntimeRequestHeader]

    method: Literal["POST", "PUT", "PATCH", "GET", "DELETE"]

    timeout_ms: Annotated[Optional[int], PropertyInfo(alias="timeoutMs")]


class Runtime(TypedDict, total=False):
    """Omit or null for a tool that is only graded"""

    request: Required[RuntimeRequest]

    changes_data: Annotated[bool, PropertyInfo(alias="changesData")]

    messages: CalendarMessage

    response_fields: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="responseFields")]


class TransferDestinationUnionMember0(TypedDict, total=False):
    number: Required[str]
    """US and Canada for now: +1 and ten digits"""

    type: Required[Literal["NUMBER"]]

    extension: Optional[str]
    """
    Keys pressed once the line answers: 0-9, A-D, *, #, and w (half a second) or W
    (a second) to wait
    """


class TransferDestinationUnionMember1(TypedDict, total=False):
    type: Required[Literal["SIP"]]

    uri: Required[str]

    headers: Iterable[RuntimeRequestHeader]
    """X- headers sent with the call. X-Roark- is reserved."""


class TransferDestinationUnionMember2(TypedDict, total=False):
    request: Required[RuntimeRequest]
    """
    Sent when the agent transfers, with the inputs and a reason. Your server answers
    200 with { "destination": "+14155550100" } or a sip: address, and may add
    "extension". To keep the caller with the agent, answer { "error": "what the
    agent tells the caller" }.
    """

    type: Required[Literal["LOOKUP"]]


class TransferBriefingUnionMember0(TypedDict, total=False):
    text: Required[str]

    type: Required[Literal["TEXT"]]


class TransferBriefingUnionMember1(TypedDict, total=False):
    type: Required[Literal["SUMMARY"]]


class TransferMessage(TypedDict, total=False):
    before: Optional[str]

    failure: Optional[str]


class Transfer(TypedDict, total=False):
    destination: Required[
        Union[TransferDestinationUnionMember0, TransferDestinationUnionMember1, TransferDestinationUnionMember2]
    ]

    briefing: Union[TransferBriefingUnionMember0, TransferBriefingUnionMember1, None]
    """
    What the person hears before the caller is connected, in the agent voice: {
    "type": "TEXT", "text": "..." } (up to 300 characters) or { "type": "SUMMARY" }
    for two sentences on the call so far. Leave it out or null to put the caller
    straight through. Not available on speech-to-speech models.
    """

    messages: TransferMessage


class ToolUpdateParams(TypedDict, total=False):
    description: Required[str]
    """When the agent should use the tool"""

    name: Required[str]

    agent_id: Annotated[Optional[str], PropertyInfo(alias="agentId")]

    calendar: Optional[Calendar]
    """
    Makes this a calendar tool, which Roark runs against a connected calendar: it
    takes no runtime and no inputs. Omit or null for any other tool; on update,
    omitting it makes the tool an ordinary one.
    """

    device: Optional[Device]
    """
    Makes this a device tool: the device the conversation is on runs it, with the
    inputs the agent fills in. It takes no runtime, no calendar, no MCP server and
    no transfer. Only a conversation started with channel device can use it. On
    update, omitting it makes the tool an ordinary one.
    """

    expected_result: Annotated[Optional[str], PropertyInfo(alias="expectedResult")]

    in_tests: Annotated[Optional[Literal["REAL", "MOCK"]], PropertyInfo(alias="inTests")]
    """
    What the tool does in tests: `REAL` really calls it, `MOCK` never does, and
    `null` takes the choice back. Only for a tool with `runtime` or `mcp`: a choice
    is refused with 400 on any other. Leave it out on an update to keep what is
    chosen. Leave it out on a new tool and it starts as `MOCK` when a real call
    could change data (`runtime.changesData`, or an `mcp` tool whose server does not
    say that it only reads), and with no choice otherwise, which really calls it.
    Send `null` to start one with no choice.
    """

    inputs: Iterable[Input]

    invocation_criteria: Annotated[Optional[str], PropertyInfo(alias="invocationCriteria")]

    mcp: Optional[Mcp]
    """
    Makes this a tool on one of the project's MCP servers: it takes no runtime, no
    inputs and no calendar, and the description replaces the server's own. On
    update, omitting it makes the tool an ordinary one.
    """

    runtime: Optional[Runtime]
    """Omit or null for a tool that is only graded"""

    transfer: Optional[Transfer]
    """
    Makes this a transfer tool: the agent puts the caller through to a person. It
    takes no runtime, no calendar and no MCP server, and inputs only with a LOOKUP
    destination (the inputs are sent in its request). Use only a number, SIP address
    or URL the user gave: never make one up, since a wrong destination puts real
    callers through to a stranger. On update, omitting it makes the tool an ordinary
    one.
    """

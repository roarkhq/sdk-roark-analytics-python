# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "ToolListResponse",
    "Data",
    "DataCalendar",
    "DataCalendarAppointmentType",
    "DataCalendarMessage",
    "DataDevice",
    "DataInput",
    "DataMcp",
    "DataRuntime",
    "DataRuntimeRequest",
    "DataRuntimeRequestHeader",
    "DataTransfer",
    "DataTransferMessage",
    "ToolTransferLookupDestination",
    "ToolTransferNumberDestination",
    "ToolTransferSipDestination",
    "ToolTransferSummaryBriefing",
    "ToolTransferTextBriefing",
]


class DataCalendarAppointmentType(BaseModel):
    calendar_target_id: Optional[str] = FieldInfo(alias="calendarTargetId")
    """
    For a calendar with no scheduling of its own: the bookable target it books into,
    which carries the duration, buffers, notice, horizon and weekly hours
    """

    duration_minutes: Optional[int] = FieldInfo(alias="durationMinutes")
    """Only for an event type offering several durations"""

    event_type_id: Optional[int] = FieldInfo(alias="eventTypeId")
    """For Cal.com: the event type it books"""

    event_type_uri: Optional[str] = FieldInfo(alias="eventTypeUri")
    """For Calendly: the event type it books, which Calendly names by URI"""

    go_high_level_calendar: Optional[str] = FieldInfo(alias="goHighLevelCalendar")
    """For GoHighLevel: the calendar it books into, by its own id"""

    name: str
    """What the agent passes to name it"""

    when_to_use: Optional[str] = FieldInfo(alias="whenToUse")
    """The line that tells the agent when it applies"""


class DataCalendarMessage(BaseModel):
    before: Optional[str]
    """Said as the request goes out"""

    failure: Optional[str]
    """Given to the agent to say when the request fails"""

    slow: Optional[str]
    """Said once if the request is slow"""


class DataCalendar(BaseModel):
    """What a calendar tool books into. Roark runs it; it has no runtime."""

    appointment_types: List[DataCalendarAppointmentType] = FieldInfo(alias="appointmentTypes")
    """The kinds of appointment the tool may reach"""

    calendar_connection_id: str = FieldInfo(alias="calendarConnectionId")
    """The connected calendar the tool books on"""

    messages: DataCalendarMessage

    operation: Literal["CHECK_AVAILABILITY", "BOOK", "LOOKUP_BOOKING", "RESCHEDULE", "CANCEL", "LIST_BOOKINGS"]
    """The one action this tool takes on the calendar"""

    simulate: bool
    """Every call books on a simulated calendar instead of the customer's"""


class DataDevice(BaseModel):
    """
    A tool the device the conversation is on runs, such as a light switch or a
    sensor read. It has no runtime: the agent sends the call to the device and waits
    for its answer. Only a conversation started with channel device can use it.
    """

    changes_data: bool = FieldInfo(alias="changesData")
    """
    The tool changes something: its call is not abandoned when the person
    interrupts.
    """

    messages: DataCalendarMessage

    timeout_ms: Optional[int] = FieldInfo(alias="timeoutMs")
    """
    How long the agent waits for the device to answer, 1000 to 30000 ms. Null waits
    10 seconds.
    """


class DataInput(BaseModel):
    description: Optional[str]
    """What the input is, so the agent fills it in right"""

    name: str
    """The input name, as the agent passes it"""

    required: bool
    """The agent must pass it"""

    type: Literal["string", "number", "boolean"]
    """string, number or boolean"""


class DataMcp(BaseModel):
    """
    A tool on one of the project's MCP servers. The server runs it and defines its
    arguments.
    """

    mcp_server_id: str = FieldInfo(alias="mcpServerId")
    """The MCP server the tool calls"""

    messages: DataCalendarMessage

    tool: str
    """The tool as the server names it"""


class DataRuntimeRequestHeader(BaseModel):
    name: str

    value: str


class DataRuntimeRequest(BaseModel):
    body: Optional[str]
    """
    JSON body template. Null sends the inputs as the body (POST, PUT, PATCH) or the
    query (GET, DELETE).
    """

    headers: List[DataRuntimeRequestHeader]

    method: Literal["POST", "PUT", "PATCH", "GET", "DELETE"]

    timeout_ms: Optional[int] = FieldInfo(alias="timeoutMs")
    """How long the agent waits, 1000 to 30000 ms"""

    url: str
    """
    https URL. Placeholders {{args.<input>}} and {{conversation.*}} (id, direction,
    modality, agentNumber, customerNumber, startedAt) may appear in the path and
    query.
    """


class DataRuntime(BaseModel):
    """What a hosted agent sends and says when it calls the tool"""

    changes_data: bool = FieldInfo(alias="changesData")
    """
    The tool books, cancels or sends something: its call is not abandoned when the
    caller interrupts, and each request carries an Idempotency-Key.
    """

    messages: DataCalendarMessage

    request: DataRuntimeRequest

    response_fields: Optional[List[str]] = FieldInfo(alias="responseFields")
    """
    Dot paths into the JSON response the agent is given. Null gives it the whole
    response.
    """


class ToolTransferTextBriefing(BaseModel):
    text: str

    type: Literal["TEXT"]


class ToolTransferSummaryBriefing(BaseModel):
    type: Literal["SUMMARY"]


class ToolTransferNumberDestination(BaseModel):
    extension: Optional[str]
    """Keys pressed once the line answers"""

    number: str

    type: Literal["NUMBER"]


class ToolTransferSipDestination(BaseModel):
    headers: List[DataRuntimeRequestHeader]
    """X- headers sent with the call"""

    type: Literal["SIP"]

    uri: str


class ToolTransferLookupDestination(BaseModel):
    request: DataRuntimeRequest

    type: Literal["LOOKUP"]


class DataTransferMessage(BaseModel):
    before: Optional[str]
    """Said before the caller is put through"""

    failure: Optional[str]
    """Given to the agent to say when nobody picks up"""


class DataTransfer(BaseModel):
    """Where a transfer tool puts the caller through. Roark runs it; it has no runtime."""

    briefing: Union[ToolTransferTextBriefing, ToolTransferSummaryBriefing, None]
    """
    What the person hears before the caller is connected, in the agent voice: TEXT
    says your words, SUMMARY says two sentences on the call so far. Null puts the
    caller straight through.
    """

    destination: Union[ToolTransferNumberDestination, ToolTransferSipDestination, ToolTransferLookupDestination]
    """
    Where the call goes: a fixed NUMBER or SIP address, or LOOKUP, which sends the
    request when the agent transfers and dials the destination your server answers.
    """

    messages: DataTransferMessage


class Data(BaseModel):
    id: str

    agent_id: Optional[str] = FieldInfo(alias="agentId")
    """The agent the tool is scoped to; null for the project"""

    calendar: Optional[DataCalendar]
    """Null for every tool that is not a calendar tool"""

    created_at: str = FieldInfo(alias="createdAt")

    description: Optional[str]

    device: Optional[DataDevice]
    """Null for every tool that is not a device tool"""

    expected_result: Optional[str] = FieldInfo(alias="expectedResult")
    """How it should handle the result, for grading"""

    in_tests: Optional[Literal["REAL", "MOCK"]] = FieldInfo(alias="inTests")
    """
    What a tool with a `runtime` or `mcp` does in tests of an agent hosted on Roark:
    `REAL` really calls it, `MOCK` never does and gives its mock answers (the tool
    fixtures), or "Done." without one that fits. Null when nobody chose: it is then
    really called. A new tool that changes data starts as `MOCK`. A flow with its
    own answers for the tool always mocks it. Always null for any other tool: a
    device tool is always mocked, and calendar and transfer tools are acted out.
    """

    inputs: List[DataInput]

    invocation_criteria: Optional[str] = FieldInfo(alias="invocationCriteria")
    """When the agent should call it, for grading"""

    mcp: Optional[DataMcp]
    """Null for every tool that is not an MCP tool"""

    name: str

    runtime: Optional[DataRuntime]
    """Null for a tool that is only graded"""

    source: Literal["CUSTOM", "SYSTEM"]
    """
    SYSTEM for a built-in tool. Calls record them, but an agent hosted on Roark is
    never given one as a tool: it presses keys where its prompt has a
    `#{press_keys:...}` action, ends the call by its end detection reasons, and
    hands off through its handoffs.
    """

    system_key: Optional[str] = FieldInfo(alias="systemKey")
    """The stable key of a built-in tool, such as dtmf (the keypad) or end_call"""

    transfer: Optional[DataTransfer]
    """Null for every tool that is not a transfer tool"""

    updated_at: str = FieldInfo(alias="updatedAt")

    version: Optional[int]
    """The latest version; null before any is declared"""


class ToolListResponse(BaseModel):
    data: List[Data]

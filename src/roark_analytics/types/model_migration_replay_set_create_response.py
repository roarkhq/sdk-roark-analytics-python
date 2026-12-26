# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "ModelMigrationReplaySetCreateResponse",
    "Data",
    "DataReplaySet",
    "DataReplaySetAwaitingUpload",
    "DataReplaySetFile",
    "DataReplaySetIssue",
    "DataReplaySetPrompt",
    "DataReplaySetPromptRecordedModel",
    "DataReplaySetPromptTokenCheck",
    "DataReplaySetSkipped",
    "DataReplaySetTokenCheck",
    "DataReplaySetTokenCheckUnchecked",
    "DataReplaySetUnusable",
    "DataReplaySetWarning",
    "DataUpload",
    "DataUploadHeader",
]


class DataReplaySetAwaitingUpload(BaseModel):
    """
    Set while the status is AWAITING_UPLOAD: the set is checked only once `POST
    /v1/model-migration/replay-set/{replaySetId}/submit` is called, even after its
    file has arrived. Null for any other status.
    """

    file_received: Optional[bool] = FieldInfo(alias="fileReceived")
    """
    Whether a file of the declared size has reached the upload link. Null in a list,
    which does not look, and when storage could not be checked.
    """

    next_step: str = FieldInfo(alias="nextStep")
    """What the set still needs, in words, to show as it is."""


class DataReplaySetFile(BaseModel):
    file_count: int = FieldInfo(alias="fileCount")

    outcome: Literal[
        "READ",
        "NO_REQUESTS",
        "NOT_READ",
        "NOT_JSON",
        "TOO_LARGE",
        "OVER_LIMIT",
        "UNSAFE_NAME",
        "ENCRYPTED",
        "UNSUPPORTED_COMPRESSION",
        "NESTED_ZIP",
        "DAMAGED",
    ]


class DataReplaySetIssue(BaseModel):
    file: Optional[str]

    line: int

    path: str

    reason: str


class DataReplaySetPromptRecordedModel(BaseModel):
    model: str

    recorded_name: str = FieldInfo(alias="recordedName")

    request_count: int = FieldInfo(alias="requestCount")

    usable_request_count: int = FieldInfo(alias="usableRequestCount")


class DataReplaySetPromptTokenCheck(BaseModel):
    checked_request_count: int = FieldInfo(alias="checkedRequestCount")

    differing_request_count: int = FieldInfo(alias="differingRequestCount")

    unchecked_request_count: int = FieldInfo(alias="uncheckedRequestCount")


class DataReplaySetPrompt(BaseModel):
    api_family: Optional[Literal["CHAT_COMPLETIONS", "RESPONSES"]] = FieldInfo(alias="apiFamily")

    baseline_model: Optional[str] = FieldInfo(alias="baselineModel")

    baseline_recorded_name: Optional[str] = FieldInfo(alias="baselineRecordedName")

    conversation_count: int = FieldInfo(alias="conversationCount")

    documented: bool

    key: str

    kind: Optional[Literal["AGENT_TURN", "ROUTER", "GUARD", "SIGNAL", "OTHER", "FILLER"]]

    models: List[str]

    name: str

    recorded_models: List[DataReplaySetPromptRecordedModel] = FieldInfo(alias="recordedModels")

    request_count: int = FieldInfo(alias="requestCount")

    token_check: Optional[DataReplaySetPromptTokenCheck] = FieldInfo(alias="tokenCheck")

    usable_request_count: int = FieldInfo(alias="usableRequestCount")


class DataReplaySetSkipped(BaseModel):
    reason: Literal[
        "NOT_UTF_8",
        "TOO_LONG",
        "NOT_JSON",
        "NOT_A_REQUEST",
        "DUPLICATE_REQUEST_ID",
        "WARM_UP",
        "INPUT_NOT_RECORDED",
        "PROMPT_NOT_IN_PACKAGE",
    ]

    record_count: int = FieldInfo(alias="recordCount")


class DataReplaySetTokenCheckUnchecked(BaseModel):
    reason: Literal["NO_USAGE", "MODEL_NOT_KNOWN", "NOT_TEXT", "TOO_LONG", "TOO_FEW", "OUT_OF_TIME"]

    request_count: int = FieldInfo(alias="requestCount")


class DataReplaySetTokenCheck(BaseModel):
    """
    Whether the rebuilt requests have the tokens their answers report. Null for a
    set that is not READY.
    """

    checked_request_count: int = FieldInfo(alias="checkedRequestCount")

    differing_lines: List[int] = FieldInfo(alias="differingLines")

    differing_request_count: int = FieldInfo(alias="differingRequestCount")

    unchecked: List[DataReplaySetTokenCheckUnchecked]


class DataReplaySetUnusable(BaseModel):
    reason: Literal[
        "NO_INPUT",
        "CANCELLED",
        "NO_RESPONSE",
        "PREVIOUS_RESPONSE",
        "PROVIDER_SIDE_REFERENCE",
        "BUILT_IN_TOOL",
        "SEVERAL_ANSWERS",
    ]

    request_count: int = FieldInfo(alias="requestCount")


class DataReplaySetWarning(BaseModel):
    detail: str

    kind: Literal[
        "FEW_REQUESTS",
        "MIXED_MODELS",
        "GROUPED_BY_PROMPT_TEXT",
        "KIND_NOT_STATED",
        "ROUTER_ANSWERS_NOT_GIVEN",
        "NO_TURNS",
        "NO_USAGE",
        "NO_TIMINGS",
        "TOKEN_COUNT_DIFFERS",
        "FINE_TUNED_MODEL",
        "RECORDED_REASONING_LEFT_OUT",
    ]

    prompt_key: Optional[str] = FieldInfo(alias="promptKey")

    request_count: int = FieldInfo(alias="requestCount")


class DataReplaySet(BaseModel):
    """A file of recorded requests and what a check of it found"""

    id: str

    awaiting_upload: Optional[DataReplaySetAwaitingUpload] = FieldInfo(alias="awaitingUpload")
    """
    Set while the status is AWAITING_UPLOAD: the set is checked only once `POST
    /v1/model-migration/replay-set/{replaySetId}/submit` is called, even after its
    file has arrived. Null for any other status.
    """

    byte_count: int = FieldInfo(alias="byteCount")

    check_out_of_date: bool = FieldInfo(alias="checkOutOfDate")
    """
    A READY set checked by an earlier version of the check: what it found may differ
    from what the check finds today. An estimate or a start checks it again from the
    same file while that file is kept and no migration has used it (it is then
    CHECKING for a minute or so). Otherwise, upload it again for a current check.
    """

    checked_at: Optional[str] = FieldInfo(alias="checkedAt")
    """When the check ended (ISO 8601)."""

    conversation_count: Optional[int] = FieldInfo(alias="conversationCount")

    created_at: str = FieldInfo(alias="createdAt")
    """When the set was made (ISO 8601)."""

    files: List[DataReplaySetFile]
    """
    For a zip: its files by what became of them. READ, NO_REQUESTS, NOT_READ (only
    .json, .jsonl and .ndjson are read; in a call-trace package, only its manifest,
    the documents it names and its traces), NOT_JSON, TOO_LARGE, OVER_LIMIT,
    UNSAFE_NAME, ENCRYPTED, UNSUPPORTED_COMPRESSION, NESTED_ZIP, DAMAGED. Empty for
    anything else.
    """

    format: Optional[Literal["JSON_LINES", "JSON", "ZIP"]]
    """
    How the file was written. JSON_LINES: one request a line. JSON: one document, an
    array of requests or one request. ZIP: a zip of JSON and JSON Lines files. Null
    until checked.
    """

    issues: List[DataReplaySetIssue]
    """
    The first 50 reasons records were skipped: the file inside a zip (null
    otherwise), the line or array item from 1 (0 for the whole file), where in it,
    and why. A reason never repeats a value from the file.
    """

    models: List[str]
    """The models the requests were recorded on."""

    name: str

    prompts: List[DataReplaySetPrompt]
    """
    Per prompt: its requests, the model it is compared with, and the API family it
    uses.
    """

    refused_line_count: int = FieldInfo(alias="refusedLineCount")
    """Records skipped in all."""

    refused_reason: Optional[
        Literal[
            "NO_FILE",
            "EMPTY",
            "INVALID_LINES",
            "TOO_MANY_REQUESTS",
            "TOO_MANY_PROMPTS",
            "CHECK_FAILED",
            "NOTHING_USABLE",
            "TOO_MANY_RECORDS",
        ]
    ] = FieldInfo(alias="refusedReason")
    """
    NOTHING_USABLE: no record is a request that can be replayed. TOO_MANY_REQUESTS:
    more requests than one set holds. TOO_MANY_RECORDS: more records than a check
    reads, counting those that are not requests. EMPTY and INVALID_LINES are given
    only on sets checked before NOTHING_USABLE.
    """

    request_count: Optional[int] = FieldInfo(alias="requestCount")
    """Requests in the file. Null until checked."""

    shapes: List[Literal["RECORDED_REQUESTS", "BATCH_FILES", "REQUEST_RESPONSE_PAIRS", "CALL_TRACE_PACKAGE"]]
    """
    The shapes the records were written in, each converted to recorded requests:
    RECORDED_REQUESTS (Roark's own), BATCH_FILES (batch API input lines with their
    answers from the output lines that share a custom_id), REQUEST_RESPONSE_PAIRS
    (logged requests with their answers), CALL_TRACE_PACKAGE (call traces whose
    system prompts and tools are in documents named by a manifest). Empty until
    checked.
    """

    skipped: List[DataReplaySetSkipped]
    """
    Records that were not read as requests, by reason: NOT_UTF_8, TOO_LONG,
    NOT_JSON, NOT_A_REQUEST (`issues` says how), DUPLICATE_REQUEST_ID, WARM_UP (made
    only to warm the provider's cache), INPUT_NOT_RECORDED (the export has the
    answer but not what was sent), PROMPT_NOT_IN_PACKAGE (a call trace names a
    system prompt its package does not document). A record is a line, an item of a
    JSON array, or a request of a call trace. Skipped records never refuse a set by
    themselves.
    """

    status: Literal["AWAITING_UPLOAD", "CHECKING", "READY", "REFUSED"]
    """
    AWAITING_UPLOAD: waiting for the file and the submit; `awaitingUpload` says
    which. CHECKING: being read, which can wait its turn; ask again. READY: it can
    be used. REFUSED: it cannot; make a new set and upload again.
    """

    submitted_at: Optional[str] = FieldInfo(alias="submittedAt")
    """When the file was submitted (ISO 8601)."""

    token_check: Optional[DataReplaySetTokenCheck] = FieldInfo(alias="tokenCheck")
    """
    Whether the rebuilt requests have the tokens their answers report. Null for a
    set that is not READY.
    """

    unusable: List[DataReplaySetUnusable]
    """Accepted requests that cannot be replayed, by reason."""

    usable_request_count: Optional[int] = FieldInfo(alias="usableRequestCount")
    """Requests that can be replayed and compared. Null until checked."""

    warnings: List[DataReplaySetWarning]
    """What the file does not cover well. A warning never refuses a set."""


class DataUploadHeader(BaseModel):
    """
    Send exactly these headers, whatever the file is: JSON Lines, a JSON document,
    or a zip of them. Any other size or type is refused by the link.
    """

    content_length: str = FieldInfo(alias="Content-Length")
    """The `byteCount` the set was made with."""

    content_type: Literal["application/x-ndjson"] = FieldInfo(alias="Content-Type")


class DataUpload(BaseModel):
    """
    Where and how to send the file: one PUT of the whole file as the body, nothing
    else. Then submit the set.
    """

    expires_at: str = FieldInfo(alias="expiresAt")
    """When the link stops working, 15 minutes after it was made (ISO 8601)."""

    headers: DataUploadHeader
    """
    Send exactly these headers, whatever the file is: JSON Lines, a JSON document,
    or a zip of them. Any other size or type is refused by the link.
    """

    method: Literal["PUT"]

    url: str
    """The signed link to send the file to."""


class Data(BaseModel):
    """The new set and where to send its file"""

    replay_set: DataReplaySet = FieldInfo(alias="replaySet")
    """A file of recorded requests and what a check of it found"""

    upload: DataUpload
    """
    Where and how to send the file: one PUT of the whole file as the body, nothing
    else. Then submit the set.
    """


class ModelMigrationReplaySetCreateResponse(BaseModel):
    data: Data
    """The new set and where to send its file"""

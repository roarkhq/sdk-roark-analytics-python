# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["KnowledgeBaseListResponse", "Data", "Pagination"]


class Data(BaseModel):
    """
    A customer-uploaded reference document. Agents answer from it, and metrics use
    it as ground truth at evaluation time.
    """

    id: str
    """Unique identifier of the knowledge base."""

    byte_size: int = FieldInfo(alias="byteSize")
    """
    Size of the content the model will read at evaluation time. For FILE this is the
    EXTRACTED text size, not the original PDF size.
    """

    content_hash: Optional[str] = FieldInfo(alias="contentHash")
    """
    SHA-256 of the content. Stable across whitespace-equivalent edits for JSON
    (pretty-printed before hashing). Use it to detect change without diffing the
    content.
    """

    created_at: str = FieldInfo(alias="createdAt")
    """Creation timestamp in ISO 8601 format."""

    description: Optional[str]
    """Optional customer-supplied description."""

    error_message: Optional[str] = FieldInfo(alias="errorMessage")
    """When `status` is FAILED, the reason. Null otherwise."""

    index_failed: bool = FieldInfo(alias="indexFailed")
    """
    Writing the search index of the current content failed. Saving or uploading the
    content again retries it.
    """

    indexed: bool
    """
    Whether the current content can be searched. Agents search every knowledge base
    they use, so publishing an agent with it waits until this is true.
    """

    mime_type: Optional[str] = FieldInfo(alias="mimeType")
    """For FILE source: the mime type of the uploaded file. Null for TEXT/JSON/URL."""

    name: str
    """Customer-supplied name. Unique within the project."""

    original_filename: Optional[str] = FieldInfo(alias="originalFilename")
    """For FILE source: the customer-supplied filename. Null for TEXT/JSON/URL."""

    source_type: Literal["TEXT", "FILE", "JSON", "URL"] = FieldInfo(alias="sourceType")
    """
    How the knowledge base content was provided. TEXT/JSON are stored as-is; FILE
    was uploaded and its text content extracted (PDF → text); URL was scraped from a
    webpage into markdown.
    """

    source_url: Optional[str] = FieldInfo(alias="sourceUrl")
    """
    For URL source: the page that was scraped into markdown. Null for
    TEXT/JSON/FILE.
    """

    status: Literal["READY", "PROCESSING", "PENDING_UPLOAD", "FAILED"]
    """
    Lifecycle of the knowledge base. READY means the content is available to
    metrics. PROCESSING is set during PDF text extraction. FAILED means extraction
    errored — see `errorMessage`.
    """

    updated_at: str = FieldInfo(alias="updatedAt")
    """Last update timestamp in ISO 8601 format."""


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class KnowledgeBaseListResponse(BaseModel):
    data: List[Data]

    pagination: Pagination

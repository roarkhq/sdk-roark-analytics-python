# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["KnowledgeBaseCreateParams"]


class KnowledgeBaseCreateParams(TypedDict, total=False):
    name: Required[str]
    """Customer-facing name. Unique within the project. Required."""

    source_type: Required[Annotated[Literal["TEXT", "FILE", "JSON", "URL"], PropertyInfo(alias="sourceType")]]
    """
    How the content is provided: TEXT or JSON inline in `content`, FILE as
    `contentBase64`, URL as a public page in `url` that is read once into markdown.
    """

    content: Optional[str]
    """
    For TEXT: raw markdown/text. For JSON: a JSON string (validated server-side and
    re-formatted with stable whitespace). Required for TEXT and JSON; omit for FILE.
    """

    content_base64: Annotated[Optional[str], PropertyInfo(alias="contentBase64")]
    """
    For FILE: base64-encoded file bytes. Required for FILE. Max 10 MB after
    decoding. PDFs are text-extracted server-side; image-only PDFs are rejected.
    """

    description: Optional[str]
    """Optional short blurb shown in pickers."""

    filename: Optional[str]
    """
    For FILE: customer-supplied filename (informational only — used for download
    links).
    """

    mime_type: Annotated[
        Optional[Literal["application/pdf", "text/plain", "text/markdown"]], PropertyInfo(alias="mimeType")
    ]
    """
    For FILE: mime type of the uploaded file. Only `application/pdf`, `text/plain`,
    and `text/markdown` are accepted.
    """

    url: Optional[str]
    """
    For URL: the public page to read. Required for URL. It is read once, when the
    knowledge base is created.
    """

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["PhoneNumberEndUserCreateDocumentUploadParams"]


class PhoneNumberEndUserCreateDocumentUploadParams(TypedDict, total=False):
    byte_size: Required[Annotated[int, PropertyInfo(alias="byteSize")]]
    """The file size in bytes, at most 4 MB"""

    content_type: Required[
        Annotated[Literal["application/pdf", "image/jpeg", "image/png"], PropertyInfo(alias="contentType")]
    ]
    """application/pdf, image/jpeg or image/png"""

    filename: Required[str]

    kind: Required[Literal["PASSPORT", "ID_CARD", "INCORPORATION_CERT", "UTILITY_BILL"]]
    """
    PASSPORT or ID_CARD proves a person, INCORPORATION_CERT a business, and
    UTILITY_BILL (dated within the last six months) the address
    """

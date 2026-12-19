# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["PhoneNumberEndUserCreateParams", "Address", "Document", "Identity"]


class Address(TypedDict, total=False):
    city: Required[str]

    postal_code: Required[Annotated[str, PropertyInfo(alias="postalCode")]]

    street: Required[str]

    building: str


class Document(TypedDict, total=False):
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

    upload_key: Required[Annotated[str, PropertyInfo(alias="uploadKey")]]
    """From POST /v1/phone-number/end-user/document-upload"""


class Identity(TypedDict, total=False):
    contact_phone: Required[Annotated[str, PropertyInfo(alias="contactPhone")]]
    """E.164"""

    first_name: Required[Annotated[str, PropertyInfo(alias="firstName")]]
    """The person, or the business contact person"""

    last_name: Required[Annotated[str, PropertyInfo(alias="lastName")]]

    type: Required[Literal["PERSON", "BUSINESS"]]
    """PERSON or BUSINESS"""

    company_name: Annotated[str, PropertyInfo(alias="companyName")]
    """Required for a business"""


class PhoneNumberEndUserCreateParams(TypedDict, total=False):
    address: Required[Address]

    country: Required[Literal["MT"]]
    """ISO 3166-1 alpha-2 country whose numbers must name an end user. MT only."""

    documents: Required[Iterable[Document]]
    """
    A PASSPORT or ID_CARD for a person, or an INCORPORATION_CERT for a business, and
    one UTILITY_BILL for the address
    """

    identity: Required[Identity]

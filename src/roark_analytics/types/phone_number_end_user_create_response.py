# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["PhoneNumberEndUserCreateResponse", "Data", "DataAddress", "DataDocument", "DataIdentity"]


class DataAddress(BaseModel):
    building: Optional[str]

    city: str

    country: str
    """ISO 3166-1 alpha-2"""

    postal_code: str = FieldInfo(alias="postalCode")

    street: str


class DataDocument(BaseModel):
    id: str

    content_type: str = FieldInfo(alias="contentType")

    created_at: str = FieldInfo(alias="createdAt")
    """ISO 8601"""

    filename: str

    kind: Literal["PASSPORT", "ID_CARD", "INCORPORATION_CERT", "UTILITY_BILL"]
    """
    PASSPORT or ID_CARD proves a person, INCORPORATION_CERT a business, and
    UTILITY_BILL (dated within the last six months) the address
    """


class DataIdentity(BaseModel):
    company_name: Optional[str] = FieldInfo(alias="companyName")
    """Set for a business"""

    contact_phone: str = FieldInfo(alias="contactPhone")
    """E.164"""

    first_name: str = FieldInfo(alias="firstName")
    """The person, or the business contact person"""

    last_name: str = FieldInfo(alias="lastName")

    type: Literal["PERSON", "BUSINESS"]
    """PERSON or BUSINESS"""


class Data(BaseModel):
    """
    The end user the organization has on file for a country whose numbers must name
    one. Every number bought there is registered to it, and the carrier verifies
    each number on its own.
    """

    id: str
    """End-user record ID"""

    address: DataAddress

    country: Literal["MT"]
    """ISO 3166-1 alpha-2 country whose numbers must name an end user. MT only."""

    created_at: str = FieldInfo(alias="createdAt")
    """ISO 8601"""

    documents: List[DataDocument]

    identity: DataIdentity

    ready: bool
    """
    Whether the carrier holds the details, so numbers in the country can be bought
    against them
    """

    submission_error: Optional[str] = FieldInfo(alias="submissionError")
    """Why the details did not reach the carrier, when they did not. Submit them again."""

    updated_at: str = FieldInfo(alias="updatedAt")
    """ISO 8601"""


class PhoneNumberEndUserCreateResponse(BaseModel):
    data: Data
    """
    The end user the organization has on file for a country whose numbers must name
    one. Every number bought there is registered to it, and the carrier verifies
    each number on its own.
    """

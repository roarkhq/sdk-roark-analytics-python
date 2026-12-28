# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["PhoneNumberRefreshVerificationResponse", "Data"]


class Data(BaseModel):
    """A phone number the project owns"""

    id: str
    """Phone number ID"""

    agent_id: Optional[str] = FieldInfo(alias="agentId")
    """The agent the number is assigned to, if any"""

    e164: str
    """The number in E.164 format"""

    is_free: bool = FieldInfo(alias="isFree")
    """Whether the number sits inside the plan free allowance right now"""

    locality_code: Optional[str] = FieldInfo(alias="localityCode")
    """ISO 3166-2 code of the region the number is from, when the carrier gave one"""

    monthly_rent_micros: int = FieldInfo(alias="monthlyRentMicros")
    """What a month of this number costs in micro-dollars; 0 while it is free"""

    name: Optional[str]
    """Label the project gave the number"""

    purchased_at: str = FieldInfo(alias="purchasedAt")
    """When the number was bought (ISO 8601)"""

    rent_next_charge_at: str = FieldInfo(alias="rentNextChargeAt")
    """When the next month of rent is due (ISO 8601)"""

    verification_rejection_reason: Optional[str] = FieldInfo(alias="verificationRejectionReason")
    """Why the carrier rejected the verification, when it did"""

    verification_status: Optional[Literal["PENDING", "APPROVED", "REJECTED", "FAILED"]] = FieldInfo(
        alias="verificationStatus"
    )
    """
    The carrier's verification of the number for the organization's end user, in
    countries that require one (Malta). The number takes and places calls once
    APPROVED. FAILED means the carrier never received the request; contact support.
    Null where no verification applies.
    """


class PhoneNumberRefreshVerificationResponse(BaseModel):
    data: Data
    """A phone number the project owns"""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "VoiceComplianceUpdateResponse",
    "Data",
    "DataAvailableJurisdiction",
    "DataAvailableJurisdictionRule",
    "DataAvailableJurisdictionRuleCallingWindow",
    "DataAvailableJurisdictionRuleCallingWindowSaturday",
    "DataAvailableJurisdictionRuleCallingWindowWeekday",
    "DataAvailableJurisdictionRuleSource",
]


class DataAvailableJurisdictionRuleCallingWindowSaturday(BaseModel):
    end_hour: float = FieldInfo(alias="endHour")

    start_hour: float = FieldInfo(alias="startHour")


class DataAvailableJurisdictionRuleCallingWindowWeekday(BaseModel):
    end_hour: float = FieldInfo(alias="endHour")

    start_hour: float = FieldInfo(alias="startHour")


class DataAvailableJurisdictionRuleCallingWindow(BaseModel):
    saturday: Optional[DataAvailableJurisdictionRuleCallingWindowSaturday]

    sunday: Optional[DataAvailableJurisdictionRuleCallingWindowSaturday]

    weekday: DataAvailableJurisdictionRuleCallingWindowWeekday


class DataAvailableJurisdictionRuleSource(BaseModel):
    citation: str

    url: Optional[str]


class DataAvailableJurisdictionRule(BaseModel):
    calling_window: Optional[DataAvailableJurisdictionRuleCallingWindow] = FieldInfo(alias="callingWindow")

    check: Literal["AI_DISCLOSURE", "RECORDING_NOTICE", "CALLER_IDENTIFICATION", "OPT_OUT", "CALLING_HOURS"]

    direction: Literal["ANY", "OUTBOUND"]

    effective_from: Optional[str] = FieldInfo(alias="effectiveFrom")

    key: str

    note: Optional[str]

    requirement: str

    sources: List[DataAvailableJurisdictionRuleSource]

    summary: str

    trigger: Literal["PROACTIVE", "ON_REQUEST"]


class DataAvailableJurisdiction(BaseModel):
    code: Literal[
        "US",
        "US-CA",
        "US-CO",
        "US-CT",
        "US-FL",
        "US-IL",
        "US-MD",
        "US-MA",
        "US-MT",
        "US-NV",
        "US-NH",
        "US-PA",
        "US-UT",
        "US-WA",
        "CA",
        "EU",
        "GB",
        "AU",
    ]

    kind: Literal["COUNTRY", "STATE", "REGION"]

    name: str

    parent_code: Optional[
        Literal[
            "US",
            "US-CA",
            "US-CO",
            "US-CT",
            "US-FL",
            "US-IL",
            "US-MD",
            "US-MA",
            "US-MT",
            "US-NV",
            "US-NH",
            "US-PA",
            "US-UT",
            "US-WA",
            "CA",
            "EU",
            "GB",
            "AU",
        ]
    ] = FieldInfo(alias="parentCode")

    rules: List[DataAvailableJurisdictionRule]


class Data(BaseModel):
    """The voice compliance jurisdictions of the project and the rules each one adds"""

    available_jurisdictions: List[DataAvailableJurisdiction] = FieldInfo(alias="availableJurisdictions")
    """Every jurisdiction that can be selected, with the rules it adds."""

    disclaimer: str

    is_default: bool = FieldInfo(alias="isDefault")
    """True when nobody has chosen jurisdictions, so the default selection applies."""

    jurisdictions: List[
        Literal[
            "US",
            "US-CA",
            "US-CO",
            "US-CT",
            "US-FL",
            "US-IL",
            "US-MD",
            "US-MA",
            "US-MT",
            "US-NV",
            "US-NH",
            "US-PA",
            "US-UT",
            "US-WA",
            "CA",
            "EU",
            "GB",
            "AU",
        ]
    ]
    """
    The jurisdictions chosen for this project. A state also applies the rules of its
    country.
    """

    project_id: str = FieldInfo(alias="projectId")

    rules_reviewed_on: str = FieldInfo(alias="rulesReviewedOn")
    """The date the rules were last reviewed (YYYY-MM-DD)."""


class VoiceComplianceUpdateResponse(BaseModel):
    data: Data
    """The voice compliance jurisdictions of the project and the rules each one adds"""

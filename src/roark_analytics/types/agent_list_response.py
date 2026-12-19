# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AgentListResponse", "Data", "DataAutoimprove", "Pagination"]


class DataAutoimprove(BaseModel):
    """What Roarky may change on the agent when it improves it by itself."""

    locked: List[
        Literal[
            "PROMPT",
            "CALL_SETTINGS",
            "TRANSCRIBER",
            "LLM_MODEL",
            "VOICE",
            "LANGUAGE",
            "TURN_TAKING",
            "SUB_AGENTS",
            "TOOLS",
            "OTHER",
        ]
    ]
    """
    The parts of the agent that only you change. Roarky leaves them alone when it
    improves the agent by itself, and still changes them when a person asks it to.
    Every other part Roarky may change. PROMPT: the instructions the agent and its
    sub-agents follow; CALL_SETTINGS: how a conversation starts and ends: the first
    message, end phrases and timeouts; TRANSCRIBER: the transcriber that hears the
    caller, with its key terms; LLM_MODEL: the language model, with its temperature
    and token limit; VOICE: the voice the agent speaks in, with its speed and
    stability; LANGUAGE: the language the agent listens and speaks in; TURN_TAKING:
    when the agent replies and whether callers can interrupt; SUB_AGENTS: the
    sub-agents the agent hands a conversation to, and when; TOOLS: the tools the
    agent can use during a conversation; OTHER: any other setting of an agent Roark
    connects to. Read: the agent's own setting, else the project's default. Empty
    when Roarky may change everything, the default.
    """


class Data(BaseModel):
    id: str
    """Unique identifier of the agent"""

    autoimprove: DataAutoimprove
    """What Roarky may change on the agent when it improves it by itself."""

    capabilities: Optional[
        List[
            Literal[
                "APPOINTMENT_BOOKING",
                "FAQ",
                "IDENTITY_VERIFICATION",
                "ACCOUNT_MANAGEMENT",
                "BILLING_AND_PAYMENTS",
                "ORDER_MANAGEMENT",
                "TROUBLESHOOTING",
                "CALL_ROUTING",
                "LEAD_QUALIFICATION",
                "COLLECTIONS",
                "OUTBOUND_CALLING",
            ]
        ]
    ]
    """What the agent handles. Null until it has been said."""

    created_at: str = FieldInfo(alias="createdAt")
    """Creation timestamp in ISO 8601 format"""

    custom_id: Optional[str] = FieldInfo(alias="customId")
    """Custom identifier for the agent"""

    description: Optional[str]
    """Description of the agent"""

    industry: Optional[
        Literal[
            "HEALTHCARE",
            "FINANCIAL_SERVICES",
            "INSURANCE",
            "DEBT_COLLECTION",
            "RETAIL",
            "TRAVEL_AND_HOSPITALITY",
            "TELECOMMUNICATIONS",
            "TECHNOLOGY",
            "PUBLIC_SECTOR",
            "UTILITIES",
            "LOGISTICS",
            "AUTOMOTIVE",
            "HOME_SERVICES",
            "RESTAURANTS",
            "EDUCATION",
            "RECRUITING_AND_STAFFING",
            "OTHER",
        ]
    ]
    """The industry the agent serves"""

    industry_description: Optional[str] = FieldInfo(alias="industryDescription")
    """
    The industry in the customer's own words, when none of the listed ones fits
    (industry OTHER)
    """

    name: str
    """Name of the agent"""

    saved_tests_plan_id: Optional[str] = FieldInfo(alias="savedTestsPlanId")
    """
    The agent's Autoimprove suite: the run plan holding the test of each approved
    fix, at most 10 cases. Roark keeps it, so updating or deleting it returns 409
    `autoimprove_suite_locked`. Run it with POST /v1/simulation/run and this id as
    `planId`, or copy it into a plan you can change. Null until a fix on the agent
    is approved.
    """

    updated_at: str = FieldInfo(alias="updatedAt")
    """Last update timestamp in ISO 8601 format"""

    website_url: Optional[str] = FieldInfo(alias="websiteUrl")
    """The business's website, which simulation setup reads"""


class Pagination(BaseModel):
    has_more: bool = FieldInfo(alias="hasMore")
    """Whether there are more items to fetch"""

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor")
    """Cursor for the next page of items"""

    total: float
    """Total number of items"""


class AgentListResponse(BaseModel):
    data: List[Data]

    pagination: Pagination

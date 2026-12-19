# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AgentUpdateParams", "Autoimprove"]


class Autoimprove(TypedDict, total=False):
    """
    What Roarky may change on the agent when it improves it by itself. Omit it to
    leave the agent as it is.
    """

    locked: Required[
        List[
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
    connects to. Replaces the agent's list: send every part you keep, and [] to let
    Roarky change everything.
    """


class AgentUpdateParams(TypedDict, total=False):
    autoimprove: Autoimprove
    """
    What Roarky may change on the agent when it improves it by itself. Omit it to
    leave the agent as it is.
    """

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
    """What the agent handles. Simulation setup tests each one."""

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
    """The industry the agent serves."""

    industry_description: Annotated[Optional[str], PropertyInfo(alias="industryDescription")]
    """
    The industry in your own words, when none of the listed ones fits. Use it with
    industry OTHER.
    """

    name: str
    """Name of the agent"""

    website_url: Annotated[Optional[str], PropertyInfo(alias="websiteUrl")]
    """The business's website. Simulation setup reads it."""

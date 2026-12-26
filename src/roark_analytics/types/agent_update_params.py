# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AgentUpdateParams", "Autoimprove"]


class Autoimprove(TypedDict, total=False):
    """
    What Roarky may change on the agent, and how far it takes a fix by itself. A
    field left out stays as it is.
    """

    autopilot: Optional[Literal["FIX_AND_GO_LIVE", "PREPARE", "OFF"]]
    """
    What Roarky does by itself when it finds a serious issue with the agent.
    FIX_AND_GO_LIVE: Roarky starts fixes on serious issues by itself and puts a
    small prompt change live, tested first unless autopilotGoLive says otherwise;
    PREPARE: Roarky starts, writes and tests fixes by itself, and each waits for
    someone to apply it; OFF: no fix starts by itself, and starting one yourself
    still works. Only small prompt changes to an agent built on Roark, and not
    managed in config, ever go live by themselves. Null goes back to the project's
    default. FIX_AND_GO_LIVE is refused with 400 `autopilot_not_offered` on an agent
    whose fixes always wait for someone to apply them.
    """

    autopilot_go_live: Annotated[
        Optional[Literal["TEST_THEN_DEPLOY", "DEPLOY_THEN_TEST", "DEPLOY_SKIP_TESTS"]],
        PropertyInfo(alias="autopilotGoLive"),
    ]
    """
    How a fix that Roarky starts by itself on the agent goes live, while autopilot
    is FIX_AND_GO_LIVE. TEST_THEN_DEPLOY: the fix is tested, and goes live by itself
    when it passes; DEPLOY_THEN_TEST: the fix goes live as soon as it is written and
    is tested on the live agent, and Roarky rolls it back if the test fails;
    DEPLOY_SKIP_TESTS: the fix goes live as soon as it is written, with no test of
    its own and no test conversations used. It covers small prompt changes; any
    other fix is tested and waits for someone to apply it. With any other autopilot
    the choice is kept and changes nothing. `goLive` is the same choice for the
    fixes a person starts. Null goes back to testing first. Any choice is refused
    with 400 `autopilot_not_offered` on an agent whose fixes always wait for someone
    to apply them.
    """

    go_live: Annotated[
        Optional[Literal["TEST_THEN_DEPLOY", "DEPLOY_THEN_TEST", "DEPLOY_SKIP_TESTS"]], PropertyInfo(alias="goLive")
    ]
    """
    How a fix that a person starts on the agent goes live. TEST_THEN_DEPLOY: the fix
    is tested, and goes live by itself when it passes; DEPLOY_THEN_TEST: the fix
    goes live as soon as it is written and is tested on the live agent, and Roarky
    rolls it back if the test fails; DEPLOY_SKIP_TESTS: the fix goes live as soon as
    it is written, with no test of its own and no test conversations used. It covers
    small prompt changes to an agent built on Roark and not managed in config; any
    other fix waits for someone to apply it. A fix started with an API key always
    waits. Null goes back to waiting for someone to apply it. Any choice is refused
    with 400 `autopilot_not_offered` on an agent whose fixes always wait for someone
    to apply them.
    """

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
    connects to. Replaces the agent's list: send every part you keep, and [] to let
    Roarky change everything.
    """


class AgentUpdateParams(TypedDict, total=False):
    autoimprove: Autoimprove
    """
    What Roarky may change on the agent, and how far it takes a fix by itself. A
    field left out stays as it is.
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

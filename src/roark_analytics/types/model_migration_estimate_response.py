# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "ModelMigrationEstimateResponse",
    "Data",
    "DataCreditCap",
    "DataCreditCapStage",
    "DataDocumentedNotBuilt",
    "DataDuration",
    "DataModelInUse",
    "DataModelInUseNotRun",
    "DataPasse",
    "DataProbe",
    "DataPromptsOnOtherModel",
    "DataRecordedModel",
    "DataSetting",
    "DataSimulation",
    "DataSimulationQuestion",
    "DataStage",
    "DataSuggestedNamedModel",
    "DataUnknownRecordedName",
    "DataUnpricedRecordedModel",
]


class DataCreditCapStage(BaseModel):
    coverage: Literal["COVERED", "MAY_STOP_EARLY", "NOT_REACHED"]
    """
    `COVERED`: the cap holds this stage and every stage before it at their most.
    `MAY_STOP_EARLY`: the cap may run out in this stage; the run stops there with
    what it has, and its cap can be raised to carry on. `NOT_REACHED`: the stages
    before it are likely to spend the cap.
    """

    stage: Literal[
        "ACCESS_CHECK",
        "CONTROL",
        "SWEEP",
        "SPEED_WARM",
        "SPEED_COLD",
        "JUDGE",
        "SCENARIO_GENERATION",
        "SIMULATION",
        "SIMULATION_GRADING",
        "CHANGE_PROPOSAL",
        "CHANGE_GATE",
        "PROBE_WRITING",
        "PROBE",
        "QUESTION_FINDING",
    ]


class DataCreditCap(BaseModel):
    """
    Set when `totalHighUsdMicros` is more than the organization's spendable credit.
    Start holds the whole cap against credit, so a run started with a cap above the
    credit is refused with `model_migration_insufficient_credits`. This is the
    credit as the cap, with what it is likely to cover. Null while the credit holds
    the top of the estimate, and while `creditBalanceUsdMicros` is null
    (`creditNotShownReason` says why).
    """

    cap_usd_micros: float = FieldInfo(alias="capUsdMicros")
    """
    The organization's spendable credit, offered as the run's `spendCapUsdMicros`.
    In millionths of a dollar.
    """

    stages: List[DataCreditCapStage]
    """
    Each included stage, in the order of `stages`, with how far this cap is likely
    to carry it.
    """


class DataDocumentedNotBuilt(BaseModel):
    """
    Set when `notSimulatedReason` is `DOCUMENTED_PROMPT_NOT_BUILT`: the agent prompt
    that could not be built and the one reason. Null otherwise.
    """

    missing: Literal["PROMPT_TEXT", "VALUES"]
    """
    `PROMPT_TEXT`: its prompt is not in your documents. `VALUES`: its prompt needs
    values that none of your recorded requests gives.
    """

    prompt_key: str = FieldInfo(alias="promptKey")
    """The agent prompt with no recordings."""

    values: List[str]
    """`VALUES`: the values its prompt needs, at most five. Empty otherwise."""


class DataDuration(BaseModel):
    """
    Roughly how long a run with these choices takes, from the calls each included
    stage makes. A guide, not a limit: simulation and the stages counted at their
    most vary from run to run. Null when the estimate counts no call.
    """

    high_seconds: int = FieldInfo(alias="highSeconds")
    """The longer end of how long a run of this size takes."""

    low_seconds: int = FieldInfo(alias="lowSeconds")
    """The shorter end of how long a run of this size takes."""

    segment_seconds: int = FieldInfo(alias="segmentSeconds")
    """
    How long one stretch of a run lasts (9 hours). A longer run goes on by itself
    after each stretch, with the same cap, up to 3 times; see `run.timeLimitStop`.
    """


class DataModelInUseNotRun(BaseModel):
    reason: Literal[
        "UNSUPPORTED_ITEM",
        "UNSUPPORTED_CONTENT",
        "UNSUPPORTED_TOOL",
        "NEEDS_OTHER_API",
        "INPUT_NOT_COUNTED",
        "TIER_NOT_PRICED",
        "TOO_LONG_TO_PRICE",
    ]

    request_count: int = FieldInfo(alias="requestCount")


class DataModelInUse(BaseModel):
    """The model in use, which every compared request is sent to as well."""

    call_count: int = FieldInfo(alias="callCount")

    high_usd_micros: Optional[float] = FieldInfo(alias="highUsdMicros")
    """
    What you pay, high: twice the typical cost, more where a setting's reasoning has
    not been measured, with room for the calls in flight. Null while Roark's charge
    is not set. In millionths of a dollar.
    """

    low_usd_micros: Optional[float] = FieldInfo(alias="lowUsdMicros")
    """
    What you pay, low: the typical cost. Null while Roark's charge is not set. In
    millionths of a dollar.
    """

    model_cost_high_usd_micros: float = FieldInfo(alias="modelCostHighUsdMicros")
    """Model cost at the providers' prices, high. In millionths of a dollar."""

    model_cost_low_usd_micros: float = FieldInfo(alias="modelCostLowUsdMicros")
    """Model cost at the providers' prices, low. In millionths of a dollar."""

    not_run: List[DataModelInUseNotRun] = FieldInfo(alias="notRun")

    request_count: int = FieldInfo(alias="requestCount")


class DataPasse(BaseModel):
    control_run_count: int = FieldInfo(alias="controlRunCount")
    """Times each request is sent to the model in use."""

    setting_run_count: int = FieldInfo(alias="settingRunCount")
    """Times each request is sent to each setting."""

    speed_request_count: int = FieldInfo(alias="speedRequestCount")
    """Requests per prompt timed for speed, at most."""

    speed_warm_pass_count: int = FieldInfo(alias="speedWarmPassCount")
    """
    Times each timed request is sent warm to every side. A request's time is the
    middle of its warm timings, so one slow answer does not decide the time limit.
    """


class DataProbe(BaseModel):
    """
    The run's probes, counted in `stages` and the totals from nothing to their
    budget: made-up requests written on one recorded turn where a setting differs on
    only a few recorded requests, each run three times on the model in use and on
    every setting. Their budget is fixed at the start. A run that finds no such
    difference spends nothing on them. Null for a project whose runs write no
    probes, or when they cannot be priced.
    """

    budget_usd_micros: Optional[float] = FieldInfo(alias="budgetUsdMicros")
    """The most you pay for them. In millionths of a dollar."""

    call_count: int = FieldInfo(alias="callCount")
    """Calls a run makes for them at most."""

    case_count: int = FieldInfo(alias="caseCount")
    """Probes a run writes at most, over every set."""

    model_cost_budget_usd_micros: float = FieldInfo(alias="modelCostBudgetUsdMicros")
    """Model cost of their budget. In millionths of a dollar."""

    set_count: int = FieldInfo(alias="setCount")
    """Probe sets a run writes at most, one per difference."""


class DataPromptsOnOtherModel(BaseModel):
    baseline_model: str = FieldInfo(alias="baselineModel")

    problem: Optional[Literal["NO_PRICE", "NO_ACCESS", "NO_USABLE_REQUESTS", "NOT_RECORDED"]]
    """Set when Roark cannot run that model: the prompt is left out of the run."""

    prompt_key: str = FieldInfo(alias="promptKey")

    request_count: int = FieldInfo(alias="requestCount")


class DataRecordedModel(BaseModel):
    model: str

    request_count: int = FieldInfo(alias="requestCount")


class DataSetting(BaseModel):
    api_family: Optional[Literal["CHAT_COMPLETIONS", "RESPONSES"]] = FieldInfo(alias="apiFamily")
    """The family most of its requests run on. Null when it has a problem."""

    api_family_mixed: bool = FieldInfo(alias="apiFamilyMixed")
    """Its requests run on both families."""

    api_family_not_confirmed: bool = FieldInfo(alias="apiFamilyNotConfirmed")
    """
    Run on the Responses API although you did not know whether requests may move to
    it. The result asks you.
    """

    call_count: int = FieldInfo(alias="callCount")

    helper_reasoning_effort: Optional[str] = FieldInfo(alias="helperReasoningEffort")
    """
    The effort for router, guard, signal and filler prompts. Null: the same as
    `reasoningEffort`.
    """

    high_usd_micros: Optional[float] = FieldInfo(alias="highUsdMicros")
    """
    What you pay, high: twice the typical cost, more where a setting's reasoning has
    not been measured, with room for the calls in flight. Null while Roark's charge
    is not set. In millionths of a dollar.
    """

    low_usd_micros: Optional[float] = FieldInfo(alias="lowUsdMicros")
    """
    What you pay, low: the typical cost. Null while Roark's charge is not set. In
    millionths of a dollar.
    """

    model: str

    model_cost_high_usd_micros: float = FieldInfo(alias="modelCostHighUsdMicros")
    """Model cost at the providers' prices, high. In millionths of a dollar."""

    model_cost_low_usd_micros: float = FieldInfo(alias="modelCostLowUsdMicros")
    """Model cost at the providers' prices, low. In millionths of a dollar."""

    not_run: List[DataModelInUseNotRun] = FieldInfo(alias="notRun")

    problem: Optional[Literal["NEEDS_OTHER_API", "NO_PRICE", "NO_ACCESS", "NOT_OFFERED"]]
    """Set for a setting that cannot be run. It costs nothing."""

    reasoning_effort: Optional[str] = FieldInfo(alias="reasoningEffort")

    request_count: int = FieldInfo(alias="requestCount")


class DataSimulation(BaseModel):
    """
    The run's simulated conversations, counted in `stages` and the totals: scenarios
    written from the recorded conversations of each compared prompt, each one kept
    after its dry run played three times on the model in use and on every setting,
    and graded. Priced as a typical run makes them. Their budget is twice the
    typical cost, fixed at the start, with grading's share kept for grading: once it
    is spent, or what the cap leaves, they stop, the conversations played are still
    graded, and the result reads each part with enough graded conversations. Null
    for a project whose runs do not simulate, or when nothing of the set can be
    simulated or priced.
    """

    budget_usd_micros: Optional[float] = FieldInfo(alias="budgetUsdMicros")
    """The most you pay for them. In millionths of a dollar."""

    call_count: int = FieldInfo(alias="callCount")
    """Calls a typical run makes for them."""

    conversation_count: int = FieldInfo(alias="conversationCount")
    """
    Conversations a typical run plays, over every side: the scenarios it keeps after
    their dry runs, three times each, not counting the dry runs.
    """

    model_cost_budget_usd_micros: float = FieldInfo(alias="modelCostBudgetUsdMicros")
    """Model cost of their budget. In millionths of a dollar."""

    model_cost_typical_usd_micros: float = FieldInfo(alias="modelCostTypicalUsdMicros")
    """Model cost of a typical run of them. In millionths of a dollar."""

    scenario_count: int = FieldInfo(alias="scenarioCount")
    """Scenarios asked for, ten per compared agent prompt. A router writes none."""

    typical_usd_micros: Optional[float] = FieldInfo(alias="typicalUsdMicros")
    """What you pay for a typical run of them. In millionths of a dollar."""


class DataSimulationQuestion(BaseModel):
    id: str
    """The same for the same guess about the same recordings."""

    call_count: Optional[int] = FieldInfo(alias="callCount")
    """
    `HANDOVER`: the recorded calls of the tool made on its own, in an answer that
    called no other tool that may hand over. `ENDING_TOOL`: the recorded calls of
    the tool, after none of which the conversation went on. `ROUTE`: the recorded
    times the router gave the answer. Null otherwise.
    """

    conversation_count: Optional[int] = FieldInfo(alias="conversationCount")
    """
    `HANDOVER`: the recorded conversations those calls were made in. `ROUTE`: the
    recorded conversations the router gave the answer in. Null otherwise.
    """

    kind: Literal["HANDOVER", "SIGNAL_RECORD", "SIGNAL_RECORD_TOOLS", "ENDING_TOOL", "ROUTE"]
    """
    `HANDOVER`: a tool whose name names no agent hands the caller from one agent
    prompt to another. `SIGNAL_RECORD`: a signal's note keeps a running record,
    rebuilt from tool calls only. `SIGNAL_RECORD_TOOLS`: whether a signal's note
    includes what the agent sends to tools no note in your recordings came after.
    `ENDING_TOOL`: whether a tool ends the call that your recordings only ever call
    beside another tool as the call ends. `ROUTE`: whether a router answer that
    names no agent hands the caller to the agent your recordings show answering
    after it.
    """

    note_count: Optional[int] = FieldInfo(alias="noteCount")
    """`SIGNAL_RECORD`: the notes Roark read from your recordings. Null otherwise."""

    other_tool_names: Optional[List[str]] = FieldInfo(alias="otherToolNames")
    """
    `SIGNAL_RECORD_TOOLS`: the tools Roark guesses the signal's note leaves out.
    Null otherwise.
    """

    prompt_key: str = FieldInfo(alias="promptKey")
    """
    `HANDOVER`: the agent prompt that calls the tool. `SIGNAL_RECORD` and
    `SIGNAL_RECORD_TOOLS`: the signal prompt. `ENDING_TOOL`: the first agent prompt
    that calls the tool. `ROUTE`: the router prompt.
    """

    question: str
    """The question in words, with what the recordings show."""

    rebuilt_note_count: Optional[int] = FieldInfo(alias="rebuiltNoteCount")
    """
    `SIGNAL_RECORD`: of the notes Roark read from your recordings, those the record
    rebuilt from tool calls only matched. Null otherwise.
    """

    router_answer: Optional[str] = FieldInfo(alias="routerAnswer")
    """`ROUTE`: the router answer, as its map names it. Null otherwise."""

    to_prompt_key: Optional[str] = FieldInfo(alias="toPromptKey")
    """
    `HANDOVER`: the agent prompt that answered next after every recorded call.
    `ROUTE`: the agent prompt that answered the caller after every recorded time the
    router gave the answer. Null otherwise.
    """

    tool_name: Optional[str] = FieldInfo(alias="toolName")
    """`HANDOVER` and `ENDING_TOOL`: the tool. Null otherwise."""

    tool_names: Optional[List[str]] = FieldInfo(alias="toolNames")
    """
    `SIGNAL_RECORD_TOOLS`: the tools Roark guesses the signal's note includes what
    the agent sent to, because each takes the same details as a tool it includes.
    Null otherwise.
    """


class DataStage(BaseModel):
    call_count: int = FieldInfo(alias="callCount")

    call_count_is_typical: bool = FieldInfo(alias="callCountIsTypical")
    """
    True for a stage of the simulated conversations: the count is what a typical run
    makes, the low its typical cost and the high twice that. Those stages share one
    budget, their highs summed (`simulation.budgetUsdMicros`). Also true for
    `CHANGE_GATE` when it plays simulated conversations: the count is its tries at
    their most, each conversation at its typical length.
    """

    call_count_is_upper_bound: bool = FieldInfo(alias="callCountIsUpperBound")

    high_usd_micros: Optional[float] = FieldInfo(alias="highUsdMicros")

    included: bool
    """False for a stage this version does not run."""

    low_usd_micros: Optional[float] = FieldInfo(alias="lowUsdMicros")

    model_cost_high_usd_micros: Optional[float] = FieldInfo(alias="modelCostHighUsdMicros")

    model_cost_low_usd_micros: Optional[float] = FieldInfo(alias="modelCostLowUsdMicros")

    stage: Literal[
        "ACCESS_CHECK",
        "CONTROL",
        "SWEEP",
        "SPEED_WARM",
        "SPEED_COLD",
        "JUDGE",
        "SCENARIO_GENERATION",
        "SIMULATION",
        "SIMULATION_GRADING",
        "CHANGE_PROPOSAL",
        "CHANGE_GATE",
        "PROBE_WRITING",
        "PROBE",
        "QUESTION_FINDING",
    ]


class DataSuggestedNamedModel(BaseModel):
    model: str

    recorded_name: str = FieldInfo(alias="recordedName")


class DataUnknownRecordedName(BaseModel):
    model: str
    """The model its requests run as."""

    prompt_key: str = FieldInfo(alias="promptKey")

    recorded_name: str = FieldInfo(alias="recordedName")

    request_count: int = FieldInfo(alias="requestCount")


class DataUnpricedRecordedModel(BaseModel):
    prompt_key: str = FieldInfo(alias="promptKey")

    recorded_name: str = FieldInfo(alias="recordedName")

    request_count: int = FieldInfo(alias="requestCount")


class Data(BaseModel):
    """
    What a model migration would cost with these choices, and what stops its start.
    Worked out from the check of the set: no model is called.
    """

    charge_bps: Optional[int] = FieldInfo(alias="chargeBps")
    """Roark's charge on top of model cost, in hundredths of a percent."""

    charge_high_usd_micros: Optional[float] = FieldInfo(alias="chargeHighUsdMicros")
    """Roark's charge, high. In millionths of a dollar."""

    charge_low_usd_micros: Optional[float] = FieldInfo(alias="chargeLowUsdMicros")
    """Roark's charge, low. In millionths of a dollar."""

    charge_set: bool = FieldInfo(alias="chargeSet")
    """False while Roark's charge is not set: a start is refused."""

    credit_balance_usd_micros: Optional[float] = FieldInfo(alias="creditBalanceUsdMicros")
    """
    The organization's spendable credit. Null for a key without `billing:read`;
    `creditNotShownReason` then says so. In millionths of a dollar.
    """

    credit_cap: Optional[DataCreditCap] = FieldInfo(alias="creditCap")
    """
    Set when `totalHighUsdMicros` is more than the organization's spendable credit.
    Start holds the whole cap against credit, so a run started with a cap above the
    credit is refused with `model_migration_insufficient_credits`. This is the
    credit as the cap, with what it is likely to cover. Null while the credit holds
    the top of the estimate, and while `creditBalanceUsdMicros` is null
    (`creditNotShownReason` says why).
    """

    credit_covers_cap: Optional[bool] = FieldInfo(alias="creditCoversCap")
    """
    Whether the organization's spendable credit holds `totalHighUsdMicros`, the top
    of the estimate and the cap to start with. It does not answer for a lower cap
    you choose: false means only that the top is more than the credit. Start holds
    the whole cap against credit, so a run started with a cap the credit does not
    hold is refused with `model_migration_insufficient_credits`. A yes or no with no
    amount, for a credential that may start a run (`agent:update`, acting as a
    person) or has `billing:read`; the balance itself, `creditBalanceUsdMicros`,
    needs `billing:read`. Null for any other credential, and while Roark's charge is
    not set (`chargeSet` false).
    """

    credit_not_shown_reason: Optional[Literal["BILLING_READ_REQUIRED"]] = FieldInfo(alias="creditNotShownReason")
    """
    Why `creditBalanceUsdMicros` and `creditCap` are null. `BILLING_READ_REQUIRED`:
    this credential does not have `billing:read`, which `GET /v1/usage` also needs.
    A credential that may start a run is still told, in `creditCoversCap`, whether
    the credit holds the top of the estimate. The balance itself is on the Billing
    page of the organization's settings in the Roark app, which the organization's
    Owners and Admins, and members given billing access, can open. Null when they
    are not withheld.
    """

    documented_not_built: Optional[DataDocumentedNotBuilt] = FieldInfo(alias="documentedNotBuilt")
    """
    Set when `notSimulatedReason` is `DOCUMENTED_PROMPT_NOT_BUILT`: the agent prompt
    that could not be built and the one reason. Null otherwise.
    """

    duration: Optional[DataDuration]
    """
    Roughly how long a run with these choices takes, from the calls each included
    stage makes. A guide, not a limit: simulation and the stages counted at their
    most vary from run to run. Null when the estimate counts no call.
    """

    handover_to_self_prompt_keys: List[str] = FieldInfo(alias="handoverToSelfPromptKeys")
    """
    The agent prompts a simulation plays with a hand-over tool that can name the
    agent already speaking. When it is not empty, ask what your platform does when
    an agent hands the conversation over to itself, and send the answer on start as
    `platformAnswers.handoverToSelf`. Left out, simulated conversations that hand
    over to the same agent hold their setting back, and the result asks you. Empty
    when the run would not simulate, and for a set checked before this was read.
    """

    model_cost_high_usd_micros: float = FieldInfo(alias="modelCostHighUsdMicros")
    """Model cost of the whole run, high. In millionths of a dollar."""

    model_cost_low_usd_micros: float = FieldInfo(alias="modelCostLowUsdMicros")
    """Model cost of the whole run, low. In millionths of a dollar."""

    model_in_use: DataModelInUse = FieldInfo(alias="modelInUse")
    """The model in use, which every compared request is sent to as well."""

    not_simulated_reason: Optional[
        Literal[
            "HELPER_PROMPT",
            "SEVERAL_ROUTERS",
            "ROUTER_ANSWERS_NOT_GIVEN",
            "PROMPT_NOT_COMPARED",
            "AGENTS_NOT_HANDED_OVER",
            "TOO_MANY_GUESSES",
            "DOCUMENTED_PROMPT_NOT_BUILT",
        ]
    ] = FieldInfo(alias="notSimulatedReason")
    """
    Why a run on this set plays no simulated conversations, as far as the set alone
    tells. `HELPER_PROMPT`: a helper prompt of a kind no simulated conversation
    plays takes part, or the recorded requests of a signal do not show how it reads
    the conversation or where its answers go; guards and fillers are left out of the
    conversation. `SEVERAL_ROUTERS`: more than one router prompt takes part.
    `ROUTER_ANSWERS_NOT_GIVEN`: some requests of the router do not say which agent
    each answer leads to. `PROMPT_NOT_COMPARED`: a prompt is left out of the run.
    `AGENTS_NOT_HANDED_OVER`: several agent prompts, no router, and no tool to hand
    the conversation between them. `TOO_MANY_GUESSES`: the recordings leave more
    points to confirm than a run takes answers for (50), so `simulationQuestions` is
    empty and none can be confirmed. `DOCUMENTED_PROMPT_NOT_BUILT`: an agent prompt
    has no recordings and its prompt could not be built from your documents;
    `documentedNotBuilt` says which and why. Null when it may simulate, and for a
    project whose runs do not simulate.
    """

    passes: DataPasse

    probes: Optional[DataProbe]
    """
    The run's probes, counted in `stages` and the totals from nothing to their
    budget: made-up requests written on one recorded turn where a setting differs on
    only a few recorded requests, each run three times on the model in use and on
    every setting. Their budget is fixed at the start. A run that finds no such
    difference spends nothing on them. Null for a project whose runs write no
    probes, or when they cannot be priced.
    """

    problems: List[
        Literal[
            "REPLAY_SET_NEEDS_NEW_CHECK",
            "TOO_MANY_SETTINGS",
            "TOO_MANY_PROMPTS",
            "CURRENT_MODEL_NOT_OFFERED",
            "CURRENT_MODEL_NOT_IN_SET",
            "SETTING_NOT_OFFERED",
            "NO_SETTING_CAN_RUN",
            "MODEL_NOT_PRICED",
        ]
    ]
    """What stops a start with these choices. Empty: it can start."""

    prompts_on_other_model: List[DataPromptsOnOtherModel] = FieldInfo(alias="promptsOnOtherModel")
    """Prompts compared with the model they were recorded on, not the one named in use."""

    recorded_models: List[DataRecordedModel] = FieldInfo(alias="recordedModels")

    replay_set_check_out_of_date: bool = FieldInfo(alias="replaySetCheckOutOfDate")
    """
    The set was checked by an earlier version of the check and could not be checked
    again: its file is gone, or a migration has used it. What this estimate counts
    may be out of date; upload the file again for a current check.
    """

    settings: List[DataSetting]
    """Each candidate, in the order given."""

    simulation: Optional[DataSimulation]
    """
    The run's simulated conversations, counted in `stages` and the totals: scenarios
    written from the recorded conversations of each compared prompt, each one kept
    after its dry run played three times on the model in use and on every setting,
    and graded. Priced as a typical run makes them. Their budget is twice the
    typical cost, fixed at the start, with grading's share kept for grading: once it
    is spent, or what the cap leaves, they stop, the conversations played are still
    graded, and the result reads each part with enough graded conversations. Null
    for a project whose runs do not simulate, or when nothing of the set can be
    simulated or priced.
    """

    simulation_questions: List[DataSimulationQuestion] = FieldInfo(alias="simulationQuestions")
    """
    Best guesses about the recordings that a run simulates on only once you confirm
    them: nothing in the recordings says otherwise, but they show it too few times
    to be sure. Left unconfirmed, a `HANDOVER` or `SIGNAL_RECORD` guess means the
    run plays no simulated conversations; a `SIGNAL_RECORD_TOOLS`, `ENDING_TOOL` or
    `ROUTE` guess is left out and the run plays on without it. Answer them in
    `simulationAnswers` when you start. Empty when the run would not simulate, and
    for a project whose runs do not simulate.
    """

    simulation_unchecked: bool = FieldInfo(alias="simulationUnchecked")
    """
    True when `simulation` is set but checking the set for simulated conversations
    did not finish, so the estimate cannot say whether a run plays them: the run
    decides when it starts, and its result says if it played none. False otherwise,
    and for a project whose runs do not simulate.
    """

    stages: List[DataStage]
    """The cost per kind of call."""

    suggested_named_models: List[DataSuggestedNamedModel] = FieldInfo(alias="suggestedNamedModels")
    """
    The model Roark guesses each recorded name it does not know stands for, in
    alphabetical order of the name. A guess runs nothing: confirm it by sending it
    in `namedModels`, or send the model the name really is.
    """

    total_call_count: int = FieldInfo(alias="totalCallCount")

    total_high_usd_micros: Optional[float] = FieldInfo(alias="totalHighUsdMicros")
    """
    What you pay for the run, high: twice the typical cost, more where a setting's
    reasoning has not been measured, with room for the calls in flight, and the cap
    to start with. A run that reaches its cap stops with what it has and can be
    carried on at a higher one. In millionths of a dollar.
    """

    total_low_usd_micros: Optional[float] = FieldInfo(alias="totalLowUsdMicros")
    """What you pay for the run, low. In millionths of a dollar."""

    unknown_recorded_names: List[DataUnknownRecordedName] = FieldInfo(alias="unknownRecordedNames")
    """
    Requests recorded under a name Roark does not know, run as the model
    `namedModels` names for it, else as `currentModel`.
    """

    unnamed_recorded_names: List[str] = FieldInfo(alias="unnamedRecordedNames")
    """
    Recorded names Roark does not know that `namedModels` does not name, in
    alphabetical order. Their requests run as `currentModel`: name them to run them
    as another model.
    """

    unpriced_recorded_models: List[DataUnpricedRecordedModel] = FieldInfo(alias="unpricedRecordedModels")
    """Requests recorded on a model Roark has no price for. A start is refused."""


class ModelMigrationEstimateResponse(BaseModel):
    data: Data
    """
    What a model migration would cost with these choices, and what stops its start.
    Worked out from the check of the set: no model is called.
    """

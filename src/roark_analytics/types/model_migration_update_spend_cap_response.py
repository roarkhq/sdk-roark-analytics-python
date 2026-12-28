# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "ModelMigrationUpdateSpendCapResponse",
    "Data",
    "DataComparedSetting",
    "DataDecision",
    "DataDecisionEffectiveVerdict",
    "DataDecisionEffectiveVerdictDecisionOutcome",
    "DataDecisionEffectiveVerdictDecisionOutcomePartVerdict",
    "DataDecisionEffectiveVerdictDecisionOutcomePartVerdictVerdict",
    "DataDecisionEffectiveVerdictDecisionOutcomeSyntheticOverride",
    "DataDecisionEffectiveVerdictDecisionOutcomeTakeaway",
    "DataDecisionEffectiveVerdictDecisionOutcomeTakeawayEvidence",
    "DataDecisionEffectiveVerdictDecisionOutcomeVerdict",
    "DataDecisionProgress",
    "DataDecisionQuestion",
    "DataDecisionQuestionAnswer",
    "DataDecisionQuestionAnswerRerun",
    "DataDecisionQuestionHistory",
    "DataNamedModel",
    "DataResult",
    "DataResultAnswersApplied",
    "DataResultBrief",
    "DataResultBriefRan",
    "DataResultCallerDetail",
    "DataResultCallerDetailKind",
    "DataResultCandidate",
    "DataResultCandidatePlatformChange",
    "DataResultCandidateSettingsByPrompt",
    "DataResultChange",
    "DataResultChangeDiff",
    "DataResultChangeEffect",
    "DataResultChangeExample",
    "DataResultChangeSyntheticEffect",
    "DataResultComparison",
    "DataResultComparisonCurrent",
    "DataResultComparisonPrompt",
    "DataResultComparisonPromptSetting",
    "DataResultComparisonSetting",
    "DataResultCoverageGap",
    "DataResultCurrentModel",
    "DataResultCurrentModelCostCoverage",
    "DataResultDecisionOutcome",
    "DataResultDownload",
    "DataResultHighlight",
    "DataResultHighlightRequest",
    "DataResultLevelRule",
    "DataResultNextStep",
    "DataResultOpenQuestion",
    "DataResultOpenQuestionAnswer",
    "DataResultOpenQuestionAnswerRerun",
    "DataResultOpenQuestionAnswerRerunEstimate",
    "DataResultOtherRequestCount",
    "DataResultOutputLimit",
    "DataResultOutputLimitRecordedLimit",
    "DataResultOutputLimitSetting",
    "DataResultPart",
    "DataResultPartCheck",
    "DataResultPartCheckCurrent",
    "DataResultPartCheckScore",
    "DataResultPrompt",
    "DataResultRequestCount",
    "DataResultRun",
    "DataResultRunJudge",
    "DataResultRunRecording",
    "DataResultSpeed",
    "DataResultSpeedMeasure",
    "DataResultSpeedRow",
    "DataResultSpeedRowTiming",
    "DataResultSpeedRowTimingCold",
    "DataResultSpend",
    "DataResultSpendStage",
    "DataResultSyntheticSet",
    "DataResultSyntheticSetCase",
    "DataResultSyntheticSetResult",
    "DataResultSyntheticSetResultOutcome",
    "DataRun",
    "DataRunCandidate",
    "DataRunEstimateAtStart",
    "DataRunEstimateAtStartJudge",
    "DataRunEstimateAtStartProbe",
    "DataRunEstimateAtStartPromptChange",
    "DataRunEstimateAtStartQuestion",
    "DataRunEstimateAtStartSimulation",
    "DataRunFailure",
    "DataRunFailureResultCause",
    "DataRunFailureResultCauseIssue",
    "DataRunNoCallerDetailsConfirmedBy",
    "DataRunPlannedCall",
    "DataRunPlatformAnswer",
    "DataRunPrompt",
    "DataRunSide",
    "DataRunStage",
    "DataRunStageResult",
    "DataRunStageResultDrop",
    "DataRunStageResultFigure",
    "DataRunStageResultNotRun",
    "DataRunStop",
    "DataRunTimeLimitStop",
]


class DataComparedSetting(BaseModel):
    helper_reasoning_effort: Optional[str] = FieldInfo(alias="helperReasoningEffort")
    """
    The effort for router, guard, signal and filler prompts. Null: the same as
    `reasoningEffort`.
    """

    model: str

    reasoning_effort: Optional[str] = FieldInfo(alias="reasoningEffort")


class DataDecisionEffectiveVerdictDecisionOutcomePartVerdictVerdict(BaseModel):
    label: str

    outcome: Literal[
        "SAFE",
        "SAFE_WITH_CHANGES",
        "NEEDS_CHANGES",
        "NOT_SAFE",
        "NOT_FINISHED",
        "TOO_FEW",
        "NOT_CHECKED",
        "NEEDS_DECISION",
    ]

    note: Optional[str] = None


class DataDecisionEffectiveVerdictDecisionOutcomePartVerdict(BaseModel):
    part_id: str = FieldInfo(alias="partId")

    verdict: DataDecisionEffectiveVerdictDecisionOutcomePartVerdictVerdict


class DataDecisionEffectiveVerdictDecisionOutcomeSyntheticOverride(BaseModel):
    candidate_id: Optional[str] = FieldInfo(alias="candidateId")

    met_run_count: int = FieldInfo(alias="metRunCount")

    run_count: int = FieldInfo(alias="runCount")

    synthetic_set_id: str = FieldInfo(alias="syntheticSetId")

    variant: Literal["UNCHANGED", "WITH_CHANGES"]

    prompt_set: Optional[str] = FieldInfo(alias="promptSet", default=None)


class DataDecisionEffectiveVerdictDecisionOutcomeVerdict(BaseModel):
    headline: str

    indicative: bool

    outcome: Literal["SAFE", "SAFE_WITH_CHANGES", "NEEDS_CHANGES", "NEEDS_DECISION", "NOT_SAFE"]

    recommended_candidate_id: Optional[str] = FieldInfo(alias="recommendedCandidateId")

    summary: str

    summary_line: Optional[str] = FieldInfo(alias="summaryLine", default=None)


class DataDecisionEffectiveVerdictDecisionOutcomeTakeawayEvidence(BaseModel):
    kind: Literal["PART", "SYNTHETIC_SET", "CANDIDATE", "PROMPT", "SPEED", "COVERAGE"]

    id: Optional[str] = None


class DataDecisionEffectiveVerdictDecisionOutcomeTakeaway(BaseModel):
    group: Literal["COMPARABLE", "BETTER", "SPEED", "WORSE"]

    statement: str

    evidence: Optional[DataDecisionEffectiveVerdictDecisionOutcomeTakeawayEvidence] = None

    figure: Optional[str] = None


class DataDecisionEffectiveVerdictDecisionOutcome(BaseModel):
    part_verdicts: List[DataDecisionEffectiveVerdictDecisionOutcomePartVerdict] = FieldInfo(alias="partVerdicts")

    synthetic_overrides: List[DataDecisionEffectiveVerdictDecisionOutcomeSyntheticOverride] = FieldInfo(
        alias="syntheticOverrides"
    )

    verdict: DataDecisionEffectiveVerdictDecisionOutcomeVerdict

    when: Dict[str, str]

    change_ids: Optional[List[str]] = FieldInfo(alias="changeIds", default=None)

    highlight_ids: Optional[List[str]] = FieldInfo(alias="highlightIds", default=None)

    takeaways: Optional[List[DataDecisionEffectiveVerdictDecisionOutcomeTakeaway]] = None


class DataDecisionEffectiveVerdict(BaseModel):
    """
    The verdict for the answers given so far. `basis` RESULT: the result itself.
    ANSWERS: the outcome the answers match, in `decisionOutcome`. WAITING_ON_RERUN:
    an answer needs a re-run, so the verdict is not known yet.
    """

    basis: Literal["RESULT", "ANSWERS", "WAITING_ON_RERUN"]

    decision_outcome: Optional[DataDecisionEffectiveVerdictDecisionOutcome] = FieldInfo(alias="decisionOutcome")

    headline: str

    outcome: Literal["SAFE", "SAFE_WITH_CHANGES", "NEEDS_CHANGES", "NEEDS_DECISION", "NOT_SAFE"]

    recommended_candidate_id: Optional[str] = FieldInfo(alias="recommendedCandidateId")

    summary: str

    summary_line: Optional[str] = FieldInfo(alias="summaryLine")

    waiting_question_ids: List[str] = FieldInfo(alias="waitingQuestionIds")


class DataDecisionProgress(BaseModel):
    answered: int

    total: int

    waiting_on_rerun: int = FieldInfo(alias="waitingOnRerun")


class DataDecisionQuestionAnswerRerun(BaseModel):
    """
    Set while the answer waits on a re-run. MANUAL: Roark starts it by hand.
    AUTOMATIC: a person started it by confirming its cost, and it runs now.
    `notKeptReason` is set when a started re-run ended without a result to keep: the
    result it re-ran stands, and Roark re-runs the answer by hand (MANUAL).
    STOPPED_BY_MEMBER: a member stopped it. STOPPED_AT_SPEND_CAP: it reached the
    amount confirmed for it. Both are charged for what they used.
    STOPPED_AT_TIME_LIMIT: it ran out of time. FEWER_REQUESTS: it finished with
    fewer requests than that result. NOT_PLAYED_AGAIN: it could not play again every
    conversation the answer changes. FAILED: it did not finish. These four are not
    charged: what they used is given back to your credit.
    """

    confirmed_usd_micros: Optional[int] = FieldInfo(alias="confirmedUsdMicros")

    estimate_minutes: Optional[int] = FieldInfo(alias="estimateMinutes")

    mode: Literal["MANUAL", "AUTOMATIC"]

    not_kept_reason: Optional[
        Literal[
            "STOPPED_BY_MEMBER",
            "STOPPED_AT_SPEND_CAP",
            "STOPPED_AT_TIME_LIMIT",
            "FEWER_REQUESTS",
            "NOT_PLAYED_AGAIN",
            "FAILED",
        ]
    ] = FieldInfo(alias="notKeptReason")

    requested_at: Optional[str] = FieldInfo(alias="requestedAt")
    """For an AUTOMATIC re-run: when it was started (ISO 8601)."""


class DataDecisionQuestionAnswer(BaseModel):
    """The current answer. Null: open."""

    id: str

    answer_id: Optional[str] = FieldInfo(alias="answerId")

    answered_at: str = FieldInfo(alias="answeredAt")
    """When it was given (ISO 8601)."""

    answered_by_name: Optional[str] = FieldInfo(alias="answeredByName")

    basis: Optional[Literal["MEASURED", "RECOUNTED", "NEEDS_RUN"]]

    given_on_earlier_result: bool = FieldInfo(alias="givenOnEarlierResult")

    in_result_at: Optional[str] = FieldInfo(alias="inResultAt")
    """
    When a result run with this answer arrived. Set only in the IN_RESULT state (ISO
    8601).
    """

    note: Optional[str]

    question_id: str = FieldInfo(alias="questionId")

    rerun: Optional[DataDecisionQuestionAnswerRerun]
    """
    Set while the answer waits on a re-run. MANUAL: Roark starts it by hand.
    AUTOMATIC: a person started it by confirming its cost, and it runs now.
    `notKeptReason` is set when a started re-run ended without a result to keep: the
    result it re-ran stands, and Roark re-runs the answer by hand (MANUAL).
    STOPPED_BY_MEMBER: a member stopped it. STOPPED_AT_SPEND_CAP: it reached the
    amount confirmed for it. Both are charged for what they used.
    STOPPED_AT_TIME_LIMIT: it ran out of time. FEWER_REQUESTS: it finished with
    fewer requests than that result. NOT_PLAYED_AGAIN: it could not play again every
    conversation the answer changes. FAILED: it did not finish. These four are not
    charged: what they used is given back to your credit.
    """

    state: Optional[Literal["APPLIED", "WAITING_ON_RERUN", "IN_RESULT", "CHOICES_CHANGED"]]

    superseded_at: Optional[str] = FieldInfo(alias="supersededAt")
    """When it was replaced or cleared. Null for the current answer (ISO 8601)."""


class DataDecisionQuestionHistory(BaseModel):
    id: str

    answer_id: Optional[str] = FieldInfo(alias="answerId")

    answered_at: str = FieldInfo(alias="answeredAt")
    """When it was given (ISO 8601)."""

    answered_by_name: Optional[str] = FieldInfo(alias="answeredByName")

    basis: Optional[Literal["MEASURED", "RECOUNTED", "NEEDS_RUN"]]

    given_on_earlier_result: bool = FieldInfo(alias="givenOnEarlierResult")

    in_result_at: Optional[str] = FieldInfo(alias="inResultAt")
    """
    When a result run with this answer arrived. Set only in the IN_RESULT state (ISO
    8601).
    """

    note: Optional[str]

    question_id: str = FieldInfo(alias="questionId")

    rerun: Optional[DataDecisionQuestionAnswerRerun]
    """
    Set while the answer waits on a re-run. MANUAL: Roark starts it by hand.
    AUTOMATIC: a person started it by confirming its cost, and it runs now.
    `notKeptReason` is set when a started re-run ended without a result to keep: the
    result it re-ran stands, and Roark re-runs the answer by hand (MANUAL).
    STOPPED_BY_MEMBER: a member stopped it. STOPPED_AT_SPEND_CAP: it reached the
    amount confirmed for it. Both are charged for what they used.
    STOPPED_AT_TIME_LIMIT: it ran out of time. FEWER_REQUESTS: it finished with
    fewer requests than that result. NOT_PLAYED_AGAIN: it could not play again every
    conversation the answer changes. FAILED: it did not finish. These four are not
    charged: what they used is given back to your credit.
    """

    state: Optional[Literal["APPLIED", "WAITING_ON_RERUN", "IN_RESULT", "CHOICES_CHANGED"]]

    superseded_at: Optional[str] = FieldInfo(alias="supersededAt")
    """When it was replaced or cleared. Null for the current answer (ISO 8601)."""


class DataDecisionQuestion(BaseModel):
    answer: Optional[DataDecisionQuestionAnswer]
    """The current answer. Null: open."""

    answerable: bool

    history: List[DataDecisionQuestionHistory]
    """Every answer the question has had, newest first, the current one included."""

    question_id: str = FieldInfo(alias="questionId")

    result_answer_id: Optional[str] = FieldInfo(alias="resultAnswerId")


class DataDecision(BaseModel):
    """The answers given to a result's open questions, and what they make of it"""

    effective_verdict: DataDecisionEffectiveVerdict = FieldInfo(alias="effectiveVerdict")
    """
    The verdict for the answers given so far. `basis` RESULT: the result itself.
    ANSWERS: the outcome the answers match, in `decisionOutcome`. WAITING_ON_RERUN:
    an answer needs a re-run, so the verdict is not known yet.
    """

    progress: DataDecisionProgress

    questions: List[DataDecisionQuestion]
    """One per open question, in the result's order."""


class DataNamedModel(BaseModel):
    model: str

    recorded_name: str = FieldInfo(alias="recordedName")


class DataResultAnswersApplied(BaseModel):
    answer_id: str = FieldInfo(alias="answerId")

    question_id: str = FieldInfo(alias="questionId")


class DataResultBriefRan(BaseModel):
    statement: str

    figure: Optional[str] = None


class DataResultBrief(BaseModel):
    """
    The question the run answers, and what it ran to answer it. Null when the result
    does not carry it.
    """

    question: str

    ran: List[DataResultBriefRan]


class DataResultCallerDetailKind(BaseModel):
    count: int

    label: str


class DataResultCallerDetail(BaseModel):
    """
    Caller details replaced in the recordings before they were replayed. Null when
    they were replayed as they were.
    """

    kinds: List[DataResultCallerDetailKind]

    replaced_value_count: int = FieldInfo(alias="replacedValueCount")


class DataResultCandidatePlatformChange(BaseModel):
    detail: str

    title: str

    summary: Optional[str] = None


class DataResultCandidateSettingsByPrompt(BaseModel):
    label: str

    prompt_ids: List[str] = FieldInfo(alias="promptIds")

    settings: str

    measured_as_candidate_id: Optional[str] = FieldInfo(alias="measuredAsCandidateId", default=None)


class DataResultCandidate(BaseModel):
    id: str

    change_count: Optional[int] = FieldInfo(alias="changeCount")

    label: str

    model: str

    outcome: Literal[
        "SAFE",
        "SAFE_WITH_CHANGES",
        "NEEDS_CHANGES",
        "NEEDS_DECISION",
        "NOT_SAFE",
        "TOO_SLOW",
        "COULD_NOT_BE_CALLED",
        "NOT_FINISHED",
    ]

    outcome_label: str = FieldInfo(alias="outcomeLabel")

    platform_changes: List[DataResultCandidatePlatformChange] = FieldInfo(alias="platformChanges")

    role: Literal["RECOMMENDED", "RUNNER_UP", "OTHER"]

    settings_by_prompt: List[DataResultCandidateSettingsByPrompt] = FieldInfo(alias="settingsByPrompt")

    cost_per1000_requests_usd_micros: Optional[int] = FieldInfo(alias="costPer1000RequestsUsdMicros", default=None)

    reason: Optional[str] = None

    reason_summary: Optional[str] = FieldInfo(alias="reasonSummary", default=None)

    settings: Optional[str] = None


class DataResultChangeDiff(BaseModel):
    kind: Literal["SKIP", "CONTEXT", "ADD", "REMOVE"]

    text: str


class DataResultChangeEffect(BaseModel):
    after: int

    before: int

    check_id: str = FieldInfo(alias="checkId")

    of: int


class DataResultChangeExample(BaseModel):
    after: str

    before: str

    case_id: Optional[str] = FieldInfo(alias="caseId", default=None)

    conversation_number: Optional[int] = FieldInfo(alias="conversationNumber", default=None)

    request_id: Optional[str] = FieldInfo(alias="requestId", default=None)

    synthetic_set_id: Optional[str] = FieldInfo(alias="syntheticSetId", default=None)

    turn_number: Optional[int] = FieldInfo(alias="turnNumber", default=None)


class DataResultChangeSyntheticEffect(BaseModel):
    after: int

    before: int

    of: int

    synthetic_set_id: str = FieldInfo(alias="syntheticSetId")


class DataResultChange(BaseModel):
    id: str

    also_prompt_ids: List[str] = FieldInfo(alias="alsoPromptIds")

    broken_request_count: int = FieldInfo(alias="brokenRequestCount")

    diff: List[DataResultChangeDiff]

    fixed_request_count: int = FieldInfo(alias="fixedRequestCount")

    number: Optional[int]

    part_id: str = FieldInfo(alias="partId")

    prompt_id: str = FieldInfo(alias="promptId")

    reason: str

    request_ids: List[str] = FieldInfo(alias="requestIds")

    status: Literal["KEPT", "DISCARDED"]

    title: str

    candidate_id: Optional[str] = FieldInfo(alias="candidateId", default=None)

    effect: Optional[DataResultChangeEffect] = None

    example: Optional[DataResultChangeExample] = None

    summary: Optional[str] = None

    synthetic_effect: Optional[DataResultChangeSyntheticEffect] = FieldInfo(alias="syntheticEffect", default=None)


class DataResultComparisonCurrent(BaseModel):
    always: int

    never: int

    not_run: int = FieldInfo(alias="notRun")

    sometimes: int


class DataResultComparisonPromptSetting(BaseModel):
    candidate_id: str = FieldInfo(alias="candidateId")

    cut_by_test_count: int = FieldInfo(alias="cutByTestCount")

    level: Optional[Literal["OK", "LOW", "BAD"]]

    not_run_count: int = FieldInfo(alias="notRunCount")

    not_settled_count: int = FieldInfo(alias="notSettledCount")

    of: int

    same: int


class DataResultComparisonPrompt(BaseModel):
    current: DataResultComparisonCurrent

    prompt_id: str = FieldInfo(alias="promptId")

    settings: List[DataResultComparisonPromptSetting]


class DataResultComparisonSetting(BaseModel):
    candidate_id: str = FieldInfo(alias="candidateId")

    cut_by_test_count: int = FieldInfo(alias="cutByTestCount")

    level: Optional[Literal["OK", "LOW", "BAD"]]

    not_run_count: int = FieldInfo(alias="notRunCount")

    not_settled_count: int = FieldInfo(alias="notSettledCount")

    of: int

    same: int

    worst_prompt_level: Optional[Literal["OK", "LOW", "BAD"]] = FieldInfo(alias="worstPromptLevel")


class DataResultComparison(BaseModel):
    """
    The model in use against itself and each setting, in total and per prompt. Null
    for a result that does not carry it.
    """

    current: DataResultComparisonCurrent

    prompts: List[DataResultComparisonPrompt]

    settings: List[DataResultComparisonSetting]


class DataResultCoverageGap(BaseModel):
    detail: str

    title: str


class DataResultCurrentModelCostCoverage(BaseModel):
    of_prompt_count: int = FieldInfo(alias="ofPromptCount")

    prompt_count: int = FieldInfo(alias="promptCount")


class DataResultCurrentModel(BaseModel):
    """
    The model in use. `costPer1000RequestsUsdMicros`, here and on each candidate:
    what 1,000 of the recorded requests cost on it at the provider's list prices for
    its global endpoint, with the prompts as they are, in millionths of a dollar.
    Each request is costed the first time it was sent, and each prompt counts by how
    many requests it has. Absent where it was not measured. `costCoverage`: how many
    of the prompts the run sends (`ofPromptCount`) the figures rest on
    (`promptCount`), the ones the model in use has a cost on.
    """

    label: str

    model: str

    cost_coverage: Optional[DataResultCurrentModelCostCoverage] = FieldInfo(alias="costCoverage", default=None)

    cost_per1000_requests_usd_micros: Optional[int] = FieldInfo(alias="costPer1000RequestsUsdMicros", default=None)


class DataResultDecisionOutcome(BaseModel):
    part_verdicts: List[DataDecisionEffectiveVerdictDecisionOutcomePartVerdict] = FieldInfo(alias="partVerdicts")

    synthetic_overrides: List[DataDecisionEffectiveVerdictDecisionOutcomeSyntheticOverride] = FieldInfo(
        alias="syntheticOverrides"
    )

    verdict: DataDecisionEffectiveVerdictDecisionOutcomeVerdict

    when: Dict[str, str]

    change_ids: Optional[List[str]] = FieldInfo(alias="changeIds", default=None)

    highlight_ids: Optional[List[str]] = FieldInfo(alias="highlightIds", default=None)

    takeaways: Optional[List[DataDecisionEffectiveVerdictDecisionOutcomeTakeaway]] = None


class DataResultDownload(BaseModel):
    description: Optional[str]

    file_name: str = FieldInfo(alias="fileName")

    kind: Literal["PROMPTS", "CHANGE_LIST", "RERUN_KIT", "TRANSCRIPTS"]

    label: str

    url: str
    """
    GET it with your API key for a link to the file, as `GET
    /v1/model-migration/{migrationId}/download/{kind}` returns it.
    """


class DataResultHighlightRequest(BaseModel):
    conversation_number: int = FieldInfo(alias="conversationNumber")

    prompt_id: str = FieldInfo(alias="promptId")

    request_id: str = FieldInfo(alias="requestId")

    title: str

    turn_number: Optional[int] = FieldInfo(alias="turnNumber")

    note: Optional[str] = None


class DataResultHighlight(BaseModel):
    detail: str

    requests: List[DataResultHighlightRequest]

    synthetic_set_ids: List[str] = FieldInfo(alias="syntheticSetIds")

    title: str

    id: Optional[str] = None

    candidate_id: Optional[str] = FieldInfo(alias="candidateId", default=None)

    kind: Optional[Literal["WORSE", "TO_KNOW"]] = None

    part_id: Optional[str] = FieldInfo(alias="partId", default=None)


class DataResultLevelRule(BaseModel):
    """
    What a level means. OK: the same on every settled request. LOW: short by at most
    the larger of `shortByAtLeast` requests and `shortByAtMostShare` of them. BAD:
    short by more.
    """

    short_by_at_least: int = FieldInfo(alias="shortByAtLeast")

    short_by_at_most_share: float = FieldInfo(alias="shortByAtMostShare")


class DataResultNextStep(BaseModel):
    detail: str

    title: str

    before_move: Optional[bool] = FieldInfo(alias="beforeMove", default=None)


class DataResultOpenQuestionAnswerRerunEstimate(BaseModel):
    minutes: int

    request_count: int = FieldInfo(alias="requestCount")

    usd_micros: int = FieldInfo(alias="usdMicros")


class DataResultOpenQuestionAnswerRerun(BaseModel):
    """For an answer that needs new runs: what they would take and cost."""

    estimate: DataResultOpenQuestionAnswerRerunEstimate

    high_usd_micros: float = FieldInfo(alias="highUsdMicros")
    """
    The most the re-run may cost. Send it as `confirmedRerunUsdMicros` to start the
    re-run with the answer. In millionths of a dollar.
    """

    low_usd_micros: float = FieldInfo(alias="lowUsdMicros")
    """
    What the re-run is expected to cost: what the conversations it plays again cost
    the first time. In millionths of a dollar.
    """


class DataResultOpenQuestionAnswer(BaseModel):
    answer: str

    change: str

    id: Optional[str] = None

    basis: Optional[Literal["MEASURED", "RECOUNTED", "NEEDS_RUN"]] = None

    rerun: Optional[DataResultOpenQuestionAnswerRerun] = None
    """For an answer that needs new runs: what they would take and cost."""


class DataResultOpenQuestion(BaseModel):
    id: str

    answers: List[DataResultOpenQuestionAnswer]

    detail: str

    kind: Literal["VARIES", "AGAINST_PROMPT", "PLATFORM", "AMBIGUOUS"]

    question: str

    related_part_ids: List[str] = FieldInfo(alias="relatedPartIds")

    requests: List[DataResultHighlightRequest]

    part_id: Optional[str] = FieldInfo(alias="partId", default=None)

    synthetic_set_id: Optional[str] = FieldInfo(alias="syntheticSetId", default=None)


class DataResultOtherRequestCount(BaseModel):
    candidate_id: str = FieldInfo(alias="candidateId")

    different: int

    fixed: int

    not_run: int = FieldInfo(alias="notRun")

    not_settled: int = FieldInfo(alias="notSettled")

    same: int

    total: int


class DataResultOutputLimitRecordedLimit(BaseModel):
    request_count: int = FieldInfo(alias="requestCount")

    tokens: int


class DataResultOutputLimitSetting(BaseModel):
    candidate_id: str = FieldInfo(alias="candidateId")

    cut_by_test_count: int = FieldInfo(alias="cutByTestCount")

    ended_at_recorded_limit_count: int = FieldInfo(alias="endedAtRecordedLimitCount")

    raised_request_count: int = FieldInfo(alias="raisedRequestCount")


class DataResultOutputLimit(BaseModel):
    """
    The limit on an answer's length: the limits the recordings carry, and per
    setting how many requests were tested with a higher one or cut by it. Null for a
    result that does not carry it.
    """

    engine_tokens: int = FieldInfo(alias="engineTokens")

    recorded_limits: List[DataResultOutputLimitRecordedLimit] = FieldInfo(alias="recordedLimits")

    settings: List[DataResultOutputLimitSetting]


class DataResultPartCheckCurrent(BaseModel):
    always: int

    never: int

    not_run: int = FieldInfo(alias="notRun")

    sometimes: int


class DataResultPartCheckScore(BaseModel):
    candidate_id: Optional[str] = FieldInfo(alias="candidateId")

    level: Optional[Literal["OK", "LOW", "BAD"]]

    of: Optional[int]

    same: Optional[int]

    variant: Literal["UNCHANGED", "WITH_CHANGES"]


class DataResultPartCheck(BaseModel):
    id: str

    current: DataResultPartCheckCurrent

    label: str

    noisy: bool

    scores: List[DataResultPartCheckScore]

    tolerance: int

    detail: Optional[str] = None

    note: Optional[str] = None


class DataResultPart(BaseModel):
    id: str

    basis: Literal["RECORDED", "SYNTHETIC"]

    checks: List[DataResultPartCheck]

    indicative: bool

    label: str

    prompt_ids: List[str] = FieldInfo(alias="promptIds")

    request_count: int = FieldInfo(alias="requestCount")

    settled_count: int = FieldInfo(alias="settledCount")

    verdict: DataDecisionEffectiveVerdictDecisionOutcomePartVerdictVerdict

    detail: Optional[str] = None

    probe_note: Optional[str] = FieldInfo(alias="probeNote", default=None)


class DataResultPrompt(BaseModel):
    id: str

    change_count: int = FieldInfo(alias="changeCount")

    indicative: bool

    kind: Literal["AGENT", "ROUTER", "SHARED", "GUARD", "SIGNAL", "OTHER", "FILLER"]

    name: str

    request_count: int = FieldInfo(alias="requestCount")

    settled_count: int = FieldInfo(alias="settledCount")

    verdict: DataDecisionEffectiveVerdictDecisionOutcomePartVerdictVerdict

    after: Optional[str] = None

    before: Optional[str] = None

    description: Optional[str] = None

    shared_by_count: Optional[int] = FieldInfo(alias="sharedByCount", default=None)

    speed_indicative: Optional[bool] = FieldInfo(alias="speedIndicative", default=None)

    speed_timed_request_count: Optional[int] = FieldInfo(alias="speedTimedRequestCount", default=None)


class DataResultRequestCount(BaseModel):
    """
    The recorded requests counted by status: the same, different, fixed by a change,
    not settled (the model in use did not repeat its recorded answer every time) and
    not run. For the setting `statusCandidateId` names; see there for when it is
    null.
    """

    different: int

    fixed: int

    not_run: int = FieldInfo(alias="notRun")

    not_settled: int = FieldInfo(alias="notSettled")

    same: int

    total: int


class DataResultRunRecording(BaseModel):
    conversation_count: int = FieldInfo(alias="conversationCount")

    request_count: int = FieldInfo(alias="requestCount")

    source: Literal["TRACES", "UPLOAD", "HOSTED_AGENT"]

    first_recorded_on: Optional[str] = FieldInfo(alias="firstRecordedOn", default=None)

    last_recorded_on: Optional[str] = FieldInfo(alias="lastRecordedOn", default=None)

    modality: Optional[Literal["VOICE", "CHAT"]] = None


class DataResultRunJudge(BaseModel):
    label: str

    model: str

    settings: Optional[str] = None


class DataResultRun(BaseModel):
    """
    How the comparison was made: runs per request, the time limit, the recordings
    and the method notes.
    """

    candidate_run_count: int = FieldInfo(alias="candidateRunCount")

    control_run_count: int = FieldInfo(alias="controlRunCount")

    may_change: List[Literal["AGENT_PROMPTS", "SHARED_RULES", "SURROUNDING_PROMPTS", "TOOL_DESCRIPTIONS"]] = FieldInfo(
        alias="mayChange"
    )

    recordings: DataResultRunRecording

    speed_budget_ratio: float = FieldInfo(alias="speedBudgetRatio")

    candidate_settings: Optional[str] = FieldInfo(alias="candidateSettings", default=None)

    judge: Optional[DataResultRunJudge] = None

    method_notes: Optional[List[DataResultCoverageGap]] = FieldInfo(alias="methodNotes", default=None)


class DataResultSpeedMeasure(BaseModel):
    id: str

    current_cold_seconds: Optional[float] = FieldInfo(alias="currentColdSeconds")

    current_warm_seconds: Optional[float] = FieldInfo(alias="currentWarmSeconds")

    label: str

    detail: Optional[str] = None


class DataResultSpeedRowTimingCold(BaseModel):
    median: float

    p10: float

    p90: float


class DataResultSpeedRowTiming(BaseModel):
    cold: Optional[DataResultSpeedRowTimingCold]

    level: Optional[Literal["OK", "LOW", "BAD"]]

    measure_id: str = FieldInfo(alias="measureId")

    warm: Optional[DataResultSpeedRowTimingCold]

    base_cold_seconds: Optional[float] = FieldInfo(alias="baseColdSeconds", default=None)

    base_warm_seconds: Optional[float] = FieldInfo(alias="baseWarmSeconds", default=None)

    cold_timed_request_count: Optional[int] = FieldInfo(alias="coldTimedRequestCount", default=None)

    timed_request_count: Optional[int] = FieldInfo(alias="timedRequestCount", default=None)


class DataResultSpeedRow(BaseModel):
    cached_input_share: Optional[float] = FieldInfo(alias="cachedInputShare")

    candidate_id: Optional[str] = FieldInfo(alias="candidateId")

    over_budget: bool = FieldInfo(alias="overBudget")

    round_trips: Optional[float] = FieldInfo(alias="roundTrips")

    round_trips_level: Optional[Literal["OK", "LOW", "BAD"]] = FieldInfo(alias="roundTripsLevel")

    timings: List[DataResultSpeedRowTiming]

    variant: Literal["UNCHANGED", "WITH_CHANGES"]


class DataResultSpeed(BaseModel):
    """
    Each setting's time against the model in use's on the same requests, per
    measure, warm and cold. Null when nothing was timed.
    """

    budget_ratio: float = FieldInfo(alias="budgetRatio")

    measures: List[DataResultSpeedMeasure]

    notes: List[str]

    primary_measure_id: str = FieldInfo(alias="primaryMeasureId")

    rows: List[DataResultSpeedRow]

    verdict: DataDecisionEffectiveVerdictDecisionOutcomePartVerdictVerdict


class DataResultSpendStage(BaseModel):
    estimated_spent_usd_micros: Optional[float] = FieldInfo(alias="estimatedSpentUsdMicros")
    """
    The part of this stage's `spentUsdMicros` charged at what was held for a call,
    because the provider returned no usage or price for it. 0 when every call
    reported its usage, which is the usual case. Null when the result does not say.
    """

    label: str

    model_call_count: int = FieldInfo(alias="modelCallCount")

    spent_usd_micros: float = FieldInfo(alias="spentUsdMicros")
    """What this stage cost you. In millionths of a dollar."""


class DataResultSpend(BaseModel):
    """What the run cost you, in total and per stage."""

    cap_usd_micros: Optional[float] = FieldInfo(alias="capUsdMicros")
    """The spending cap. Null when the run had none. In millionths of a dollar."""

    estimated_spent_usd_micros: Optional[float] = FieldInfo(alias="estimatedSpentUsdMicros")
    """
    The part of `spentUsdMicros` charged at what was held for a call, because the
    provider returned no usage or price for it: its answer broke off or went silent,
    or came back without them. 0 when every call reported its usage, which is the
    usual case. Not a forecast; `spentUsdMicros` already includes it. In millionths
    of a dollar. Null when the result does not say.
    """

    model_call_count: int = FieldInfo(alias="modelCallCount")

    spent_usd_micros: float = FieldInfo(alias="spentUsdMicros")
    """What the run cost you. In millionths of a dollar."""

    stages: List[DataResultSpendStage]


class DataResultSyntheticSetCase(BaseModel):
    id: str

    expected: str

    title: str

    group: Optional[str] = None


class DataResultSyntheticSetResultOutcome(BaseModel):
    case_id: str = FieldInfo(alias="caseId")

    met: Optional[bool]

    did: Optional[str] = None

    met_run_count: Optional[int] = FieldInfo(alias="metRunCount", default=None)

    run_count: Optional[int] = FieldInfo(alias="runCount", default=None)


class DataResultSyntheticSetResult(BaseModel):
    candidate_id: Optional[str] = FieldInfo(alias="candidateId")

    outcomes: List[DataResultSyntheticSetResultOutcome]

    variant: Literal["UNCHANGED", "WITH_CHANGES"]

    other_model: Optional[DataResultRunJudge] = FieldInfo(alias="otherModel", default=None)

    prompt_set: Optional[str] = FieldInfo(alias="promptSet", default=None)


class DataResultSyntheticSet(BaseModel):
    id: str

    cases: List[DataResultSyntheticSetCase]

    detail: str

    kind: Literal["PROBE", "SIMULATION"]

    part_ids: List[str] = FieldInfo(alias="partIds")

    prompt_ids: List[str] = FieldInfo(alias="promptIds")

    results: List[DataResultSyntheticSetResult]

    title: str

    based_on: Optional[DataResultHighlightRequest] = FieldInfo(alias="basedOn", default=None)


class DataResult(BaseModel):
    """The result of a model migration"""

    answers_applied: List[DataResultAnswersApplied] = FieldInfo(alias="answersApplied")
    """The answers given on an earlier result that this one was run with."""

    brief: Optional[DataResultBrief]
    """
    The question the run answers, and what it ran to answer it. Null when the result
    does not carry it.
    """

    caller_details: Optional[DataResultCallerDetail] = FieldInfo(alias="callerDetails")
    """
    Caller details replaced in the recordings before they were replayed. Null when
    they were replayed as they were.
    """

    candidates: List[DataResultCandidate]
    """Each setting compared, with its outcome."""

    changes: List[DataResultChange]
    """
    Prompt changes written in the run: those kept, in order, then those dropped,
    each with why.
    """

    comparison: Optional[DataResultComparison]
    """
    The model in use against itself and each setting, in total and per prompt. Null
    for a result that does not carry it.
    """

    coverage_gaps: List[DataResultCoverageGap] = FieldInfo(alias="coverageGaps")
    """What the run could not test, and why."""

    current_model: DataResultCurrentModel = FieldInfo(alias="currentModel")
    """
    The model in use. `costPer1000RequestsUsdMicros`, here and on each candidate:
    what 1,000 of the recorded requests cost on it at the provider's list prices for
    its global endpoint, with the prompts as they are, in millionths of a dollar.
    Each request is costed the first time it was sent, and each prompt counts by how
    many requests it has. Absent where it was not measured. `costCoverage`: how many
    of the prompts the run sends (`ofPromptCount`) the figures rest on
    (`promptCount`), the ones the model in use has a cost on.
    """

    decision_outcomes: List[DataResultDecisionOutcome] = FieldInfo(alias="decisionOutcomes")
    """
    The result for each combination of answers to the open questions that is already
    known.
    """

    downloads: List[DataResultDownload]
    """The files the result page offers to download, each with where to get its link."""

    evidence: Optional[Literal["RECORDED_REQUESTS_ONLY", "RECORDED_REQUESTS_AND_SIMULATION"]]
    """
    What the verdict rests on, which is not always all that ran: under
    RECORDED_REQUESTS_ONLY, simulated conversations may still have been played and
    graded, and `verdict.summary` then says why none could be counted. Null for an
    imported result, which says what it rests on in its own words.
    """

    finished_at: str = FieldInfo(alias="finishedAt")
    """When the result was written (ISO 8601)."""

    highlights: List[DataResultHighlight]
    """
    Findings worth reading first, each with the part, the setting and the requests
    it rests on.
    """

    level_rule: Optional[DataResultLevelRule] = FieldInfo(alias="levelRule")
    """
    What a level means. OK: the same on every settled request. LOW: short by at most
    the larger of `shortByAtLeast` requests and `shortByAtMostShare` of them. BAD:
    short by more.
    """

    next_steps: List[DataResultNextStep] = FieldInfo(alias="nextSteps")
    """What to do next, each marked when it is to do before the move."""

    open_questions: List[DataResultOpenQuestion] = FieldInfo(alias="openQuestions")
    """
    What only you can decide, each with its possible answers and what follows from
    each. Answer them on the result page or with POST
    /v1/model-migration/{migrationId}/question/{questionId}/answer.
    """

    other_request_counts: List[DataResultOtherRequestCount] = FieldInfo(alias="otherRequestCounts")
    """The same counts for the other settings, when the result counts them one by one."""

    output_limit: Optional[DataResultOutputLimit] = FieldInfo(alias="outputLimit")
    """
    The limit on an answer's length: the limits the recordings carry, and per
    setting how many requests were tested with a higher one or cut by it. Null for a
    result that does not carry it.
    """

    parts: List[DataResultPart]
    """
    Each part of the pipeline (an agent, the router, a kind of behaviour) with its
    verdict and, per check, how often each setting did the same as the model in use
    on the settled requests.
    """

    phase: Literal["MEASURED", "REWRITTEN"]
    """
    MEASURED: the settings were compared as they are. REWRITTEN: prompt changes were
    written and tested too, and at least one was kept. Roark tries prompt changes on
    every run of a project where they are on, without being asked, and the settings
    are still also compared as they are.
    """

    prompts: List[DataResultPrompt]
    """
    Each prompt in the recordings, with its kind, its request counts and its
    verdict.
    """

    request_counts: DataResultRequestCount = FieldInfo(alias="requestCounts")
    """
    The recorded requests counted by status: the same, different, fixed by a change,
    not settled (the model in use did not repeat its recorded answer every time) and
    not run. For the setting `statusCandidateId` names; see there for when it is
    null.
    """

    result_version: str = FieldInfo(alias="resultVersion")
    """Names this result. It changes when the result is replaced."""

    run: DataResultRun
    """
    How the comparison was made: runs per request, the time limit, the recordings
    and the method notes.
    """

    speed: Optional[DataResultSpeed]
    """
    Each setting's time against the model in use's on the same requests, per
    measure, warm and cold. Null when nothing was timed.
    """

    spend: DataResultSpend
    """What the run cost you, in total and per stage."""

    started_at: Optional[str] = FieldInfo(alias="startedAt")
    """When the run started. Null when the result does not say (ISO 8601)."""

    started_by_name: Optional[str] = FieldInfo(alias="startedByName")
    """Who started the run. Null when the result does not say."""

    status: Literal["COMPLETED", "STOPPED_AT_SPEND_CAP", "STOPPED_AT_TIME_LIMIT", "STOPPED_BY_MEMBER"]
    """
    COMPLETED: every planned call was made. Otherwise the run stopped before that
    and the result was written from what it had: STOPPED_AT_SPEND_CAP at its
    spending cap, STOPPED_AT_TIME_LIMIT at its time limit, STOPPED_BY_MEMBER because
    a member stopped it. `statusNote` says how it stopped, and whether it was
    continued.
    """

    status_candidate_id: Optional[str] = FieldInfo(alias="statusCandidateId")
    """
    The setting `requestCounts` is counted for. Null: the result names none. A run
    Roark made then counts a request as the same only when every setting was; an
    imported result may count one setting without saying which.
    """

    status_note: Optional[str] = FieldInfo(alias="statusNote")
    """
    How a run that stopped short stopped, and whether it went on past a stop:
    carried itself on at its time limit, or was continued by a member. Null when it
    did neither.
    """

    synthetic_sets: List[DataResultSyntheticSet] = FieldInfo(alias="syntheticSets")
    """
    Made-up evidence beside the recorded requests, such as simulated conversations,
    each case with its outcome per setting. Never counted with the recorded
    requests.
    """

    takeaways: List[DataDecisionEffectiveVerdictDecisionOutcomeTakeaway]
    """
    What you get from the move, in four groups: what stays comparable, what is
    better, the speed and what is worse. Each with the figure it rests on and where
    its evidence is.
    """

    verdict: DataDecisionEffectiveVerdictDecisionOutcomeVerdict
    """
    The verdict, its headline and its paragraph. `recommendedCandidateId` is null
    when the answer is to stay, and always for a result that rests on recorded
    requests only.
    """


class DataRunCandidate(BaseModel):
    api_family: Optional[Literal["CHAT_COMPLETIONS", "RESPONSES"]] = FieldInfo(alias="apiFamily")

    api_family_not_confirmed: bool = FieldInfo(alias="apiFamilyNotConfirmed")

    model: str

    not_run_reason: Optional[Literal["NEEDS_OTHER_API"]] = FieldInfo(alias="notRunReason")

    reasoning_effort: Optional[str] = FieldInfo(alias="reasoningEffort")

    service_tier: Optional[str] = FieldInfo(alias="serviceTier")

    verbosity: Optional[str]

    helper_reasoning_effort: Optional[str] = FieldInfo(alias="helperReasoningEffort", default=None)


class DataRunEstimateAtStartPromptChange(BaseModel):
    budget_usd_micros: int = FieldInfo(alias="budgetUsdMicros")

    check_budget_usd_micros: Optional[int] = FieldInfo(alias="checkBudgetUsdMicros")


class DataRunEstimateAtStartQuestion(BaseModel):
    high_usd_micros: int = FieldInfo(alias="highUsdMicros")

    low_usd_micros: int = FieldInfo(alias="lowUsdMicros")


class DataRunEstimateAtStartSimulation(BaseModel):
    budget_usd_micros: int = FieldInfo(alias="budgetUsdMicros")

    typical_usd_micros: int = FieldInfo(alias="typicalUsdMicros")

    grading_budget_usd_micros: Optional[int] = FieldInfo(alias="gradingBudgetUsdMicros", default=None)


class DataRunEstimateAtStartJudge(BaseModel):
    budget_usd_micros: int = FieldInfo(alias="budgetUsdMicros")

    model: str

    reasoning_effort: Optional[str] = FieldInfo(alias="reasoningEffort")


class DataRunEstimateAtStartProbe(BaseModel):
    budget_usd_micros: int = FieldInfo(alias="budgetUsdMicros")


class DataRunEstimateAtStart(BaseModel):
    """
    The totals of the estimate the run was started on, the range its estimate
    showed. For a run started with simulation on, they count its simulated
    conversations from their typical cost to their budget, both kept in
    `simulation`; that is null for a run started with simulation off, or whose
    prompts are known at the start not to simulate. Of that budget,
    `simulation.gradingBudgetUsdMicros` is grading's share: writing and playing the
    conversations leave it for grading, so a run that reaches the budget still
    grades what it played. A run that has it can still find its prompts cannot be
    simulated, and then spends none of it. For a run started with prompt changes on,
    the high also counts proposing and testing prompt changes up to their budget,
    kept in `promptChanges` (never more than half the run's most to spend); that is
    null for a run started with prompt changes off, which proposes none.
    """

    charge_bps: Optional[int] = FieldInfo(alias="chargeBps")

    model_cost_high_usd_micros: int = FieldInfo(alias="modelCostHighUsdMicros")

    model_cost_low_usd_micros: int = FieldInfo(alias="modelCostLowUsdMicros")

    prompt_changes: Optional[DataRunEstimateAtStartPromptChange] = FieldInfo(alias="promptChanges")

    questions: Optional[DataRunEstimateAtStartQuestion]

    simulation: Optional[DataRunEstimateAtStartSimulation]

    total_call_count: int = FieldInfo(alias="totalCallCount")

    total_high_usd_micros: Optional[int] = FieldInfo(alias="totalHighUsdMicros")

    total_low_usd_micros: Optional[int] = FieldInfo(alias="totalLowUsdMicros")

    judge: Optional[DataRunEstimateAtStartJudge] = None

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
    ] = FieldInfo(alias="notSimulatedReason", default=None)

    probes: Optional[DataRunEstimateAtStartProbe] = None

    recorded_high_usd_micros: Optional[int] = FieldInfo(alias="recordedHighUsdMicros", default=None)


class DataRunFailureResultCauseIssue(BaseModel):
    file: str

    path: str


class DataRunFailureResultCause(BaseModel):
    """
    For `RESULT_NOT_WRITTEN`: why scoring the answers or writing the result failed.
    Null for any other code, and when it is not known.
    """

    at: str
    """When it failed, as an ISO 8601 time."""

    cause: Literal["RESULT_CHECK_FAILED", "SCORES_MISSING", "RUN_FILES_MISSING", "STORAGE_UNAVAILABLE", "OTHER"]
    """
    `RESULT_CHECK_FAILED`: the result it built does not pass its own check; `issues`
    say where. `SCORES_MISSING`: a prompt's scores were not where scoring kept them.
    `RUN_FILES_MISSING`: the run's plan, its index of requests or its set of
    recorded requests is gone. `STORAGE_UNAVAILABLE`: the database or the file store
    did not answer; continuing it usually writes the result. `OTHER`: any other
    fault of our own.
    """

    issue_count: int = FieldInfo(alias="issueCount")
    """`RESULT_CHECK_FAILED`: how many problems the check found. 0 otherwise."""

    issues: List[DataRunFailureResultCauseIssue]
    """
    `RESULT_CHECK_FAILED`: the first 20 problems, as the file and the place in it.
    Never what the file says. Empty otherwise.
    """

    stage: Literal["SCORING", "WRITING_RESULT"]
    """
    `SCORING`: scoring each answer against its recording. `WRITING_RESULT`: writing
    the result.
    """


class DataRunFailure(BaseModel):
    """
    Set while the status is FAILED. MODEL_ACCESS_REFUSED: a provider refused Roark's
    access to a model. REQUEST_REJECTED: a model refuses the requests as sent.
    PROVIDER_UNAVAILABLE: calls kept failing after their retries, or every setting
    failed the access check. PROVIDER_OUT_OF_CREDIT: the model provider stopped
    accepting requests for this run; the calls it refused were not charged, and the
    run can be continued once it is back. RESULT_NOT_WRITTEN: every call was made
    and the result could not be written; finish it. RUN_NOT_ENABLED: starting
    migrations was switched off for the project while it ran. INTERNAL: a fault of
    Roark's own.
    """

    can_continue: bool = FieldInfo(alias="canContinue")

    code: Literal[
        "MODEL_ACCESS_REFUSED",
        "REQUEST_REJECTED",
        "PROVIDER_UNAVAILABLE",
        "PROVIDER_OUT_OF_CREDIT",
        "RUN_NOT_ENABLED",
        "RESULT_NOT_WRITTEN",
        "INTERNAL",
    ]

    headline: str
    """
    What happened, in plain words to show as it is: the cause where the run knows
    it, else a general sentence.
    """

    next_step: str = FieldInfo(alias="nextStep")
    """
    What to do next, in plain words to show as it is: how continuing picks the run
    up where it stopped, or why it cannot be continued.
    """

    result_cause: Optional[DataRunFailureResultCause] = FieldInfo(alias="resultCause")
    """
    For `RESULT_NOT_WRITTEN`: why scoring the answers or writing the result failed.
    Null for any other code, and when it is not known.
    """


class DataRunNoCallerDetailsConfirmedBy(BaseModel):
    """Who confirmed it. Null when that person no longer exists."""

    id: str

    name: Optional[str]


class DataRunPlannedCall(BaseModel):
    call_count: int = FieldInfo(alias="callCount")

    candidate_index: Optional[int] = FieldInfo(alias="candidateIndex")
    """The setting's place in `candidates`, from 0. Null for the model in use."""


class DataRunPlatformAnswer(BaseModel):
    api_family_may_change: Literal["YES", "NO", "NOT_KNOWN"] = FieldInfo(alias="apiFamilyMayChange")

    handover_to_self: Literal["CARRIES_ON", "REFUSED", "NOT_KNOWN"] = FieldInfo(alias="handoverToSelf")

    reasoning_effort_per_prompt: Literal["YES", "NO", "NOT_KNOWN"] = FieldInfo(alias="reasoningEffortPerPrompt")

    silence_fallback: Literal["YES", "NO", "NOT_KNOWN"] = FieldInfo(alias="silenceFallback")
    """
    Whether the platform has a fallback when the agent says nothing. Not asked, and
    always `NOT_KNOWN`: nothing in a run uses it.
    """

    confirmed_guess_ids: Optional[List[str]] = FieldInfo(alias="confirmedGuessIds", default=None)


class DataRunPrompt(BaseModel):
    baseline_model: str = FieldInfo(alias="baselineModel")

    baseline_source: Literal["RECORDED", "CUSTOMER_STATEMENT"] = FieldInfo(alias="baselineSource")

    not_compared_reason: Optional[Literal["NO_PRICE", "NO_ACCESS", "NO_USABLE_REQUESTS", "NOT_RECORDED"]] = FieldInfo(
        alias="notComparedReason"
    )

    prompt_key: str = FieldInfo(alias="promptKey")


class DataRunSide(BaseModel):
    api_family: Literal["CHAT_COMPLETIONS", "RESPONSES"] = FieldInfo(alias="apiFamily")

    call_count: int = FieldInfo(alias="callCount")
    """Calls started so far."""

    ended_call_count: int = FieldInfo(alias="endedCallCount")
    """Calls that have ended, answered or not."""

    estimated_spent_usd_micros: float = FieldInfo(alias="estimatedSpentUsdMicros")
    """
    The part of `spentUsdMicros` charged at what was held for a call, because the
    provider returned no usage or price for it: its answer broke off or went silent,
    or came back without them. 0 when every call reported its usage, which is the
    usual case. `spentUsdMicros` already includes it. In millionths of a dollar.
    """

    failed_call_count: int = FieldInfo(alias="failedCallCount")
    """Calls that still had an error after their retries."""

    model: str

    reasoning_effort: Optional[str] = FieldInfo(alias="reasoningEffort")

    rejected_call_count: int = FieldInfo(alias="rejectedCallCount")
    """Calls the model refused as they were sent."""

    spent_usd_micros: float = FieldInfo(alias="spentUsdMicros")
    """What these calls cost you. In millionths of a dollar."""


class DataRunStageResultFigure(BaseModel):
    candidate_index: Optional[int] = FieldInfo(alias="candidateIndex")

    key: Literal[
        "SETTINGS_ANSWERING",
        "SETTINGS_NOT_ANSWERING",
        "REQUESTS_SETTLED",
        "REQUESTS_NOT_SETTLED",
        "REQUESTS_SAME",
        "REQUESTS_DIFFERENT",
        "MEDIAN_TIME_TO_FIRST_TOKEN_MS",
        "TIMED_REQUEST_COUNT",
        "SCENARIOS",
        "CONVERSATIONS_FINISHED",
        "CONVERSATIONS_NOT_FINISHED",
        "CONVERSATIONS_GRADED",
        "CONVERSATIONS_FAILED",
        "CONVERSATIONS_NOT_GRADED",
        "SCENARIOS_WRITTEN",
        "SCENARIOS_DROPPED_UNUSABLE",
        "SCENARIOS_DROPPED_DRY_RUN",
        "PROMPTS_WITHOUT_SCENARIOS",
        "CHANGES_TRIED",
        "CHANGES_KEPT",
        "CHANGES_DROPPED",
        "PROBE_SETS",
        "PROBES_WRITTEN",
        "PROBES_DROPPED",
    ]

    value: float


class DataRunStageResultNotRun(BaseModel):
    candidate_index: Optional[int] = FieldInfo(alias="candidateIndex")

    reason: str

    request_count: int = FieldInfo(alias="requestCount")

    prompt_key: Optional[str] = FieldInfo(alias="promptKey", default=None)


class DataRunStageResultDrop(BaseModel):
    count: int
    """Scenarios dropped for this reason."""

    detail: Optional[str]
    """A code that says more, such as how a play ended or why a request got no answer."""

    prompt_key: str = FieldInfo(alias="promptKey")
    """The agent prompt the scenarios were written for."""

    reason: Literal[
        "NOT_A_SCENARIO",
        "NOTHING_TO_GRADE",
        "REPEATS_CALLER_DETAIL",
        "OVER_PROMPT_LIMIT",
        "DRY_RUN_NOT_PLAYED",
        "DRY_RUN_NOT_FINISHED",
        "DRY_RUN_NO_AGENT_TURN",
        "MISSING_FIXTURE",
        "START_AGENT_NOT_REACHED",
        "REPAIR_NOT_ANSWERED",
        "REPAIR_UNUSABLE",
    ]
    """
    `NOT_A_SCENARIO`: not the shape asked for, or longer than a scenario may be.
    `NOTHING_TO_GRADE`: no tool check and no expectation. `REPEATS_CALLER_DETAIL`:
    it repeated a caller detail from the recorded conversations.
    `OVER_PROMPT_LIMIT`: it came after the scenarios asked for per agent prompt.
    `DRY_RUN_NOT_PLAYED`: its play on the model in use could not be kept after a
    retry. `DRY_RUN_NOT_FINISHED`: a request of that play got no answer.
    `DRY_RUN_NO_AGENT_TURN`: that play ended before any agent spoke.
    `MISSING_FIXTURE`: that play still met a tool call with no answer after it was
    repaired. `REPAIR_NOT_ANSWERED`: the request to repair it got no answer.
    `REPAIR_UNUSABLE`: its repaired version did not read as a scenario.
    """


class DataRunStageResult(BaseModel):
    figures: List[DataRunStageResultFigure]

    not_run: List[DataRunStageResultNotRun] = FieldInfo(alias="notRun")

    stage: Literal[
        "ACCESS_CHECK",
        "CONTROL_AND_SWEEP",
        "SPEED_WARM",
        "SPEED_COLD",
        "JUDGING",
        "SCENARIO_GENERATION",
        "SIMULATION",
        "SIMULATION_GRADING",
        "SCORING",
        "PROBES",
        "PROMPT_QUESTIONS",
        "PROMPT_CHANGES",
        "WRITING_RESULT",
    ]

    drops: Optional[List[DataRunStageResultDrop]] = None
    """
    Scenario writing only: per agent prompt, the scenarios Roark wrote and dropped,
    by reason. Absent in other stages, and on a run written before drops were kept.
    """


class DataRunStage(BaseModel):
    call_count: int = FieldInfo(alias="callCount")
    """Calls started so far."""

    ended_call_count: int = FieldInfo(alias="endedCallCount")
    """Calls that have ended, answered or not."""

    estimated_spent_usd_micros: float = FieldInfo(alias="estimatedSpentUsdMicros")
    """
    The part of `spentUsdMicros` charged at what was held for a call, because the
    provider returned no usage or price for it: its answer broke off or went silent,
    or came back without them. 0 when every call reported its usage, which is the
    usual case. `spentUsdMicros` already includes it. In millionths of a dollar.
    """

    failed_call_count: int = FieldInfo(alias="failedCallCount")
    """Calls that still had an error after their retries."""

    spent_usd_micros: float = FieldInfo(alias="spentUsdMicros")
    """What these calls cost you. In millionths of a dollar."""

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


class DataRunStop(BaseModel):
    candidate_index: Optional[int] = FieldInfo(alias="candidateIndex")
    """The setting's place in `candidates`, from 0. Null for the model in use."""

    error_class: Optional[str] = FieldInfo(alias="errorClass")
    """The provider's own code or type for the refusal."""

    message: Optional[str]
    """
    The provider's message about the refusal, with every value it quoted from the
    request but the parameter, and every link, taken out.
    """

    param: Optional[str]
    """The request parameter the provider names in its refusal."""

    prompt_index: int = FieldInfo(alias="promptIndex")
    """The prompt's place in `prompts`, from 0."""

    prompt_key: str = FieldInfo(alias="promptKey")
    """The prompt's key, as `prompts` has it."""

    reason: Literal["REJECTED_BY_MODEL", "NO_OUTPUT_LIMIT"]


class DataRunTimeLimitStop(BaseModel):
    """
    Set while the status is STOPPED_AT_TIME_LIMIT. A run goes on by itself after
    each 9-hour stretch, with the same cap; `reason` says why this one stopped
    instead. Continue it, or finish it with what it has.
    """

    automatic_continue_count: int = FieldInfo(alias="automaticContinueCount")
    """How many times the run has gone on by itself after a stretch."""

    automatic_continues_max: int = FieldInfo(alias="automaticContinuesMax")
    """The most times a run goes on by itself before it stops for you."""

    continue_at_most_usd_micros: Optional[float] = FieldInfo(alias="continueAtMostUsdMicros")
    """
    The most continuing with the same cap costs: the cap less what the run has
    spent. Null for a run with no cap. In millionths of a dollar.
    """

    done_stages: List[
        Literal[
            "ACCESS_CHECK",
            "CONTROL_AND_SWEEP",
            "SPEED_WARM",
            "SPEED_COLD",
            "JUDGING",
            "SCENARIO_GENERATION",
            "SIMULATION",
            "SIMULATION_GRADING",
            "SCORING",
            "PROBES",
            "PROMPT_QUESTIONS",
            "PROMPT_CHANGES",
            "WRITING_RESULT",
        ]
    ] = FieldInfo(alias="doneStages")
    """The stages it finished, in the order it ran them. What they found is kept."""

    message: str
    """
    All of this in plain words, to show as it is: where and why it stopped, what is
    done, what continuing costs at most, and what finishing now gives.
    """

    reason: Optional[
        Literal["CONTINUED_MOST_TIMES", "FINISH_REQUESTED", "RUNS_PAUSED", "CREDIT_NOT_HELD", "BILLING_NOT_SETTLED"]
    ]
    """
    Why it did not go on by itself. CONTINUED_MOST_TIMES: it had already gone on by
    itself `automaticContinuesMax` times. FINISH_REQUESTED: a member asked it to
    finish. RUNS_PAUSED: Roark paused runs for maintenance. CREDIT_NOT_HELD: the
    credit for the rest of its cap could not be held. BILLING_NOT_SETTLED: what it
    had spent could not be charged yet. Null when no reason was kept: a run from
    before runs went on by themselves, a re-run, a run with nothing left under its
    cap, or one whose carry-on did not complete.
    """

    segment_hours: int = FieldInfo(alias="segmentHours")
    """How long one stretch of a run lasts: 9 hours."""

    stopped_in: Optional[
        Literal[
            "ACCESS_CHECK",
            "CONTROL_AND_SWEEP",
            "SPEED_WARM",
            "SPEED_COLD",
            "JUDGING",
            "SCENARIO_GENERATION",
            "SIMULATION",
            "SIMULATION_GRADING",
            "SCORING",
            "PROBES",
            "PROMPT_QUESTIONS",
            "PROMPT_CHANGES",
            "WRITING_RESULT",
        ]
    ] = FieldInfo(alias="stoppedIn")
    """The stage it stopped in."""


class DataRun(BaseModel):
    """A run Roark makes: what was asked for, where it is and what it has spent."""

    answer_rerun_answers: List[DataResultAnswersApplied] = FieldInfo(alias="answerRerunAnswers")
    """
    The answers whose re-run a confirmed cost starts now: send one with
    `confirmedRerunUsdMicros`. Empty while the run cannot take a re-run, or the
    project cannot start one from an answer.
    """

    can_continue: bool = FieldInfo(alias="canContinue")
    """Whether `POST /v1/model-migration/{migrationId}/continue` carries the run on."""

    can_finish: bool = FieldInfo(alias="canFinish")
    """
    Whether `POST /v1/model-migration/{migrationId}/finish` writes a result from
    what the run has done, with no more calls.
    """

    candidates: List[DataRunCandidate]
    """
    The settings every prompt is compared with, with the API family Roark chose for
    each.
    """

    cannot_finish_reason: Optional[Literal["CONTROL_NOT_COMPLETE", "NO_SETTING_COMPLETE"]] = FieldInfo(
        alias="cannotFinishReason"
    )
    """Why a stopped run cannot be finished with what it has yet. Continue it instead."""

    catching_up_to: Optional[
        Literal[
            "ACCESS_CHECK",
            "CONTROL_AND_SWEEP",
            "SPEED_WARM",
            "SPEED_COLD",
            "JUDGING",
            "SCENARIO_GENERATION",
            "SIMULATION",
            "SIMULATION_GRADING",
            "SCORING",
            "PROBES",
            "PROMPT_QUESTIONS",
            "PROMPT_CHANGES",
            "WRITING_RESULT",
        ]
    ] = FieldInfo(alias="catchingUpTo")
    """
    Set after a continue while the run goes back through the stages it had already
    done, up to the stage it was in when it was continued: the stage named here,
    which `stage` reads too. Those stages send again only the calls that had not
    answered, so the run is catching up on finished work for some minutes, not
    starting over. Null otherwise.
    """

    estimate_at_start: Optional[DataRunEstimateAtStart] = FieldInfo(alias="estimateAtStart")
    """
    The totals of the estimate the run was started on, the range its estimate
    showed. For a run started with simulation on, they count its simulated
    conversations from their typical cost to their budget, both kept in
    `simulation`; that is null for a run started with simulation off, or whose
    prompts are known at the start not to simulate. Of that budget,
    `simulation.gradingBudgetUsdMicros` is grading's share: writing and playing the
    conversations leave it for grading, so a run that reaches the budget still
    grades what it played. A run that has it can still find its prompts cannot be
    simulated, and then spends none of it. For a run started with prompt changes on,
    the high also counts proposing and testing prompt changes up to their budget,
    kept in `promptChanges` (never more than half the run's most to spend); that is
    null for a run started with prompt changes off, which proposes none.
    """

    estimated_spent_usd_micros: float = FieldInfo(alias="estimatedSpentUsdMicros")
    """
    The part of `spentUsdMicros` charged at what was held for a call, because the
    provider returned no usage or price for it: its answer broke off or went silent,
    or came back without them. 0 when every call reported its usage, which is the
    usual case. It is not a forecast of the spend, which is `estimateAtStart`, and
    `spentUsdMicros` already includes it. In millionths of a dollar.
    """

    failure: Optional[DataRunFailure]
    """
    Set while the status is FAILED. MODEL_ACCESS_REFUSED: a provider refused Roark's
    access to a model. REQUEST_REJECTED: a model refuses the requests as sent.
    PROVIDER_UNAVAILABLE: calls kept failing after their retries, or every setting
    failed the access check. PROVIDER_OUT_OF_CREDIT: the model provider stopped
    accepting requests for this run; the calls it refused were not charged, and the
    run can be continued once it is back. RESULT_NOT_WRITTEN: every call was made
    and the result could not be written; finish it. RUN_NOT_ENABLED: starting
    migrations was switched off for the project while it ran. INTERNAL: a fault of
    Roark's own.
    """

    finish_requested_at: Optional[str] = FieldInfo(alias="finishRequestedAt")
    """
    Set while RUNNING when a member asked it to finish before the model in use had
    answered every request: it writes its result as soon as that stage ends (ISO
    8601).
    """

    no_caller_details_confirmed_at: Optional[str] = FieldInfo(alias="noCallerDetailsConfirmedAt")
    """
    When it was confirmed that the recorded requests hold no caller details (ISO
    8601).
    """

    no_caller_details_confirmed_by: Optional[DataRunNoCallerDetailsConfirmedBy] = FieldInfo(
        alias="noCallerDetailsConfirmedBy"
    )
    """Who confirmed it. Null when that person no longer exists."""

    planned_calls: List[DataRunPlannedCall] = FieldInfo(alias="plannedCalls")
    """Calls planned per side over every stage. Empty until the plan is made."""

    platform_answers: Optional[DataRunPlatformAnswer] = FieldInfo(alias="platformAnswers")

    prompts: List[DataRunPrompt]
    """Per prompt, the model it is compared against, fixed when the run started."""

    replay_set_id: Optional[str] = FieldInfo(alias="replaySetId")

    result_only_from: Optional[
        Literal["STOPPED_AT_SPEND_CAP", "STOPPED_AT_TIME_LIMIT", "CANCELLED", "RESULT_NOT_WRITTEN"]
    ] = FieldInfo(alias="resultOnlyFrom")
    """
    Set when continue and finish only write the result from the answers the run has:
    no call, no charge, and the cap kept.
    """

    sides: List[DataRunSide]
    """
    The same calls per model and settings. The model in use has entries of its own.
    A setting with a second effort for router, guard, signal and filler prompts has
    an entry for each effort, and two settings that send the same model and effort
    share one. Roark's own scenario writer, simulated caller and grader are counted
    in stages and in the run's spend, not here.
    """

    spend_cap_changed_at: Optional[str] = FieldInfo(alias="spendCapChangedAt")
    """When the cap was last changed after the start (ISO 8601)."""

    spend_cap_usd_micros: Optional[float] = FieldInfo(alias="spendCapUsdMicros")
    """The cap. The run stops at it with what it has. In millionths of a dollar."""

    spent_usd_micros: float = FieldInfo(alias="spentUsdMicros")
    """What the run has cost you so far. In millionths of a dollar."""

    stage: Optional[
        Literal[
            "ACCESS_CHECK",
            "CONTROL_AND_SWEEP",
            "SPEED_WARM",
            "SPEED_COLD",
            "JUDGING",
            "SCENARIO_GENERATION",
            "SIMULATION",
            "SIMULATION_GRADING",
            "SCORING",
            "PROBES",
            "PROMPT_QUESTIONS",
            "PROMPT_CHANGES",
            "WRITING_RESULT",
        ]
    ]
    """
    Where the run is. After a continue, while it goes back through the stages it had
    already done, the stage it was in when it was continued, which `catchingUpTo`
    also names. Null until it has begun its first stage.
    """

    stage_results: List[DataRunStageResult] = FieldInfo(alias="stageResults")
    """
    Per stage that has ended, what it found, as figures. A speed stage gives each
    side's median time to its first token on agent turns, and how many timed
    requests that median is of. The time limit is judged on each request's time
    against the model in use's on the same request, so the result's speed figures
    can differ from a ratio of two of these medians.
    """

    stages: List[DataRunStage]
    """One entry per kind of call the run has made so far."""

    stops: List[DataRunStop]
    """
    The sides that send no more requests of a prompt, and why. Their other prompts
    carry on.
    """

    time_limit_stop: Optional[DataRunTimeLimitStop] = FieldInfo(alias="timeLimitStop")
    """
    Set while the status is STOPPED_AT_TIME_LIMIT. A run goes on by itself after
    each 9-hour stretch, with the same cap; `reason` says why this one stopped
    instead. Continue it, or finish it with what it has.
    """


class Data(BaseModel):
    """One model migration with its run and its result"""

    id: str

    compared_settings: List[DataComparedSetting] = FieldInfo(alias="comparedSettings")
    """The settings compared with the model in use."""

    conversation_count: int = FieldInfo(alias="conversationCount")

    created_at: str = FieldInfo(alias="createdAt")
    """When it was started or imported (ISO 8601)."""

    current_model: str = FieldInfo(alias="currentModel")
    """The provider's name for the model in use."""

    current_model_label: str = FieldInfo(alias="currentModelLabel")

    decisions: Optional[DataDecision]
    """The answers given to the result's open questions. Null while there is no result."""

    evidence: Optional[Literal["RECORDED_REQUESTS_ONLY", "RECORDED_REQUESTS_AND_SIMULATION"]]
    """
    What the verdict rests on, which is not always all that ran.
    RECORDED_REQUESTS_ONLY: replayed recorded requests, and no model is recommended;
    simulated conversations may still have been played and graded, and when they
    were, the verdict summary says why none could be counted.
    RECORDED_REQUESTS_AND_SIMULATION: simulated conversations count too. Null while
    there is no result, and for an imported one.
    """

    finished_at: Optional[str] = FieldInfo(alias="finishedAt")
    """When it ended. Null while it has not (ISO 8601)."""

    headline: Optional[str]
    """
    The verdict in one sentence. While a re-run you started plays the answer the
    verdict waits on, it reads "Re-running with your answer." Null while there is no
    result.
    """

    held_back_on_safety: bool = FieldInfo(alias="heldBackOnSafety")
    """
    Whether simulation held a setting back for breaking a safety expectation. False
    while there is no result, and for a result stored before this was kept.
    """

    name: str

    named_models: List[DataNamedModel] = FieldInfo(alias="namedModels")
    """
    The model each recorded name Roark does not know was run as, where one was named
    at the start.
    """

    recommended_model_label: Optional[str] = FieldInfo(alias="recommendedModelLabel")
    """
    The model the result points to. Null when it names none, and while there is no
    result.
    """

    request_count: int = FieldInfo(alias="requestCount")

    result: Optional[DataResult]
    """Null while there is none."""

    run: Optional[DataRun]
    """For a run Roark makes: its settings and progress. Null for an imported result."""

    source: Literal["IMPORTED", "ROARK"]
    """
    ROARK: a run Roark made. IMPORTED: a result Roark brought in from a run made
    elsewhere.
    """

    status: Literal[
        "PENDING", "RUNNING", "COMPLETED", "STOPPED_AT_SPEND_CAP", "STOPPED_AT_TIME_LIMIT", "CANCELLED", "FAILED"
    ]
    """
    PENDING and RUNNING: under way, ask again. A run goes on by itself after each
    9-hour stretch, with the same cap. STOPPED_AT_SPEND_CAP and
    STOPPED_AT_TIME_LIMIT: stopped with what it has; continue or finish it. For
    STOPPED_AT_TIME_LIMIT, `run.timeLimitStop` says why, what is done and what
    continuing costs at most. CANCELLED: stopped by a person. COMPLETED: it has a
    result. FAILED: see `run.failure`.
    """

    updated_at: str = FieldInfo(alias="updatedAt")
    """When it last changed (ISO 8601)."""

    verdict: Optional[Literal["SAFE", "SAFE_WITH_CHANGES", "NEEDS_CHANGES", "NEEDS_DECISION", "NOT_SAFE"]]
    """Null while there is no result."""

    verdict_basis: Literal["RESULT", "ANSWERS", "WAITING_ON_RERUN"] = FieldInfo(alias="verdictBasis")
    """
    RESULT: the verdict is the result's own. ANSWERS: it follows the answers given
    to the result's questions. WAITING_ON_RERUN: an answer needs a new run, so it is
    not known yet.
    """


class ModelMigrationUpdateSpendCapResponse(BaseModel):
    data: Data
    """One model migration with its run and its result"""

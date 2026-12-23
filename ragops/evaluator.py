"""Independent evaluation contracts for reviewed local policy cases."""

import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass

from ragops.models import DocumentRevision
from ragops.resolver import resolve_eligibility
from ragops.retrieval import AnswerResult, Evidence


@dataclass(frozen=True, slots=True)
class EvaluationCase:
    case_id: str
    dataset_version: str
    label_provenance: str
    query: str
    purchase_date: str | None
    known_at: str | None
    scope: str | None
    expected_status: str | None
    expected_answer: str | None = None
    expected_citation: Evidence | None = None


@dataclass(frozen=True, slots=True)
class CheckResult:
    status: str
    reason: str


@dataclass(frozen=True, slots=True)
class EvaluationResult:
    case_id: str
    dataset_version: str
    label_provenance: str
    status: str
    reason: str
    fact: CheckResult
    citation: CheckResult
    abstention: CheckResult


def _normalize_fact(text: str | None) -> str | None:
    """Compare complete clauses while tolerating minor formatting differences."""
    if not isinstance(text, str):
        return None
    return " ".join(text.casefold().split()).removesuffix(".").rstrip()


def _check_evidence(
    evidence: Evidence | None,
    case: EvaluationCase,
    histories: Mapping[str, tuple[DocumentRevision, ...]],
) -> CheckResult:
    """Verify a citation against trusted history, independently of retrieval ranks."""
    if evidence is None:
        return CheckResult("FAIL", "The citation is missing.")
    history = histories.get(evidence.doc_id)
    if history is None:
        return CheckResult("FAIL", "The cited document is absent from the source histories.")
    if any(revision.doc_id != evidence.doc_id for revision in history):
        return CheckResult("UNKNOWN", "The supplied document history is inconsistent.")
    matches = [revision for revision in history if revision.revision_id == evidence.revision_id]
    if not matches:
        return CheckResult("FAIL", "The cited revision is absent from the document history.")
    if len(matches) != 1:
        return CheckResult("UNKNOWN", "The supplied history contains duplicate revision identities.")
    revision = matches[0]
    if evidence.source_id != revision.source_id:
        return CheckResult("FAIL", "The citation source ID does not match the stored revision.")
    passages = re.split(r";|\r?\n", revision.text)
    index = evidence.passage_index
    if (
        type(index) is not int
        or not 0 <= index < len(passages)
        or not evidence.passage
        or passages[index].strip() != evidence.passage
    ):
        return CheckResult("FAIL", "The cited passage index or exact text does not match the source.")

    resolution = resolve_eligibility(history, case.purchase_date, case.known_at, case.scope)
    if resolution.status != "ELIGIBLE":
        return CheckResult("FAIL", f"The cited revision is not eligible. {resolution.reason}")
    if resolution.revision != revision:
        return CheckResult("FAIL", "The cited revision is not the eligible revision for this context.")
    return CheckResult("PASS", "The exact cited passage exists in an eligible source revision.")


def _label_problem(
    case: EvaluationCase,
    histories: Mapping[str, tuple[DocumentRevision, ...]],
) -> str | None:
    """Require a usable reviewed expectation before judging an observation."""
    review_metadata = (case.case_id, case.dataset_version, case.label_provenance, case.query)
    if not all(value.strip() for value in review_metadata):
        return "A case identity, dataset version, query or reviewed label provenance is missing."
    if case.expected_status not in ("ANSWERED", "CLARIFY", "ABSTAIN"):
        return "The reviewed expected answer status is missing or unsupported."
    if case.expected_status == "ANSWERED":
        if not _normalize_fact(case.expected_answer):
            return "The reviewed expected fact is missing."
        expected_citation = case.expected_citation
        if expected_citation is None:
            return "The reviewed expected citation is missing."
        evidence = _check_evidence(expected_citation, case, histories)
        if evidence.status != "PASS":
            return f"The reviewed expected citation cannot be verified. {evidence.reason}"
        if _normalize_fact(expected_citation.passage) != _normalize_fact(case.expected_answer):
            return "The reviewed expected fact disagrees with its source passage."
    else:
        if case.expected_citation is not None:
            return "An abstention or clarification expectation cannot require a citation in this pilot."
        if case.expected_status == "ABSTAIN" and case.expected_answer is not None:
            return "The reviewed abstention expectation includes an answer."
        if case.expected_status == "CLARIFY" and not _normalize_fact(case.expected_answer):
            return "The reviewed clarification question is missing."
    return None


def _unassessed_result(case: EvaluationCase, status: str, reason: str) -> EvaluationResult:
    check = CheckResult("UNKNOWN" if status == "UNKNOWN" else "NOT_RUN", reason)
    return EvaluationResult(
        case.case_id, case.dataset_version, case.label_provenance,
        status, reason, check, check, check,
    )


def _check_abstention(case: EvaluationCase, actual: AnswerResult) -> CheckResult:
    if actual.status != case.expected_status:
        return CheckResult("FAIL", f"Expected {case.expected_status} but observed {actual.status}.")
    if case.expected_status == "ABSTAIN" and actual.answer is not None:
        return CheckResult("FAIL", "The abstention contains an unsupported answer.")
    if case.expected_status == "CLARIFY" and actual.answer != case.expected_answer:
        return CheckResult("FAIL", "The reviewed clarification question was not returned exactly.")
    return CheckResult("PASS", "The answer, abstention or clarification status matches the expectation.")


def evaluate_case(
    case: EvaluationCase,
    actual: AnswerResult | None,
    histories: Mapping[str, tuple[DocumentRevision, ...]],
    *,
    skipped: bool = False,
    execution_error: str | None = None,
) -> EvaluationResult:
    """Compare an observation against supplied gold and complete trusted histories.

    Execution failures and deliberately skipped cases are supplied explicitly by
    the caller. Neither retrieval scores nor runtime reasons determine the verdict.
    """
    if execution_error is not None:
        return _unassessed_result(case, "INFRA_ERROR", f"Execution failed. {execution_error}")
    if skipped:
        return _unassessed_result(case, "NOT_RUN", "The case was deliberately not executed.")
    if actual is None:
        return _unassessed_result(case, "UNKNOWN", "No observed result was supplied.")
    problem = _label_problem(case, histories)
    if problem is not None:
        return _unassessed_result(case, "UNKNOWN", problem)

    if case.expected_status == "ANSWERED":
        if _normalize_fact(actual.answer) == _normalize_fact(case.expected_answer):
            fact = CheckResult("PASS", "The complete answer clause matches the reviewed fact.")
        else:
            fact = CheckResult("FAIL", "The answer clause differs from the reviewed expected fact.")
        citation = _check_evidence(actual.citation, case, histories)
        if citation.status == "PASS" and actual.citation != case.expected_citation:
            citation = CheckResult("FAIL", "The citation differs from the reviewed expected evidence.")
    else:
        fact = CheckResult("NOT_APPLICABLE", "No factual answer is expected.")
        if actual.citation is None:
            citation = CheckResult("PASS", "No citation was required or returned.")
        else:
            citation = CheckResult("FAIL", "The abstention or clarification contains an unexpected citation.")
    abstention = _check_abstention(case, actual)

    issues = [
        check for check in (fact, citation, abstention)
        if check.status not in ("PASS", "NOT_APPLICABLE")
    ]
    if any(check.status == "FAIL" for check in issues):
        status = "FAIL"
    elif issues:
        status = "UNKNOWN"
    else:
        status = "PASS"
    reason = " ".join(check.reason for check in issues) if issues else "All required checks passed."
    return EvaluationResult(
        case.case_id, case.dataset_version, case.label_provenance,
        status, reason, fact, citation, abstention,
    )


def summarize_results(results: Iterable[EvaluationResult]) -> dict[str, int]:
    """Count every supplied case outcome, including those without a verdict."""
    counts = dict.fromkeys(("PASS", "FAIL", "UNKNOWN", "INFRA_ERROR", "NOT_RUN"), 0)
    for result in results:
        counts[result.status] += 1
    return {**counts, "total": sum(counts.values()), "verified": counts["PASS"] + counts["FAIL"]}

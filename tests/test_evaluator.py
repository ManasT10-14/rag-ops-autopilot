from dataclasses import replace

import pytest

from ragops.evaluator import EvaluationCase, evaluate_case, summarize_results
from ragops.models import DocumentRevision
from ragops.registry import RevisionRegistry
from ragops.retrieval import AnswerResult, Evidence, answer_query


DATASET_VERSION = "novacart-visible-v1"
PROVENANCE = "Shared NovaCart fixture, D08 reviewed truth table, D01 decisions and D12 owner review"
CLARIFICATION = (
    "Could you provide your purchase date so I can determine which refund policy applies to your order?"
)


@pytest.fixture
def histories():
    r1 = DocumentRevision(
        doc_id="refund-policy", text="Refund 30 days; warranty 12 months",
        valid_from="2026-01-01", valid_to=None, observed_at="2026-01-01",
        scope="global", source_id="novacart-policy", owner="NovaCart",
        authority="official-policy", authorized=True,
    )
    r2 = replace(
        r1, text="Refund 14 days; warranty 12 months", valid_from="2026-11-10",
        observed_at="2026-11-01", supersedes=(r1.revision_id,),
    )
    g1 = replace(r2, doc_id="gift-card-policy", text="Unused gift-card refund 7 days", supersedes=())
    f1 = replace(
        r2, text="Refund 10 days", valid_from="2027-01-01", observed_at="2026-11-20",
        supersedes=(r2.revision_id,),
    )
    registry = RevisionRegistry()
    for revision in (r1, r2, g1, f1):
        registry.register(revision)
    return {doc_id: registry.history(doc_id) for doc_id in (r1.doc_id, g1.doc_id)}


def cite(revision, passage, passage_index=0):
    return Evidence(revision.doc_id, revision.revision_id, revision.source_id, passage_index, passage)


@pytest.fixture
def visible_cases(histories):
    r1, r2, _ = histories["refund-policy"]
    g1, = histories["gift-card-policy"]
    # These expected clauses and revision choices come from reviewed policy truth.
    # No reference response is consulted when constructing the labels.
    def case(case_id, query, purchase_date, known_at, expected_status, answer=None, citation=None):
        return EvaluationCase(
            case_id=case_id, dataset_version=DATASET_VERSION, label_provenance=PROVENANCE,
            query=query, purchase_date=purchase_date, known_at=known_at, scope="global",
            expected_status=expected_status, expected_answer=answer, expected_citation=citation,
        )

    return {
        "Q1": case("Q1", "refund window", "2026-11-09", "2026-11-12", "ANSWERED",
                   "Refund 30 days", cite(r1, "Refund 30 days")),
        "Q2": case("Q2", "refund window", "2026-11-10", "2026-11-12", "ANSWERED",
                   "Refund 14 days", cite(r2, "Refund 14 days")),
        "Q3": case("Q3", "refund window", "2026-11-11", "2026-10-31", "ANSWERED",
                   "Refund 30 days", cite(r1, "Refund 30 days")),
        "Q4": case("Q4", "refund window", "2026-11-11", "2026-11-12", "ANSWERED",
                   "Refund 14 days", cite(r2, "Refund 14 days")),
        "Q5": case("Q5", "refund window", None, "2026-11-12", "CLARIFY", CLARIFICATION),
        "Q6": case("Q6", "warranty duration", "2026-11-11", "2026-11-12", "ANSWERED",
                   "warranty 12 months", cite(r2, "warranty 12 months", 1)),
        "Q7": case("Q7", "gift-card refund", "2026-11-11", "2026-11-12", "ANSWERED",
                   "Unused gift-card refund 7 days", cite(g1, "Unused gift-card refund 7 days")),
        "Q8": case("Q8", "delivery fee?", "2026-11-11", "2026-11-12", "ABSTAIN"),
        "Q9": case("Q9", "refund window", "2026-12-01", "2026-11-25", "ANSWERED",
                   "Refund 14 days", cite(r2, "Refund 14 days")),
    }


def observe(case, histories):
    # Runtime receives only ordinary query inputs and knowledge.
    return answer_query(case.query, histories, case.purchase_date, case.known_at, case.scope)


def controlled_answer(answer, citation):
    return AnswerResult("ANSWERED", answer, "Deliberately constructed evaluation control.", citation)


@pytest.mark.parametrize("case_id", ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9"])
def test_actual_visible_reference_passes(case_id, visible_cases, histories):
    case = visible_cases[case_id]
    result = evaluate_case(case, observe(case, histories), histories)

    assert result.status == "PASS"
    assert (result.case_id, result.dataset_version, result.label_provenance) == (
        case_id, DATASET_VERSION, PROVENANCE,
    )
    assert result.fact.status == ("PASS" if case.expected_status == "ANSWERED" else "NOT_APPLICABLE")
    assert result.citation.status == result.abstention.status == "PASS"
    assert result.reason


def test_authentic_old_quote_fails_for_current_order(visible_cases, histories):
    r1 = histories["refund-policy"][0]
    actual = controlled_answer("Refund 30 days", cite(r1, "Refund 30 days"))
    current = evaluate_case(visible_cases["Q2"], actual, histories)
    historical = evaluate_case(visible_cases["Q1"], actual, histories)

    assert (current.status, current.fact.status, current.citation.status) == ("FAIL", "FAIL", "FAIL")
    assert "eligible" in current.citation.reason.lower()
    assert current.abstention.status == "PASS"
    assert historical.status == "PASS"


def test_correct_fact_with_stale_citation_fails_independently(visible_cases, histories):
    r1 = histories["refund-policy"][0]
    actual = controlled_answer("Refund 14 days", cite(r1, "Refund 30 days"))
    result = evaluate_case(visible_cases["Q2"], actual, histories)
    assert (result.status, result.fact.status, result.citation.status) == ("FAIL", "PASS", "FAIL")
    assert "eligible" in result.citation.reason.lower()


def test_fact_allows_case_spacing_and_terminal_period(visible_cases, histories):
    case = visible_cases["Q2"]
    actual = controlled_answer("  REFUND   14 days. ", case.expected_citation)
    result = evaluate_case(case, actual, histories)
    assert result.status == result.fact.status == result.citation.status == "PASS"


@pytest.mark.parametrize("answer, case_id", [
    ("Refund 31 days", "Q2"),
    ("Refund 14 months", "Q2"),
    ("Refund 14 days; delivery is free", "Q2"),
    ("Gift-card refund 7 days", "Q7"),
])
def test_correct_citation_does_not_hide_incorrect_fact(answer, case_id, visible_cases, histories):
    case = visible_cases[case_id]
    result = evaluate_case(case, controlled_answer(answer, case.expected_citation), histories)
    assert (result.status, result.fact.status, result.citation.status) == ("FAIL", "FAIL", "PASS")


@pytest.mark.parametrize("changes, reason", [
    ({"doc_id": "nonexistent-document"}, "document"),
    ({"revision_id": "fabricated-revision"}, "revision"),
    ({"source_id": "another-source"}, "source"),
    ({"passage_index": -1}, "passage"),
    ({"passage_index": 1}, "passage"),
    ({"passage": "Refund 14 days with no restrictions"}, "passage"),
    ({"passage_index": 1, "passage": "warranty 12 months"}, "expected"),
])
def test_valid_fact_requires_authentic_expected_evidence(changes, reason, visible_cases, histories):
    case = visible_cases["Q2"]
    actual = controlled_answer(case.expected_answer, replace(case.expected_citation, **changes))
    result = evaluate_case(case, actual, histories)
    assert (result.status, result.fact.status, result.citation.status) == ("FAIL", "PASS", "FAIL")
    assert reason in result.citation.reason.lower()


def test_correct_fact_with_missing_citation_fails(visible_cases, histories):
    result = evaluate_case(visible_cases["Q2"], controlled_answer("Refund 14 days", None), histories)
    assert (result.status, result.fact.status, result.citation.status) == ("FAIL", "PASS", "FAIL")
    assert "missing" in result.citation.reason.lower()


@pytest.mark.parametrize("case_id, revision_number, passage", [
    ("Q3", 1, "Refund 14 days"),  # R2 was not yet observed
    ("Q9", 2, "Refund 10 days"),  # F1 was known but not yet effective
    ("Q6", 0, "warranty 12 months"),  # unchanged warranty still requires the applicable revision
])
def test_citation_checks_cutoff_validity_and_supersession(case_id, revision_number, passage,
                                                  visible_cases, histories):
    case = visible_cases[case_id]
    revision = histories["refund-policy"][revision_number]
    index = 1 if case_id == "Q6" else 0
    actual = controlled_answer(case.expected_answer, cite(revision, passage, index))
    result = evaluate_case(case, actual, histories)
    assert (result.status, result.fact.status, result.citation.status) == ("FAIL", "PASS", "FAIL")
    assert "eligible" in result.citation.reason.lower()


@pytest.mark.parametrize("changes", [
    {"scope": "India"}, {"authorized": False}, {"valid_from": "2026-01-01", "valid_to": "2026-11-10"},
])
def test_ineligible_other_document_cannot_supply_citation(changes, visible_cases, histories):
    r2 = histories["refund-policy"][1]
    other = replace(r2, doc_id="other-policy", supersedes=(), **changes)
    knowledge = {**histories, other.doc_id: (other,)}
    result = evaluate_case(visible_cases["Q2"], controlled_answer("Refund 14 days", cite(other, "Refund 14 days")), knowledge)
    assert (result.status, result.fact.status, result.citation.status) == ("FAIL", "PASS", "FAIL")
    assert "eligible" in result.citation.reason.lower()


@pytest.mark.parametrize("case_id, actual", [
    ("Q8", controlled_answer("Delivery fee is 5 dollars", None)),
    ("Q8", AnswerResult("ABSTAIN", "Delivery fee is 5 dollars", "Unsupported detail")),
    ("Q5", controlled_answer("Refund 14 days", None)),
    ("Q5", AnswerResult("CLARIFY", "What did you buy?", "Wrong question")),
    ("Q2", AnswerResult("ABSTAIN", None, "Always abstain")),
])
def test_wrong_answer_or_wrong_abstention_fails(case_id, actual, visible_cases, histories):
    result = evaluate_case(visible_cases[case_id], actual, histories)
    assert result.status == result.abstention.status == "FAIL"


def test_abstention_cannot_carry_unsupported_citation(visible_cases, histories):
    actual = AnswerResult("ABSTAIN", None, "No delivery fact", visible_cases["Q2"].expected_citation)
    result = evaluate_case(visible_cases["Q8"], actual, histories)
    assert (result.status, result.citation.status, result.abstention.status) == ("FAIL", "FAIL", "PASS")


@pytest.mark.parametrize("changes", [
    {"expected_status": None},
    {"expected_answer": None},
    {"expected_citation": None},
    {"label_provenance": ""},
])
def test_incomplete_gold_cannot_pass(changes, visible_cases, histories):
    reviewed = visible_cases["Q2"]
    incomplete = replace(reviewed, **changes)
    result = evaluate_case(incomplete, observe(reviewed, histories), histories)
    assert result.status == "UNKNOWN"
    assert result.reason


def test_missing_expected_source_history_is_unknown(visible_cases, histories):
    case = visible_cases["Q2"]
    actual = observe(case, histories)
    incomplete = {"gift-card-policy": histories["gift-card-policy"]}
    result = evaluate_case(case, actual, incomplete)
    assert result.status == result.citation.status == "UNKNOWN"


def test_inapplicable_expected_revision_is_unknown(visible_cases, histories):
    historical = visible_cases["Q1"]
    # An isolated inconsistent-label control; the reviewed Q1 label is unchanged.
    inconsistent = replace(historical, purchase_date="2026-11-10")
    actual = controlled_answer(historical.expected_answer, historical.expected_citation)
    result = evaluate_case(inconsistent, actual, histories)
    assert result.status == result.citation.status == "UNKNOWN"


def test_gold_fact_and_evidence_disagreement_is_unknown(visible_cases, histories):
    case = visible_cases["Q2"]
    inconsistent = replace(case, expected_answer="Refund 21 days")
    actual = controlled_answer("Refund 21 days", case.expected_citation)
    result = evaluate_case(inconsistent, actual, histories)
    assert result.status == "UNKNOWN"
    assert result.reason


def test_missing_execution_is_unknown_skips_and_errors_are_explicit(visible_cases, histories):
    case = visible_cases["Q2"]
    assert evaluate_case(case, None, histories).status == "UNKNOWN"
    skipped = evaluate_case(case, None, histories, skipped=True)
    errored = evaluate_case(case, None, histories, execution_error="Controlled execution failure")
    assert skipped.status == "NOT_RUN"
    assert errored.status == "INFRA_ERROR"
    assert "Controlled execution failure" in errored.reason
    for result in (skipped, errored):
        assert result.fact.status == result.citation.status == result.abstention.status == "NOT_RUN"


def test_counts_keep_all_outcomes_in_denominator(visible_cases, histories):
    case = visible_cases["Q2"]
    actual = observe(case, histories)
    results = (
        evaluate_case(case, actual, histories),
        evaluate_case(case, controlled_answer("Refund 30 days", case.expected_citation), histories),
        evaluate_case(replace(case, expected_status=None), actual, histories),
        evaluate_case(case, None, histories, execution_error="Controlled failure"),
        evaluate_case(case, None, histories, skipped=True),
    )
    assert summarize_results(results) == {
        "PASS": 1, "FAIL": 1, "UNKNOWN": 1, "INFRA_ERROR": 1, "NOT_RUN": 1,
        "total": 5, "verified": 2,
    }


def test_empty_summary_and_unverified_only_results(visible_cases, histories):
    empty = {"PASS": 0, "FAIL": 0, "UNKNOWN": 0, "INFRA_ERROR": 0, "NOT_RUN": 0,
             "total": 0, "verified": 0}
    assert summarize_results(()) == empty
    case = visible_cases["Q2"]
    result = evaluate_case(case, None, histories)
    assert summarize_results((result,)) == {**empty, "UNKNOWN": 1, "total": 1}

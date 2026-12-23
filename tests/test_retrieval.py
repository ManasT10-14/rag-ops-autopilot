from contextlib import closing
from dataclasses import replace

import pytest

from ragops.models import DocumentRevision
from ragops.registry import RevisionRegistry
from ragops.retrieval import answer_query
from ragops.sqlite_registry import SQLiteRevisionRegistry


@pytest.fixture
def r1():
    return DocumentRevision(
        doc_id="refund-policy",
        text="Refund 30 days; warranty 12 months",
        valid_from="2026-01-01",
        valid_to=None,
        observed_at="2026-01-01",
        scope="global",
        source_id="novacart-policy",
        owner="NovaCart",
        authority="official-policy",
        authorized=True,
    )


@pytest.fixture
def r2(r1):
    return replace(
        r1,
        text="Refund 14 days; warranty 12 months",
        valid_from="2026-11-10",
        observed_at="2026-11-01",
        supersedes=(r1.revision_id,),
    )


@pytest.fixture
def g1(r2):
    return replace(
        r2,
        doc_id="gift-card-policy",
        text="Unused gift-card refund 7 days",
        supersedes=(),
    )


def ask(query, histories, purchase_date="2026-11-10", known_at="2026-11-12", scope="global"):
    return answer_query(query, histories, purchase_date, known_at, scope)


def assert_cited_fact(result, revision, passage, passage_index=0):
    assert result.status == "ANSWERED"
    assert result.answer == passage
    assert result.citation is not None
    assert result.citation.doc_id == revision.doc_id
    assert result.citation.revision_id == revision.revision_id
    assert result.citation.source_id == revision.source_id
    assert result.citation.passage == passage
    assert result.citation.passage_index == passage_index
    assert passage in revision.text
    assert result.citation in [candidate.evidence for candidate in result.candidates]
    assert result.reason


def assert_abstained(result, reason):
    assert result.status == "ABSTAIN"
    assert result.answer is None
    assert result.citation is None
    assert reason in result.reason.lower()


@pytest.mark.parametrize(
    "purchase_date, known_at, expected_revision, expected_passage",
    [
        ("2026-11-09", "2026-11-12", "r1", "Refund 30 days"),  # Q1
        ("2026-11-10", "2026-11-12", "r2", "Refund 14 days"),  # Q2
        ("2026-11-11", "2026-10-31", "r1", "Refund 30 days"),  # Q3
        ("2026-11-11", "2026-11-12", "r2", "Refund 14 days"),  # Q4
    ],
)
def test_refund_uses_applicable_revision(r1, r2, purchase_date, known_at, expected_revision, expected_passage):
    registry = RevisionRegistry()
    registry.register(r1)
    registry.register(r2)
    history = registry.history(r1.doc_id)

    result = ask("refund window", {r1.doc_id: history}, purchase_date, known_at)

    revision = r1 if expected_revision == "r1" else r2
    assert_cited_fact(result, revision, expected_passage)
    assert {candidate.evidence.revision_id for candidate in result.candidates} == {revision.revision_id}
    assert registry.history(r1.doc_id) == history


def test_owner_token_overlap_lab(r1):
    revision = replace(r1, text="Refund window 21 days; warranty 12 months")
    result = ask("REFUND window?", {revision.doc_id: (revision,)})

    assert_cited_fact(result, revision, "Refund window 21 days")
    assert [(candidate.evidence.passage, candidate.score) for candidate in result.candidates] == [
        ("Refund window 21 days", 2),
        ("warranty 12 months", 0),
    ]
    assert all(candidate.reason for candidate in result.candidates)


def test_superseded_stronger_match_cannot_win(r1, r2):
    old = replace(r1, text="Refund window policy 30 days; warranty 12 months")
    current = replace(r2, supersedes=(old.revision_id,))
    history = {old.doc_id: (old, current)}

    result = ask("refund window policy", history)

    assert_cited_fact(result, current, "Refund 14 days")
    assert result.candidates[0].score == 1
    assert all(candidate.evidence.revision_id != old.revision_id for candidate in result.candidates)
    historical = ask("refund window policy", history, purchase_date="2026-11-09")
    assert_cited_fact(historical, old, "Refund window policy 30 days")
    assert historical.candidates[0].score == 3


@pytest.mark.parametrize("changes", [{"authorized": False}, {"valid_to": "2026-11-10"}])
def test_unauthorized_or_expired_stronger_match_is_excluded(r1, r2, changes):
    excluded = replace(
        r1,
        doc_id="other-refund-policy",
        text="Refund window policy 99 days",
        **changes,
    )
    result = ask("refund window policy", {r1.doc_id: (r1, r2), excluded.doc_id: (excluded,)})

    assert_cited_fact(result, r2, "Refund 14 days")
    assert all(candidate.evidence.revision_id != excluded.revision_id for candidate in result.candidates)


def test_observed_future_rule_is_not_yet_effective(r1, r2):
    future = replace(
        r2,
        text="Refund window 10 days",
        valid_from="2027-01-01",
        observed_at="2026-11-20",
        supersedes=(r2.revision_id,),
    )
    result = ask("refund window", {r1.doc_id: (r1, r2, future)}, "2026-12-01", "2026-11-25")

    assert_cited_fact(result, r2, "Refund 14 days")
    assert all(candidate.evidence.revision_id != future.revision_id for candidate in result.candidates)


def test_delivery_fee_abstains_even_with_applicable_policy(r1, r2):
    result = ask("delivery fee?", {r1.doc_id: (r1, r2)})  # Q8

    assert_abstained(result, "support")
    assert len(result.candidates) == 2
    assert all(candidate.score == 0 for candidate in result.candidates)


def test_positive_overlap_alone_does_not_support_an_answer(r1, r2):
    result = ask("refund delivery fee?", {r1.doc_id: (r1, r2)})

    assert_abstained(result, "support")
    assert result.candidates[0].score == 1


def test_missing_purchase_date_uses_approved_clarification(r1, r2):
    result = ask("refund window", {r1.doc_id: (r1, r2)}, purchase_date=None)  # Q5

    assert result.status == "CLARIFY"
    assert result.answer == "Could you provide your purchase date so I can determine which refund policy applies to your order?"
    assert result.citation is None
    assert result.candidates == ()


@pytest.mark.parametrize(
    "changes, reason",
    [({"scope": "India"}, "scope"), ({"known_at": None}, "knowledge cutoff"), ({"purchase_date": "2026-02-30"}, "purchase date")],
)
def test_invalid_or_unsupported_context_cannot_enter_ranking(r1, r2, changes, reason):
    result = ask("refund window", {r1.doc_id: (r1, r2)}, **changes)

    assert_abstained(result, reason)
    assert result.candidates == ()


def test_conflicting_revisions_abstain(r1, r2):
    conflicting = replace(r2, supersedes=())
    result = ask("refund window", {r1.doc_id: (r1, conflicting)})  # Q10

    assert_abstained(result, "supersession")
    assert result.candidates == ()


def test_unknown_effective_start_abstains(r1, r2):
    unknown = replace(r2, valid_from=None)
    result = ask("refund window", {r1.doc_id: (r1, unknown)})

    assert_abstained(result, "effective start")
    assert result.candidates == ()


def test_warranty_cites_warranty_passage(r1, r2):
    result = ask("Warranty duration?", {r1.doc_id: (r1, r2)})  # Q6
    assert_cited_fact(result, r2, "warranty 12 months", passage_index=1)


def test_gift_card_fact_is_distinct_from_ordinary_refund(r1, r2, g1):
    histories = {r1.doc_id: (r1, r2), g1.doc_id: (g1,)}

    result = ask("gift-card refund", histories)  # Q7
    assert_cited_fact(result, g1, "Unused gift-card refund 7 days")
    assert_cited_fact(ask("refund window", histories), r2, "Refund 14 days")


@pytest.mark.parametrize("known_at, gift_card_present", [("2026-10-31", True), ("2026-11-12", False)])
def test_gift_card_abstains_when_evidence_absent_or_not_known(r1, r2, g1, known_at, gift_card_present):
    histories = {r1.doc_id: (r1, r2), g1.doc_id: (g1,) if gift_card_present else ()}
    result = ask("gift-card refund", histories, known_at=known_at)

    assert_abstained(result, "support")
    assert all(candidate.evidence.revision_id != g1.revision_id for candidate in result.candidates)


def test_compatible_tied_scores_are_deterministic(r2):
    copy = replace(r2, doc_id="alternative-policy", source_id="another-source")
    histories = {r2.doc_id: (r2,), copy.doc_id: (copy,)}
    reversed_histories = dict(reversed(tuple(histories.items())))

    result = ask("refund window", histories)

    assert_cited_fact(result, copy, "Refund 14 days")
    assert [(candidate.evidence.doc_id, candidate.score) for candidate in result.candidates] == [
        (copy.doc_id, 1), (r2.doc_id, 1), (copy.doc_id, 0), (r2.doc_id, 0),
    ]
    assert result == ask("refund window", reversed_histories)


def test_conflicting_eligible_facts_cannot_be_resolved_by_score(r2):
    other = replace(r2, doc_id="alternative-policy", text="Refund window 21 days")
    result = ask("refund window", {r2.doc_id: (r2,), other.doc_id: (other,)})

    assert_abstained(result, "conflict")
    assert {candidate.evidence.revision_id for candidate in result.candidates if candidate.score > 0} == {
        r2.revision_id, other.revision_id,
    }


def test_reads_reopened_sqlite_history(tmp_path, r1, r2):
    database = tmp_path / "pilot.sqlite3"
    with closing(SQLiteRevisionRegistry(database)) as registry:
        registry.register(r1)
        registry.register(r2)

    with closing(SQLiteRevisionRegistry(database)) as registry:
        history = registry.history(r1.doc_id)
        result = ask("refund window", {r1.doc_id: history})
        assert_cited_fact(result, r2, "Refund 14 days")
        assert registry.get(result.citation.revision_id).text == r2.text
        assert registry.history(r1.doc_id) == history

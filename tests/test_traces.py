"""D15 acceptance checks for synthetic, runtime-only request observations."""

from dataclasses import asdict, replace

import pytest

from ragops.comparison import REFERENCE_VERSION
from ragops.models import DocumentRevision
from ragops.retrieval import answer_query
from ragops.snapshots import freeze_snapshot
from ragops.traces import trace_query


@pytest.fixture
def k1():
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
    return freeze_snapshot({r1.doc_id: (r1, r2)})


def ask(snapshot, query_id="Q2", query="refund window", purchase_date="2026-11-10"):
    return trace_query(query_id, query, snapshot, purchase_date, "2026-11-12", "global")


def test_q2_records_supersession_ranking_and_exact_citation(k1):
    r1, r2 = k1.to_histories()["refund-policy"]
    trace = ask(k1)
    assert trace.result.status == "ANSWERED"
    assert trace.result.answer == "Refund 14 days"
    assert trace.result.citation.passage_index == 0
    assert trace.result.citation.source_id == r2.source_id
    assert trace.result.citation.revision_id == r2.revision_id

    assert trace.eligibility is not None, "Missing the document eligibility decision"
    decision, = trace.eligibility
    assert (decision.doc_id, decision.status, decision.revision_id) == (
        r2.doc_id, "ELIGIBLE", r2.revision_id,
    )
    exclusion, = decision.exclusions
    assert exclusion.revision_id == r1.revision_id
    assert "supersed" in exclusion.reason.lower()
    assert trace.ranking == trace.result.candidates
    assert [(item.evidence.passage, item.score) for item in trace.ranking] == [
        ("Refund 14 days", 1), ("warranty 12 months", 0),
    ]
    assert trace.ranking[0].evidence == trace.result.citation


def test_q5_clarifies_before_eligibility_or_ranking(k1):
    trace = ask(k1, "Q5", purchase_date=None)
    assert trace.result.status == "CLARIFY"
    assert trace.result.answer == (
        "Could you provide your purchase date so I can determine which refund policy applies to your order?"
    )
    assert trace.result.citation is None
    assert trace.eligibility is None
    assert trace.ranking is None


def test_q8_abstention_keeps_observed_candidates(k1):
    trace = ask(k1, "Q8", "delivery fee?", "2026-11-11")
    assert trace.result.status == "ABSTAIN"
    assert trace.result.answer is None and trace.result.citation is None
    assert "support" in trace.result.reason.lower()
    assert trace.ranking == trace.result.candidates
    assert [item.score for item in trace.ranking] == [0, 0]


def test_completed_empty_ranking_differs_from_skipped_ranking(k1):
    r1, _ = k1.to_histories()["refund-policy"]
    empty = replace(r1, text=" ;\n ")
    trace = ask(freeze_snapshot({r1.doc_id: (empty,)}))
    assert trace.result.status == "ABSTAIN"
    assert trace.ranking == ()
    assert ask(k1, "Q5", purchase_date=None).ranking is None


@pytest.mark.parametrize("query_id, query, purchase_date", [
    ("Q2", "refund window", "2026-11-10"),
    ("Q5", "refund window", None),
    ("Q8", "delivery fee?", "2026-11-11"),
])
def test_trace_preserves_ordinary_retrieval(k1, query_id, query, purchase_date):
    ordinary = answer_query(query, k1.to_histories(), purchase_date, "2026-11-12", "global")
    assert ask(k1, query_id, query, purchase_date).result == ordinary


def test_run_identity_pins_real_context_without_evaluation_labels(k1):
    first = ask(k1)
    second = ask(k1)
    assert first.query_id == second.query_id == "Q2"
    assert first.snapshot_id == k1.snapshot_id == (
        "d363c3fb74bf38fbeeeb426b9730d22191f4fd71f3bfeed3fde6197192942e4f"
    )
    assert (first.purchase_date, first.known_at, first.scope) == ("2026-11-10", "2026-11-12", "global")
    assert first.run_id and second.run_id and first.run_id != second.run_id
    assert first.reference_version == second.reference_version == REFERENCE_VERSION
    assert "gold_id" not in asdict(first)
    assert "manifest_id" not in asdict(first)


def test_failure_during_passage_reading_keeps_only_completed_observations(k1, monkeypatch):
    def unavailable(passage):
        raise RuntimeError("Synthetic passage reader unavailable")

    monkeypatch.setattr("ragops.retrieval._read_fact", unavailable)
    trace = ask(k1)
    assert trace.execution_status == "INFRA_ERROR"
    assert "RuntimeError" in trace.error
    assert trace.eligibility[0].status == "ELIGIBLE"
    assert trace.ranking is None
    assert trace.result is None

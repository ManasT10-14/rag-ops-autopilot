"""D17 selection from prior observations and reviewed section comparisons."""

from dataclasses import replace

import pytest

from ragops.lineage import select_by_lineage
from ragops.models import DocumentRevision
from ragops.sections import compare_sections
from ragops.snapshots import freeze_snapshot
from ragops.traces import trace_query


KEYS = ("refund", "warranty")
UNIVERSE = {"T1", "T2", "T3", "T4"}


@pytest.fixture
def r1():
    return DocumentRevision(
        doc_id="refund-policy", text="Refund 30 days; warranty 12 months",
        valid_from="2026-01-01", valid_to=None, observed_at="2026-01-01",
        scope="global", source_id="novacart-policy", owner="NovaCart",
        authority="official-policy", authorized=True,
    )


def observe(revision, query_id, question="refund window", purchase="2026-11-09"):
    snapshot = freeze_snapshot({revision.doc_id: (revision,)})
    return trace_query(query_id, question, snapshot, purchase, "2026-11-12", "global")


@pytest.fixture
def toy(r1):
    # Teaching rankings are deliberately narrower than the reference retriever.
    traces = []
    for query_id, question, indexes in [
        ("T1", "refund window", (0,)),
        ("T2", "warranty duration", (1,)),
        ("T3", "refund and warranty", (0, 1)),
        ("T4", "gift cards", ()),
    ]:
        trace = observe(r1, query_id, question)
        passages = {item.evidence.passage_index: item for item in trace.ranking}
        ranking = tuple(passages[index] for index in indexes)
        result = replace(trace.result, candidates=ranking, citation=None)
        traces.append(replace(trace, ranking=ranking, result=result))
    return traces


@pytest.mark.parametrize("text, expected, t3_keys", [
    ("Refund 14 days; warranty 12 months", {"T1", "T3"}, {"refund"}),
    ("Refund 30 days; warranty 6 months", {"T2", "T3"}, {"warranty"}),
    ("Refund 14 days; warranty 6 months", {"T1", "T2", "T3"}, {"refund", "warranty"}),
    ("Refund 30 days; warranty 12 months", set(), set()),
])
def test_reviewed_toy_edges(r1, toy, text, expected, t3_keys):
    comparison = compare_sections(r1, replace(r1, text=text), KEYS, KEYS)
    report = select_by_lineage(UNIVERSE, toy + [toy[2]], comparison)

    assert report.selected == expected
    assert report.eligible == UNIVERSE
    assert report.deferred == dict.fromkeys(UNIVERSE - expected, "NOT_RUN")
    assert report.gaps == {}
    assert set(report.reasons) == expected
    reasons = report.reasons.get("T3", ())
    assert len(reasons) == len(t3_keys)
    assert {reason.key for reason in reasons} == t3_keys


@pytest.mark.parametrize("text, keys", [
    ("warranty 12 months; Refund 14 days", ("warranty", "refund")),
    ("warranty 12 months", ("warranty",)),
])
def test_real_r1_passage_keeps_both_observations_after_reorder_or_removal(r1, text, keys):
    trace = observe(r1, "Q1")
    assert trace.result.citation == trace.ranking[0].evidence
    comparison = compare_sections(r1, replace(r1, text=text), KEYS, keys)
    report = select_by_lineage({"Q1"}, [trace], comparison)

    assert report.selected == {"Q1"}
    reasons = report.reasons["Q1"]
    assert {reason.kind for reason in reasons} == {"RETRIEVED", "CITED"}
    for reason in reasons:
        assert (reason.query_id, reason.run_id, reason.snapshot_id) == (
            "Q1", trace.run_id, trace.snapshot_id,
        )
        assert reason.key == "refund"
        assert reason.evidence == trace.result.citation


def test_same_position_in_another_document_or_revision_cannot_match(r1):
    edited = replace(r1, text="Refund 14 days; warranty 12 months")
    other = replace(r1, doc_id="other-policy")
    comparison = compare_sections(r1, edited, KEYS, KEYS)
    traces = [observe(other, "other"), observe(edited, "new"), observe(r1, "outside")]
    report = select_by_lineage({"other", "new"}, traces, comparison)
    assert report.selected == set()
    assert report.deferred == {"other": "NOT_RUN", "new": "NOT_RUN"}


def test_missing_skipped_and_empty_rankings_are_distinct(r1):
    skipped = observe(r1, "Q5", purchase=None)
    empty = observe(replace(r1, text=" ; "), "empty")
    assert skipped.ranking is None and empty.ranking == ()
    comparison = compare_sections(r1, r1, KEYS, KEYS)
    eligible = {"missing", "Q5", "empty"}
    report = select_by_lineage(eligible, [skipped, empty], comparison)
    assert report.gaps == {"missing": "MISSING_TRACE", "Q5": "RANKING_SKIPPED"}
    assert report.deferred == dict.fromkeys(eligible, "NOT_RUN")


def test_unknown_mapping_is_visible(r1):
    comparison = compare_sections(r1, replace(r1, text="Refund 14 days"), None, ("refund",))
    report = select_by_lineage({"Q1"}, [observe(r1, "Q1")], comparison)
    assert report.gaps == {"Q1": "UNKNOWN_MAPPING"}
    assert report.selected == set()


def test_zero_score_ranking_counts_even_without_a_citation(r1):
    trace = observe(r1, "Q8", "delivery fee?", "2026-11-11")
    assert [item.score for item in trace.ranking] == [0, 0]
    assert trace.result.citation is None
    edited = replace(r1, text="Refund 14 days; warranty 12 months")
    comparison = compare_sections(r1, edited, KEYS, KEYS)
    report = select_by_lineage({"Q8"}, [trace], comparison)
    assert report.selected == {"Q8"}
    reason, = report.reasons["Q8"]
    assert (reason.key, reason.kind) == ("refund", "RETRIEVED")

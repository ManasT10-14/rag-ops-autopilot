"""D18 candidate discovery and reproducible rerun limits."""

from dataclasses import replace

import pytest

from ragops.hybrid import match_changed_text, select_with_budget
from ragops.lineage import select_by_lineage
from ragops.models import DocumentRevision
from ragops.sections import compare_sections
from ragops.snapshots import freeze_snapshot
from ragops.traces import trace_query


def make_lab(t4="gift cards"):
    r1 = DocumentRevision(
        doc_id="refund-policy", text="Refund 30 days; warranty 12 months",
        valid_from="2026-01-01", valid_to=None, observed_at="2026-01-01",
        scope="global", source_id="novacart-policy", owner="NovaCart",
        authority="official-policy", authorized=True,
    )
    r2 = replace(
        r1, text="Refund 14 days; warranty 12 months", observed_at="2026-11-01",
        valid_from="2026-11-10", supersedes=(r1.revision_id,),
    )
    g1 = replace(
        r2, doc_id="gift-card-policy", source_id="novacart-gift-cards",
        text="Unused gift-card refund 7 days", supersedes=(),
    )
    keys = ("refund", "warranty")
    comparison = compare_sections(r1, r2, keys, keys)
    questions = {
        "T1": "refund window", "T2": "warranty duration",
        "T3": "refund and warranty", "T4": t4,
    }
    snapshot = freeze_snapshot({r1.doc_id: (r1,)})
    traces = []
    # Reproduce D17's teaching rankings, including T4's completed empty search.
    for query_id, indexes in {"T1": (0,), "T2": (1,), "T3": (0, 1), "T4": ()}.items():
        trace = trace_query(
            query_id, questions[query_id], snapshot, "2026-11-09", "2026-11-12", "global",
        )
        passages = {item.evidence.passage_index: item for item in trace.ranking}
        ranking = tuple(passages[index] for index in indexes)
        result = replace(trace.result, candidates=ranking, citation=None)
        traces.append(replace(trace, ranking=ranking, result=result))

    return questions, traces, comparison, g1


@pytest.fixture
def lab():
    return make_lab()


def test_new_gift_policy_proposes_t4_before_the_audit(lab):
    questions, traces, comparison, g1 = lab
    lineage = select_by_lineage(questions, traces, comparison)
    assert lineage.selected == {"T1", "T3"}
    assert lineage.gaps == {}

    matches = match_changed_text(questions, comparison, [g1])
    candidates = lineage.selected | matches.keys()
    assert "T4" in candidates, (
        f"T4 shares 'gift' with {g1.doc_id} and must qualify before any audit draw"
    )
    assert "T4" not in match_changed_text(questions, comparison)
    match, = matches["T4"]
    assert (match.doc_id, match.revision_id) == (g1.doc_id, g1.revision_id)
    assert match.words == ("gift",)
    assert match.score == 1
    assert "T2" not in matches
    for query_id in ("T1", "T3"):
        assert {reason.revision_id for reason in matches[query_id]} == {
            comparison.new_revision_id, g1.revision_id,
        }


def test_equal_budget_and_reproducible_audit(lab):
    questions, traces, comparison, g1 = lab
    policy = dict(required={"T1": 10}, budget=3, seed=42)
    reports = select_with_budget(questions, traces, comparison, questions, [g1], **policy)
    shuffled = select_with_budget(
        reversed(questions), reversed(traces), comparison, dict(reversed(questions.items())),
        [g1], **policy,
    )
    assert reports == shuffled
    assert reports["lineage"].candidates == {"T1", "T3"}
    assert reports["lexical"].candidates == reports["hybrid"].candidates == {"T1", "T3", "T4"}
    assert reports["hybrid"].observed == reports["lineage"].observed
    assert reports["hybrid"].matches == reports["lexical"].matches
    for report in reports.values():
        assert report.eligible == set(questions)
        assert report.selected == ("T1", "T3", "T2")
        assert report.ranked == ("T3",)
        assert report.audit == ("T2",)
        assert report.deferred == {"T4": "NOT_RUN"}
        assert report.unused_slots == 0
        assert report.missed_required == set()
        assert (report.budget, report.seed) == (3, 42)


def test_stronger_wording_uses_best_passage_and_keeps_one_slot():
    questions, traces, comparison, g1 = make_lab("gift-card refund refund")
    reports = select_with_budget(
        questions, traces + traces, comparison, questions, [g1, g1],
        required={"T1": 10}, budget=3, seed=42,
    )
    report = reports["hybrid"]
    assert {m.doc_id: m.score for m in report.matches["T4"]} == {
        "gift-card-policy": 3, "refund-policy": 1,
    }
    assert len(report.matches["T4"]) == 2
    assert len(report.observed["T3"]) == 1
    assert report.ranked == ("T4",)
    assert report.selected == ("T1", "T4", "T2")
    assert report.deferred == {"T3": "NOT_RUN"}


def test_added_clause_and_citation_remain_distinct(lab):
    questions, traces, _, g1 = lab
    old = replace(g1, doc_id="refund-policy", text="Refund 30 days")
    new = replace(old, text="Refund 14 days; warranty 12 months")
    comparison = compare_sections(old, new, ("refund",), ("refund", "warranty"))
    snapshot = freeze_snapshot({old.doc_id: (old,)})
    trace = trace_query("T1", questions["T1"], snapshot, "2026-11-11", "2026-11-12", "global")
    report = select_with_budget(
        questions, [trace], comparison, questions, required={}, budget=3, seed=42,
    )["hybrid"]
    assert {r.kind for r in report.observed["T1"]} == {"RETRIEVED", "CITED"}
    assert report.matches["T2"][0].words == ("warranty",)
    assert report.matches["T2"][0].passage_index == 1
    assert report.selected.count("T1") == 1


def test_overlap_can_flag_a_distraction_and_miss_a_paraphrase(lab):
    _, _, comparison, g1 = lab
    matches = match_changed_text(
        {"shipping": "How many days until delivery?", "voucher": "Can I return an unspent voucher?"},
        comparison, [g1],
    )
    assert {m.words for m in matches["shipping"]} == {("days",)}
    assert "voucher" not in matches


def test_missing_inputs_preserve_the_other_signal(lab):
    questions, traces, comparison, g1 = lab
    reports = select_with_budget(
        questions, traces[:-1], comparison, {"T4": "gift cards"}, [g1],
        required={}, budget=3, seed=42,
    )
    hybrid = reports["hybrid"]
    assert hybrid.gaps == {"T4": "MISSING_TRACE"}
    assert hybrid.missing_text == {"T1", "T2", "T3"}
    assert hybrid.candidates == {"T1", "T3", "T4"}


def test_no_change_leaves_only_the_audit(lab):
    questions, traces, comparison, _ = lab
    sections = tuple(replace(s, status="UNCHANGED", new=s.old) for s in comparison.sections)
    unchanged = replace(comparison, sections=sections, new_revision_id=comparison.old_revision_id)
    reports = select_with_budget(
        questions, traces, unchanged, questions, required={}, budget=3, seed=42,
    )
    for report in reports.values():
        assert report.candidates == set()
        assert report.selected == report.audit == ("T1",)
        assert report.unused_slots == 2
        assert report.deferred == {"T2": "NOT_RUN", "T3": "NOT_RUN", "T4": "NOT_RUN"}


def test_required_checks_displace_audit_and_reveal_omissions(lab):
    questions, traces, comparison, g1 = lab
    reports = select_with_budget(
        questions, traces, comparison, questions, [g1],
        required=dict.fromkeys(questions, 10), budget=3, seed=42,
    )
    for report in reports.values():
        assert report.selected == ("T1", "T2", "T3")
        assert report.audit == ()
        assert report.deferred == {"T4": "NOT_RUN"}
        assert report.missed_required == {"T4"}
        assert report.insufficient_coverage


def test_required_q7_is_independent_of_the_toy_universe(lab):
    questions, traces, comparison, g1 = lab
    report = select_with_budget(
        questions, traces, comparison, questions, [g1],
        required={"T4": 1, "T3": 5, "Q7": 10}, budget=2, seed=42,
    )["hybrid"]
    assert report.selected == ("T3", "T4")
    assert report.missed_required == {"Q7"}
    assert report.insufficient_coverage


def test_budget_boundaries(lab):
    questions, traces, comparison, g1 = lab
    with pytest.raises(ValueError, match="Budget"):
        select_with_budget(questions, traces, comparison, questions, required={}, budget=-1, seed=42)
    report = select_with_budget(
        questions, traces, comparison, questions, [g1], required={"T1": 1}, budget=0, seed=42,
    )["hybrid"]
    assert report.selected == ()
    assert report.deferred == dict.fromkeys(questions, "NOT_RUN")
    assert report.missed_required == {"T1"}

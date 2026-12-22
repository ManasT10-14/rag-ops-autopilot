from contextlib import closing
from dataclasses import FrozenInstanceError, replace

import pytest

from ragops.comparison import (
    RunManifest, compare_runs, evaluate_observation, replay_run, summarize_comparisons,
)
from ragops.evaluator import EvaluationCase, summarize_results
from ragops.models import DocumentRevision
from ragops.registry import RevisionRegistry
from ragops.retrieval import AnswerResult, Evidence, answer_query
from ragops.snapshots import freeze_snapshot
from ragops.sqlite_registry import SQLiteRevisionRegistry


PROVENANCE = "Shared NovaCart fixture and D13 owner-reviewed predictions"


@pytest.fixture
def revisions():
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
    f1 = replace(
        r2, text="Refund 10 days", valid_from="2027-01-01", observed_at="2026-11-20",
        supersedes=(r2.revision_id,),
    )
    g1 = replace(r2, doc_id="gift-card-policy", text="Unused gift-card refund 7 days", supersedes=())
    return r1, r2, f1, g1


@pytest.fixture
def snapshots(revisions):
    r1, r2, f1, _ = revisions
    registry = RevisionRegistry()
    frozen = {}
    for name, revision in (("K0", r1), ("K1", r2), ("K2", f1)):
        registry.register(revision)
        frozen[name] = freeze_snapshot({r1.doc_id: registry.history(r1.doc_id)})
    return frozen


def cite(revision, passage, index=0):
    return Evidence(revision.doc_id, revision.revision_id, revision.source_id, index, passage)


def reviewed_case(case_id, version, query, purchase, cutoff, answer, citation=None, status="ANSWERED"):
    return EvaluationCase(
        case_id=case_id, dataset_version=f"novacart-{version.lower()}-v1",
        label_provenance=PROVENANCE, query=query, purchase_date=purchase, known_at=cutoff,
        scope="global", expected_status=status, expected_answer=answer, expected_citation=citation,
    )


@pytest.fixture
def paired_cases(revisions):
    r1, r2, _, _ = revisions
    # Expected clauses, applicability and evidence are the owner's predictions.
    # These labels are established before the reference executes.
    return {
        "refund": (
            reviewed_case("Q3", "K0", "refund window", "2026-11-11", "2026-10-31",
                          "Refund 30 days", cite(r1, "Refund 30 days")),
            reviewed_case("Q4", "K1", "refund window", "2026-11-11", "2026-11-12",
                          "Refund 14 days", cite(r2, "Refund 14 days")),
        ),
        "historical": (
            reviewed_case("Q1-K0", "K0", "refund window", "2026-11-09", "2026-10-31",
                          "Refund 30 days", cite(r1, "Refund 30 days")),
            reviewed_case("Q1-K1", "K1", "refund window", "2026-11-09", "2026-11-12",
                          "Refund 30 days", cite(r1, "Refund 30 days")),
        ),
        "warranty": (
            reviewed_case("Q6-K0", "K0", "warranty duration", "2026-11-11", "2026-10-31",
                          "warranty 12 months", cite(r1, "warranty 12 months", 1)),
            reviewed_case("Q6-K1", "K1", "warranty duration", "2026-11-11", "2026-11-12",
                          "warranty 12 months", cite(r2, "warranty 12 months", 1)),
        ),
        "future": (
            reviewed_case("Q9-K1", "K1", "refund window", "2026-12-01", "2026-11-25",
                          "Refund 14 days", cite(r2, "Refund 14 days")),
            reviewed_case("Q9-K2", "K2", "refund window", "2026-12-01", "2026-11-25",
                          "Refund 14 days", cite(r2, "Refund 14 days")),
        ),
    }


def run(snapshot, case):
    return replay_run(snapshot, RunManifest(snapshot.snapshot_id, case))


def test_snapshot_copies_members_and_is_immutable(revisions):
    r1, r2, _, _ = revisions
    live = {r1.doc_id: [r1]}
    snapshot = freeze_snapshot(live)
    original_id = snapshot.snapshot_id

    live[r1.doc_id].append(r2)
    live["new-document"] = []
    exposed = snapshot.to_histories()
    exposed[r1.doc_id] = (r2,)

    assert snapshot.to_histories() == {r1.doc_id: (r1,)}
    assert snapshot.snapshot_id == original_id
    with pytest.raises(FrozenInstanceError):
        snapshot.snapshot_id = "changed"
    with pytest.raises(TypeError):
        snapshot.histories[0][1][0] = r2


def test_frozen_snapshot_preserves_members_and_order(snapshots, revisions):
    r1, r2, f1, _ = revisions
    for name, expected in (("K0", (r1,)), ("K1", (r1, r2)), ("K2", (r1, r2, f1))):
        assert snapshots[name].to_histories() == {r1.doc_id: expected}
    assert len({snapshot.snapshot_id for snapshot in snapshots.values()}) == 3
    assert freeze_snapshot({r1.doc_id: (r2, r1)}).snapshot_id != snapshots["K1"].snapshot_id


def test_snapshot_identity_is_stable_across_mapping_order(revisions):
    r1, r2, _, g1 = revisions
    a = freeze_snapshot({r1.doc_id: (r1, r2), g1.doc_id: (g1,)})
    b = freeze_snapshot({g1.doc_id: (g1,), r1.doc_id: (r1, r2)})
    assert a == b
    assert len(a.snapshot_id) == 64
    assert int(a.snapshot_id, 16) >= 0


def test_snapshot_identity_includes_first_observation(revisions):
    r1, _, _, _ = revisions
    later = replace(r1, observed_at="2026-10-01")
    assert later.revision_id == r1.revision_id
    original = freeze_snapshot({r1.doc_id: (r1,)})
    alternative = freeze_snapshot({r1.doc_id: (later,)})
    assert original.snapshot_id != alternative.snapshot_id
    assert original.to_histories()[r1.doc_id][0].observed_at == "2026-01-01"


def test_snapshot_rejects_wrong_document_and_duplicate_revision(revisions):
    r1, _, _, _ = revisions
    with pytest.raises(ValueError, match="document"):
        freeze_snapshot({"another-document": (r1,)})
    with pytest.raises(ValueError, match="revision"):
        freeze_snapshot({r1.doc_id: (r1, r1)})


def test_snapshots_can_replay_after_sqlite_registry_reopen(tmp_path, revisions, paired_cases):
    r1, r2, _, _ = revisions
    path = tmp_path / "pilot.sqlite3"
    with closing(SQLiteRevisionRegistry(path)) as registry:
        registry.register(r1)
        before = freeze_snapshot({r1.doc_id: registry.history(r1.doc_id)})
    with closing(SQLiteRevisionRegistry(path)) as registry:
        registry.register(replace(r1, observed_at="2026-11-12"))
        registry.register(r2)
        after = freeze_snapshot({r1.doc_id: registry.history(r1.doc_id)})
        rebuilt = freeze_snapshot({r1.doc_id: (registry.get(r1.revision_id),)})

    assert before == rebuilt
    assert before.snapshot_id != after.snapshot_id
    assert before.to_histories()[r1.doc_id][0].observed_at == "2026-01-01"
    case0, case1 = paired_cases["refund"]
    assert run(before, case0) == run(rebuilt, case0)
    assert run(before, case0).evaluation.status == run(after, case1).evaluation.status == "PASS"


def test_manifest_pins_case_gold_and_implementation_versions(snapshots, paired_cases):
    case0, case1 = paired_cases["refund"]
    old = RunManifest(snapshots["K0"].snapshot_id, case0)
    new = RunManifest(snapshots["K1"].snapshot_id, case1)
    assert old == RunManifest(snapshots["K0"].snapshot_id, case0)
    assert len(old.gold_id) == len(old.manifest_id) == 64
    assert old.gold_id != new.gold_id and old.manifest_id != new.manifest_id
    assert old.reference_version and old.evaluator_version
    assert old.reference_version == new.reference_version
    assert old.evaluator_version == new.evaluator_version
    assert old.case.expected_answer == "Refund 30 days"
    with pytest.raises(FrozenInstanceError):
        old.case = case1
    with pytest.raises(FrozenInstanceError):
        old.case.expected_answer = "Refund 14 days"


@pytest.mark.parametrize("changes", [
    {"purchase_date": "2026-11-09"}, {"known_at": "2026-11-01"},
    {"scope": "India"}, {"query": "warranty duration"}, {"case_id": "other-case"},
    {"dataset_version": "revised-dataset"}, {"label_provenance": "different review"},
    {"expected_answer": "Refund 21 days"}, {"expected_citation": None},
])
def test_manifest_identity_changes_with_case_or_gold_content(changes, snapshots, paired_cases):
    # Identity controls only; the original reviewed case stays intact.
    case = paired_cases["refund"][0]
    manifest = RunManifest(snapshots["K0"].snapshot_id, case)
    changed = replace(manifest, case=replace(case, **changes))
    assert changed.gold_id != manifest.gold_id
    assert changed.manifest_id != manifest.manifest_id


def test_snapshot_and_implementation_versions_affect_manifest_identity(snapshots, paired_cases):
    case = paired_cases["refund"][0]
    manifest = RunManifest(snapshots["K0"].snapshot_id, case)
    for changes in (
        {"snapshot_id": snapshots["K1"].snapshot_id},
        {"reference_version": "different-reference"}, {"evaluator_version": "different-evaluator"},
    ):
        changed = replace(manifest, **changes)
        assert changed.gold_id == manifest.gold_id
        assert changed.manifest_id != manifest.manifest_id


@pytest.mark.parametrize("name, left, right, outcome", [
    ("refund", "K0", "K1", "LEGITIMATE_CHANGE"),
    ("historical", "K0", "K1", "UNCHANGED_PASS"),
    ("warranty", "K0", "K1", "UNCHANGED_PASS"),
    ("future", "K1", "K2", "UNCHANGED_PASS"),
])
def test_actual_before_after_pairs(name, left, right, outcome, snapshots, paired_cases):
    before_case, after_case = paired_cases[name]
    before = run(snapshots[left], before_case)
    after = run(snapshots[right], after_case)
    for observed, case in ((before, before_case), (after, after_case)):
        assert observed.actual.answer == case.expected_answer
        assert observed.actual.citation == case.expected_citation
        assert observed.evaluation.status == "PASS"
    comparison = compare_runs(before, after)
    assert comparison.status == outcome
    assert comparison.before == before and comparison.after == after
    assert comparison.reason


def test_expected_newly_answerable_status_can_be_legitimate(revisions, snapshots):
    _, _, _, g1 = revisions
    old_case = reviewed_case("Q7-old", "K0", "gift-card refund", "2026-11-11", "2026-10-31",
                             None, status="ABSTAIN")
    new_case = reviewed_case("Q7-new", "K1", "gift-card refund", "2026-11-11", "2026-11-12",
                             "Unused gift-card refund 7 days", cite(g1, "Unused gift-card refund 7 days"))
    updated = freeze_snapshot({**snapshots["K1"].to_histories(), g1.doc_id: (g1,)})
    before = run(snapshots["K0"], old_case)
    after = run(updated, new_case)
    assert before.actual.status == "ABSTAIN" and after.actual.status == "ANSWERED"
    assert before.evaluation.status == after.evaluation.status == "PASS"
    assert compare_runs(before, after).status == "LEGITIMATE_CHANGE"


def test_formatting_only_gold_change_is_unchanged(snapshots, paired_cases):
    case = paired_cases["historical"][0]
    equivalent = replace(case, expected_answer="  REFUND   30 days. ")
    before = run(snapshots["K0"], case)
    after = run(snapshots["K0"], equivalent)
    assert before.evaluation.status == after.evaluation.status == "PASS"
    assert compare_runs(before, after).status == "UNCHANGED_PASS"


def test_harmful_stale_answer_under_same_after_manifest(snapshots, paired_cases):
    case0, case1 = paired_cases["refund"]
    before = run(snapshots["K0"], case0)
    healthy = run(snapshots["K1"], case1)
    stale = evaluate_observation(snapshots["K1"], healthy.manifest, before.actual)
    assert stale.manifest == healthy.manifest
    assert stale.evaluation.fact.status == stale.evaluation.citation.status == "FAIL"
    assert stale.evaluation.status == "FAIL"
    assert compare_runs(before, stale).status == "HARMFUL_REGRESSION"
    assert replay_run(snapshots["K1"], healthy.manifest) == healthy
    assert replay_run(snapshots["K0"], before.manifest) == before


def test_correct_fact_with_stale_citation_is_also_harmful(snapshots, paired_cases):
    case0, case1 = paired_cases["refund"]
    before = run(snapshots["K0"], case0)
    after_manifest = RunManifest(snapshots["K1"].snapshot_id, case1)
    stale = AnswerResult("ANSWERED", "Refund 14 days", "Controlled observation", before.actual.citation)
    after = evaluate_observation(snapshots["K1"], after_manifest, stale)
    assert (after.evaluation.fact.status, after.evaluation.citation.status) == ("PASS", "FAIL")
    assert compare_runs(before, after).status == "HARMFUL_REGRESSION"


def test_replay_and_control_reject_wrong_pinned_snapshot(snapshots, paired_cases):
    case = paired_cases["refund"][0]
    manifest = RunManifest(snapshots["K0"].snapshot_id, case)
    with pytest.raises(ValueError, match="snapshot"):
        replay_run(snapshots["K1"], manifest)
    with pytest.raises(ValueError, match="snapshot"):
        evaluate_observation(snapshots["K1"], manifest, None, skipped=True)


@pytest.mark.parametrize("field", ["reference_version", "evaluator_version"])
def test_replay_rejects_incompatible_implementation_version(field, snapshots, paired_cases):
    manifest = RunManifest(snapshots["K0"].snapshot_id, paired_cases["refund"][0])
    incompatible = replace(manifest, **{field: "unsupported-version"})
    with pytest.raises(ValueError, match="version"):
        replay_run(snapshots["K0"], incompatible)


def test_replay_only_passes_query_context_to_runtime(monkeypatch, snapshots, paired_cases):
    snapshot = snapshots["K0"]
    case = paired_cases["refund"][0]
    calls = []

    def observe(query, histories, purchase_date, known_at, scope):
        calls.append((query, histories, purchase_date, known_at, scope))
        return answer_query(query, histories, purchase_date, known_at, scope)

    monkeypatch.setattr("ragops.comparison.answer_query", observe)
    assert run(snapshot, case).evaluation.status == "PASS"
    assert calls == [(case.query, snapshot.to_histories(), case.purchase_date, case.known_at, case.scope)]


def test_actual_execution_failure_is_infra_error(monkeypatch, snapshots, paired_cases):
    def unavailable(*args):
        raise RuntimeError("fixture runtime unavailable")

    monkeypatch.setattr("ragops.comparison.answer_query", unavailable)
    result = run(snapshots["K0"], paired_cases["refund"][0])
    assert result.actual is None and result.evaluation.status == "INFRA_ERROR"
    assert "fixture runtime unavailable" in result.evaluation.reason


@pytest.mark.parametrize("other_pair", ["historical", "warranty"])
def test_incompatible_query_context_cannot_establish_comparison(other_pair, snapshots, paired_cases):
    before = run(snapshots["K0"], paired_cases["refund"][0])
    after = run(snapshots["K1"], paired_cases[other_pair][1])
    result = compare_runs(before, after)
    assert result.status == "INCONCLUSIVE"
    assert "context" in result.reason.lower()


def test_mismatched_evaluation_identity_is_inconclusive(snapshots, paired_cases):
    case0, case1 = paired_cases["refund"]
    before = run(snapshots["K0"], case0)
    after = run(snapshots["K1"], case1)
    mismatched = replace(after, evaluation=before.evaluation)
    result = compare_runs(before, mismatched)
    assert result.status == "INCONCLUSIVE"
    assert "identity" in result.reason.lower()


def test_comparison_requires_matching_implementation_versions(snapshots, paired_cases):
    case0, case1 = paired_cases["refund"]
    before = run(snapshots["K0"], case0)
    after = run(snapshots["K1"], case1)
    other_version = replace(after, manifest=replace(after.manifest, evaluator_version="other-version"))
    result = compare_runs(before, other_version)
    assert result.status == "INCONCLUSIVE"
    assert "version" in result.reason.lower()


def test_failed_baseline_cannot_establish_healthy_comparison(snapshots, paired_cases):
    case0, case1 = paired_cases["refund"]
    manifest = RunManifest(snapshots["K0"].snapshot_id, case0)
    wrong = AnswerResult("ANSWERED", "Refund 99 days", "Control", case0.expected_citation)
    before = evaluate_observation(snapshots["K0"], manifest, wrong)
    after = run(snapshots["K1"], case1)
    assert before.evaluation.status == "FAIL" and after.evaluation.status == "PASS"
    result = compare_runs(before, after)
    assert result.status == "INCONCLUSIVE"
    assert "baseline" in result.reason.lower()


@pytest.mark.parametrize("status, options", [
    ("UNKNOWN", {}), ("INFRA_ERROR", {"execution_error": "Controlled failure"}),
    ("NOT_RUN", {"skipped": True}),
])
def test_unverified_baseline_cannot_establish_healthy_comparison(status, options, snapshots, paired_cases):
    case0, case1 = paired_cases["refund"]
    manifest = RunManifest(snapshots["K0"].snapshot_id, case0)
    before = evaluate_observation(snapshots["K0"], manifest, None, **options)
    after = run(snapshots["K1"], case1)
    assert before.evaluation.status == status
    result = compare_runs(before, after)
    assert result.status == "INCONCLUSIVE"
    assert "baseline" in result.reason.lower() and status in result.reason


@pytest.mark.parametrize("status", ["UNKNOWN", "INFRA_ERROR", "NOT_RUN"])
def test_uncertain_after_outcome_cannot_pass_comparison(status, snapshots, paired_cases):
    case0, case1 = paired_cases["refund"]
    before = run(snapshots["K0"], case0)
    manifest = RunManifest(snapshots["K1"].snapshot_id, case1)
    if status == "UNKNOWN":
        after = replay_run(snapshots["K1"], replace(manifest, case=replace(case1, expected_citation=None)))
    elif status == "INFRA_ERROR":
        after = evaluate_observation(snapshots["K1"], manifest, None, execution_error="Controlled failure")
    else:
        after = evaluate_observation(snapshots["K1"], manifest, None, skipped=True)
    assert after.evaluation.status == status
    result = compare_runs(before, after)
    assert result.status == "INCONCLUSIVE" and status in result.reason
    assert result.after.evaluation == after.evaluation


def test_comparison_counts_include_inconclusive_outcomes(snapshots, paired_cases):
    case0, case1 = paired_cases["refund"]
    before = run(snapshots["K0"], case0)
    after = run(snapshots["K1"], case1)
    old_warranty, new_warranty = paired_cases["warranty"]
    stable0 = run(snapshots["K0"], old_warranty)
    stable1 = run(snapshots["K1"], new_warranty)
    stale = evaluate_observation(snapshots["K1"], after.manifest, before.actual)
    skipped = evaluate_observation(snapshots["K1"], after.manifest, None, skipped=True)
    comparisons = (
        compare_runs(before, after), compare_runs(stable0, stable1),
        compare_runs(before, stale), compare_runs(before, skipped),
    )
    assert summarize_comparisons(comparisons) == {
        "LEGITIMATE_CHANGE": 1, "UNCHANGED_PASS": 1, "HARMFUL_REGRESSION": 1,
        "INCONCLUSIVE": 1, "total": 4, "conclusive": 3,
    }
    assert summarize_results(result.evaluation for result in (before, after, stale, skipped)) == {
        "PASS": 2, "FAIL": 1, "UNKNOWN": 0, "INFRA_ERROR": 0, "NOT_RUN": 1,
        "total": 4, "verified": 3,
    }
    assert summarize_comparisons(()) == {
        "LEGITIMATE_CHANGE": 0, "UNCHANGED_PASS": 0, "HARMFUL_REGRESSION": 0,
        "INCONCLUSIVE": 0, "total": 0, "conclusive": 0,
    }

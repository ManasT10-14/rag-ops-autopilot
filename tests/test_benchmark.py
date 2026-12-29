"""D19 comparison of exhaustive and selective NovaCart checks."""

import json
from dataclasses import replace

import pytest

from ragops import comparison
from ragops.benchmark import make_benchmark, run_benchmark
from ragops.retrieval import AnswerResult


def test_hybrid_reports_missed_regression_even_when_selected_checks_pass():
    lab = make_benchmark(budget=1, seed=42)
    subset = tuple(pair for pair in lab.pairs if pair[0].case.case_id in {"Q2", "Q7"})
    result = run_benchmark(replace(lab, pairs=subset), stale_q2=True)
    report = result["methods"]["hybrid"]
    assert list(report["selected"]) == ["Q7"]
    assert report["deferred"] == {"Q2": "NOT_RUN"}
    assert result["reference"]["outcomes"]["Q2"]["status"] == "HARMFUL_REGRESSION"
    assert report["outcomes"]["Q7"]["status"] == "LEGITIMATE_CHANGE"
    assert report["missed_harmful"] == ["Q2"]
    assert report["recall"] == 0
    assert report["work_saved"] == 0.5
    assert report["decision"] == "REJECT"


def test_healthy_replay_counts_single_audit_and_only_selected_pairs(monkeypatch):
    lab = make_benchmark()
    calls = []
    replay = comparison.answer_query

    def observe(query, histories, purchase, cutoff, scope):
        calls.append((query, purchase, cutoff, scope))
        return replay(query, histories, purchase, cutoff, scope)

    monkeypatch.setattr(comparison, "answer_query", observe)
    result = run_benchmark(lab)
    reference = result["reference"]
    assert reference["harmful"] == []
    assert reference["count"] == 5
    assert reference["outcomes"]["Q2"]["status"] == "LEGITIMATE_CHANGE"
    assert reference["outcomes"]["Q1"]["status"] == "UNCHANGED_PASS"
    assert set(result["methods"]) == {"random", "lineage", "lexical", "hybrid"}
    expected = list(result["eligible"])
    for method in result["methods"].values():
        assert method["selected"] == ("Q7",) + method["ranked"] + method["audit"]
        assert len(method["audit"]) == 1
        assert method["count"] == len(set(method["selected"])) == 3
        assert method["executed"] == list(method["selected"])
        assert set(method["deferred"]) == set(result["eligible"]) - set(method["executed"])
        assert set(method["deferred"].values()) == {"NOT_RUN"}
        assert method["detected"] == method["missed_harmful"] == []
        assert method["recall"] == "N/A"
        assert method["work_saved"] == 0.4
        assert method["decision"] == "CHECKS_PASS"
        expected.extend(method["selected"])

    contexts = {
        old.case.case_id: [(m.case.query, m.case.purchase_date, m.case.known_at, m.case.scope)
                           for m in (old, new)]
        for old, new in lab.pairs
    }
    assert calls == [context for qid in expected for context in contexts[qid]]


@pytest.mark.parametrize("seed", [1, 42])
def test_seeded_control_repeats_and_selection_does_not_see_results(seed):
    lab = make_benchmark(seed=seed)
    healthy = run_benchmark(lab)
    control = run_benchmark(lab, stale_q2=True)
    assert json.dumps(control, sort_keys=True) == json.dumps(
        run_benchmark(make_benchmark(seed=seed), stale_q2=True), sort_keys=True,
    )
    assert control["reference"]["harmful"] == ["Q2"]
    if seed == 42:
        assert control["methods"]["hybrid"]["missed_harmful"] == ["Q2"]
        assert control["methods"]["random"]["detected"] == ["Q2"]
    for name, method in control["methods"].items():
        assert method["selected"] == healthy["methods"][name]["selected"]
        assert method["decision"] == "REJECT"
        if "Q2" in method["selected"]:
            assert method["detected"] == ["Q2"]
            assert method["recall"] == 1
        else:
            assert method["missed_harmful"] == ["Q2"]
            assert method["recall"] == 0


def test_no_slots_keeps_mandatory_check_missing_even_with_healthy_reference():
    result = run_benchmark(make_benchmark(budget=0))
    for method in result["methods"].values():
        assert method["missed_required"] == ["Q7"]
        assert method["deferred"]["Q7"] == "NOT_RUN"
        assert method["executed"] == []
        assert method["decision"] == "HOLD"


def test_failed_mandatory_reference_overrides_missing_selective_result(monkeypatch):
    replay = comparison.answer_query

    def stale_gift(query, histories, purchase, cutoff, scope):
        if query == "gift-card refund" and "gift-card-policy" in histories:
            return AnswerResult("ABSTAIN", None, "Reviewed missing gift-card answer")
        return replay(query, histories, purchase, cutoff, scope)

    monkeypatch.setattr(comparison, "answer_query", stale_gift)
    for budget in (0, 1):
        result = run_benchmark(make_benchmark(budget=budget))
        assert result["reference"]["harmful"] == ["Q7"]
        for method in result["methods"].values():
            assert method["decision"] == "REJECT"
            assert method["detected"] == (["Q7"] if budget else [])


def test_empty_universe_has_no_denominators():
    result = run_benchmark(replace(make_benchmark(), pairs=()))
    for method in result["methods"].values():
        assert method["work_saved"] == method["recall"] == "N/A"
        assert method["unused_slots"] == 3
        assert method["decision"] == "HOLD"


def test_incomplete_attempt_is_visible_and_cannot_pass(monkeypatch):
    def unavailable(*args):
        raise RuntimeError("Synthetic outage")

    monkeypatch.setattr(comparison, "answer_query", unavailable)
    result = run_benchmark(make_benchmark())
    for method in result["methods"].values():
        assert method["count"] == 0
        assert method["incomplete"]["Q7"]["after"] == "INFRA_ERROR"
        assert method["outcomes"]["Q7"]["status"] == "INCONCLUSIVE"
        assert method["decision"] == "HOLD"
        assert method["work_saved"] == "N/A"


def test_mismatched_ids_rejected_before_running():
    lab = make_benchmark()
    with pytest.raises(ValueError, match="matching question IDs"):
        run_benchmark(replace(lab, pairs=((lab.pairs[0][0], lab.pairs[1][1]),)))


def test_selective_outage_does_not_get_credit_for_saving_work(monkeypatch):
    replay = comparison.answer_query
    attempts = 0

    def fail_after_reference(query, histories, purchase, cutoff, scope):
        nonlocal attempts
        if query == "gift-card refund" and "gift-card-policy" in histories:
            attempts += 1
            if attempts > 1:
                raise RuntimeError("Synthetic outage after reference")
        return replay(query, histories, purchase, cutoff, scope)

    monkeypatch.setattr(comparison, "answer_query", fail_after_reference)
    result = run_benchmark(make_benchmark())
    assert result["reference"]["count"] == 5
    for method in result["methods"].values():
        assert method["count"] == 2
        assert method["incomplete"]["Q7"]["after"] == "INFRA_ERROR"
        assert method["work_saved"] == "N/A"
        assert method["decision"] == "HOLD"

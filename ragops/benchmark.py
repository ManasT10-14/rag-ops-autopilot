"""D19: compare selective pair executions with an independent NovaCart reference."""

import argparse
import json
from collections import Counter
from dataclasses import asdict, dataclass, replace

from ragops.comparison import RunManifest, compare_runs, evaluate_observation, replay_run
from ragops.evaluator import EvaluationCase
from ragops.hybrid import BudgetReport, select_random, select_with_budget
from ragops.models import DocumentRevision
from ragops.retrieval import Evidence
from ragops.sections import SectionComparison, compare_sections
from ragops.snapshots import KnowledgeSnapshot, freeze_snapshot
from ragops.traces import trace_query
from ragops.versions import source_version


@dataclass(frozen=True)
class Benchmark:
    before: KnowledgeSnapshot
    after: KnowledgeSnapshot
    change: SectionComparison
    added: DocumentRevision
    pairs: tuple[tuple[RunManifest, RunManifest], ...]
    budget: int
    seed: int


def make_benchmark(*, budget=3, seed=1) -> Benchmark:
    """Pin the visible K0 to K1+G1 event and reviewed clauses before retrieval."""
    r1 = DocumentRevision(
        doc_id="refund-policy", text="Refund 30 days; warranty 12 months",
        valid_from="2026-01-01", valid_to=None, observed_at="2026-01-01",
        scope="global", source_id="novacart-policy", owner="NovaCart",
        authority="official-policy", authorized=True,
    )
    r2 = replace(r1, text="Refund 14 days; warranty 12 months", valid_from="2026-11-10",
                 observed_at="2026-11-01", supersedes=(r1.revision_id,))
    g1 = replace(r2, doc_id="gift-card-policy", source_id="novacart-gift-cards",
                 text="Unused gift-card refund 7 days", supersedes=())
    before = freeze_snapshot({r1.doc_id: (r1,)})
    after = freeze_snapshot({r1.doc_id: (r1, r2), g1.doc_id: (g1,)})

    def reviewed(qid, query, purchase, cutoff, revision=None, passage=None, index=0):
        citation = None
        if revision is not None:
            citation = Evidence(revision.doc_id, revision.revision_id, revision.source_id,
                                index, passage)
        return EvaluationCase(
            qid, "novacart-d19-v1", "Shared NovaCart policy examples and D13 pairs",
            query, purchase, cutoff, "global", "ANSWERED" if citation else "ABSTAIN",
            passage, citation,
        )

    def pair(qid, query, purchase, old, new):
        return (
            RunManifest(before.snapshot_id, reviewed(qid, query, purchase, "2026-10-31", *old)),
            RunManifest(after.snapshot_id, reviewed(qid, query, purchase, "2026-11-12", *new)),
        )

    historical = (r1, "Refund 30 days")
    pairs = (
        pair("Q1", "refund window", "2026-11-09", historical, historical),
        pair("Q2", "refund window", "2026-11-10", historical, (r2, "Refund 14 days")),
        pair("Q6", "warranty duration", "2026-11-11",
             (r1, "warranty 12 months", 1), (r2, "warranty 12 months", 1)),
        pair("Q7", "gift-card refund", "2026-11-11", (), (g1, "Unused gift-card refund 7 days")),
        pair("Q8", "delivery fee", "2026-11-11", (), ()),
    )
    keys = ("refund", "warranty")
    return Benchmark(before, after, compare_sections(r1, r2, keys, keys), g1, pairs, budget, seed)


def _selection(plan: BudgetReport):
    # Trace UUIDs identify invocations and change on replay. Keep stable evidence instead.
    return {
        "candidates": sorted(plan.candidates),
        "observed": {
            q: [{"kind": r.kind, "key": r.key, "revision": r.evidence.revision_id,
                 "passage": r.evidence.passage_index} for r in reasons]
            for q, reasons in plan.observed.items()
        },
        "matches": {q: [asdict(match) for match in matches] for q, matches in plan.matches.items()},
        "gaps": plan.gaps,
        "missing_text": sorted(plan.missing_text),
        "missed_required": sorted(plan.missed_required),
        "ranked": plan.ranked,
        "audit": plan.audit,
        "selected": plan.selected,
        "deferred": plan.deferred,
        "unused_slots": plan.unused_slots,
    }


def _execute(lab, pairs, ids, stale_q2):
    outcomes = {}
    for qid in ids:
        old, new = pairs[qid]
        baseline = replay_run(lab.before, old)
        if stale_q2 and qid == "Q2":
            # Isolated reviewed observation. Never change the index or the runtime.
            candidate = evaluate_observation(lab.after, new, baseline.actual)
        else:
            candidate = replay_run(lab.after, new)
        result = compare_runs(baseline, candidate)
        outcomes[qid] = {
            "status": result.status, "reason": result.reason,
            "before": baseline.evaluation.status, "after": candidate.evaluation.status,
        }
    return outcomes


def _summarize(outcomes):
    incomplete = {}
    executed = []
    harmful = []
    for qid, result in outcomes.items():
        if result["status"] == "HARMFUL_REGRESSION":
            harmful.append(qid)
        if result["before"] in ("PASS", "FAIL") and result["after"] in ("PASS", "FAIL"):
            executed.append(qid)
        else:
            incomplete[qid] = result
    return {
        "outcomes": outcomes, "executed": executed, "count": len(executed),
        "harmful": sorted(harmful), "incomplete": incomplete,
    }


def _decision(reference, method, required):
    for run in (reference, method):
        if run["harmful"] or any(row["after"] == "FAIL" for row in run["outcomes"].values()):
            return "REJECT"
    if not reference["outcomes"] or set(required).difference(method["executed"]):
        return "HOLD"
    if any(row["status"] == "INCONCLUSIVE" for run in (reference, method)
           for row in run["outcomes"].values()):
        return "HOLD"
    return "CHECKS_PASS"


def run_benchmark(lab: Benchmark, *, stale_q2=False):
    """Count one complete before/after pair as one unit of test work."""
    pairs = {}
    for old, new in lab.pairs:
        qid = old.case.case_id
        if qid != new.case.case_id or qid in pairs:
            raise ValueError("Expected unique matching question IDs")
        pairs[qid] = old, new

    required = {"Q7": 10}
    runner_version = source_version("benchmark.py", "hybrid.py", "lineage.py", "traces.py", "sections.py")
    questions = {qid: old.case.query for qid, (old, _) in pairs.items()}
    traces = []
    for old, _ in lab.pairs:
        case = old.case
        traces.append(trace_query(case.case_id, case.query, lab.before, case.purchase_date,
                                  case.known_at, case.scope))
    config = dict(required=required, budget=lab.budget, seed=lab.seed)
    plans = select_with_budget(
        questions.keys(), traces, lab.change, questions, (lab.added,), **config,
    )
    plans["random"] = select_random(questions.keys(), **config)
    reference = _summarize(_execute(lab, pairs, sorted(pairs), stale_q2))
    harmful = set(reference["harmful"])
    full = reference["count"]
    methods = {}
    for name, plan in plans.items():
        repeats = {q: count - 1 for q, count in Counter(plan.selected).items() if count > 1}
        if repeats or len(plan.selected) > lab.budget or not pairs.keys() >= set(plan.selected):
            raise ValueError("Invalid selection: duplicate, over budget or outside the universe")
        run = _summarize(_execute(lab, pairs, plan.selected, stale_q2))
        detected = harmful.intersection(run["harmful"])
        # Missing observations must never earn a method extra savings.
        comparable = full and not reference["incomplete"] and not run["incomplete"]
        methods[name] = {
            **_selection(plan), **run, "repeats": repeats,
            "detected": sorted(detected), "missed_harmful": sorted(harmful - detected),
            "recall": len(detected) / len(harmful) if harmful else "N/A",
            "work_saved": (full - run["count"]) / full if comparable else "N/A",
            "decision": _decision(reference, run, required),
        }
    return {
        "event": "NovaCart R1 to R2 plus G1", "runner_version": runner_version,
        "control": "stale Q2 observation" if stale_q2 else "healthy reference runtime",
        "snapshots": [lab.before.snapshot_id, lab.after.snapshot_id],
        "manifests": {q: [old.manifest_id, new.manifest_id] for q, (old, new) in pairs.items()},
        "eligible": sorted(pairs), "required": required, "budget": lab.budget, "seed": lab.seed,
        "rules": "Required by severity, one audit if space, score ties by ascending ID, random samples without replacement",
        "unit": "Completed before/after pair per method, excluding historical trace setup",
        "reference": reference, "methods": methods,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--budget", type=int, default=3)
    parser.add_argument("--stale-q2", action="store_true", help="Use the synthetic stale Q2 control")
    args = parser.parse_args()
    lab = make_benchmark(budget=args.budget, seed=args.seed)
    print(json.dumps(run_benchmark(lab, stale_q2=args.stale_q2), sort_keys=True, indent=2))

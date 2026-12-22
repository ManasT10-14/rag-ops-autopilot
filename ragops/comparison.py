"""Run and comparison contracts for deterministic local evaluation."""

from collections.abc import Iterable
from dataclasses import asdict, dataclass, field
from pathlib import Path

from ragops.evaluator import EvaluationCase, EvaluationResult, _normalize_fact, evaluate_case
from ragops.retrieval import AnswerResult, answer_query
from ragops.snapshots import KnowledgeSnapshot, _canonical_digest


def _source_version(*filenames: str) -> str:
    # Text mode normalizes platform line endings in this local source checkout.
    directory = Path(__file__).parent
    sources = {name: (directory / name).read_text(encoding="utf-8") for name in filenames}
    return _canonical_digest(sources)


REFERENCE_VERSION = _source_version("models.py", "resolver.py", "retrieval.py")
EVALUATOR_VERSION = _source_version("evaluator.py")


@dataclass(frozen=True, slots=True)
class RunManifest:
    snapshot_id: str
    case: EvaluationCase
    reference_version: str = REFERENCE_VERSION
    evaluator_version: str = EVALUATOR_VERSION
    gold_id: str = field(init=False)
    manifest_id: str = field(init=False)

    def __post_init__(self) -> None:
        gold_id = _canonical_digest(asdict(self.case))
        manifest_id = _canonical_digest({
            "snapshot_id": self.snapshot_id,
            "gold_id": gold_id,
            "reference_version": self.reference_version,
            "evaluator_version": self.evaluator_version,
        })
        object.__setattr__(self, "gold_id", gold_id)
        object.__setattr__(self, "manifest_id", manifest_id)


@dataclass(frozen=True, slots=True)
class RunResult:
    manifest: RunManifest
    actual: AnswerResult | None
    evaluation: EvaluationResult
    evaluated_manifest_id: str


@dataclass(frozen=True, slots=True)
class ComparisonResult:
    status: str
    reason: str
    before: RunResult
    after: RunResult


def _validate_manifest(snapshot: KnowledgeSnapshot, manifest: RunManifest) -> None:
    if snapshot.snapshot_id != manifest.snapshot_id:
        raise ValueError("The supplied snapshot does not match the pinned snapshot ID.")
    if manifest.reference_version != REFERENCE_VERSION:
        raise ValueError("The pinned reference version is unavailable in this process.")
    if manifest.evaluator_version != EVALUATOR_VERSION:
        raise ValueError("The pinned evaluator version is unavailable in this process.")


def evaluate_observation(
    snapshot: KnowledgeSnapshot,
    manifest: RunManifest,
    actual: AnswerResult | None,
    *,
    skipped: bool = False,
    execution_error: str | None = None,
) -> RunResult:
    """Evaluate an observation or explicit control against its exact run inputs."""
    _validate_manifest(snapshot, manifest)
    evaluation = evaluate_case(
        manifest.case, actual, snapshot.to_histories(), skipped=skipped, execution_error=execution_error,
    )
    return RunResult(manifest, actual, evaluation, manifest.manifest_id)


def replay_run(snapshot: KnowledgeSnapshot, manifest: RunManifest) -> RunResult:
    """Replay the pinned reference with query inputs, then evaluate independently."""
    _validate_manifest(snapshot, manifest)
    case = manifest.case
    try:
        actual = answer_query(case.query, snapshot.to_histories(), case.purchase_date, case.known_at, case.scope)
    except Exception as error:
        return evaluate_observation(
            snapshot, manifest, None, execution_error=f"{type(error).__name__}: {error}",
        )
    return evaluate_observation(snapshot, manifest, actual)


def _matches_manifest(run: RunResult) -> bool:
    case = run.manifest.case
    evaluation = run.evaluation
    return (
        run.evaluated_manifest_id == run.manifest.manifest_id
        and (evaluation.case_id, evaluation.dataset_version, evaluation.label_provenance)
        == (case.case_id, case.dataset_version, case.label_provenance)
        and (evaluation.status not in ("PASS", "FAIL") or run.actual is not None)
    )


def _expected_behavior(case: EvaluationCase) -> tuple[str | None, str | None]:
    answer = case.expected_answer
    if case.expected_status == "ANSWERED":
        answer = _normalize_fact(answer)
    return case.expected_status, answer


def compare_runs(before: RunResult, after: RunResult) -> ComparisonResult:
    """Compare each verified result against its own reviewed expectation."""
    old_case = before.manifest.case
    new_case = after.manifest.case
    old_context = (old_case.query, old_case.purchase_date, old_case.scope)
    new_context = (new_case.query, new_case.purchase_date, new_case.scope)
    if old_context != new_context:
        status, reason = "INCONCLUSIVE", "The paired query context differs in question, purchase date or scope."
    elif (before.manifest.reference_version, before.manifest.evaluator_version) != (
        after.manifest.reference_version, after.manifest.evaluator_version,
    ):
        status, reason = "INCONCLUSIVE", "The paired reference or evaluator version differs."
    elif not _matches_manifest(before) or not _matches_manifest(after):
        status, reason = "INCONCLUSIVE", "An evaluation identity does not match its pinned manifest."
    elif before.evaluation.status != "PASS":
        status = "INCONCLUSIVE"
        reason = f"The baseline is {before.evaluation.status}. {before.evaluation.reason}"
    elif after.evaluation.status == "FAIL":
        status = "HARMFUL_REGRESSION"
        reason = f"The baseline passed and the new result failed its reviewed expectation. {after.evaluation.reason}"
    elif after.evaluation.status != "PASS":
        status = "INCONCLUSIVE"
        reason = f"The new result is {after.evaluation.status}. {after.evaluation.reason}"
    elif _expected_behavior(old_case) != _expected_behavior(new_case):
        status = "LEGITIMATE_CHANGE"
        reason = "Both results pass their own reviewed expectations, and the expected behavior changed."
    else:
        status = "UNCHANGED_PASS"
        reason = "Both results pass with unchanged expected behavior. No action required for this checked case."
    return ComparisonResult(status, reason, before, after)


def summarize_comparisons(results: Iterable[ComparisonResult]) -> dict[str, int]:
    """Count every comparison, including pairs without a conclusive verdict."""
    counts = dict.fromkeys(("LEGITIMATE_CHANGE", "UNCHANGED_PASS", "HARMFUL_REGRESSION", "INCONCLUSIVE"), 0)
    for result in results:
        counts[result.status] += 1
    total = sum(counts.values())
    return {**counts, "total": total, "conclusive": total - counts["INCONCLUSIVE"]}

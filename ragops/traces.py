"""Local request observations for the synthetic policy reference."""

import json
from dataclasses import asdict, dataclass
from uuid import uuid4

from ragops.retrieval import AnswerResult, Candidate, DocumentDecision, RetrievalObservations, answer_query
from ragops.snapshots import KnowledgeSnapshot, _canonical_digest
from ragops.versions import REFERENCE_VERSION


@dataclass(frozen=True, slots=True)
class QueryTrace:
    run_id: str
    query_id: str
    query_digest: str
    snapshot_id: str
    reference_version: str
    purchase_date: str | None
    known_at: str | None
    scope: str | None
    eligibility: tuple[DocumentDecision, ...] | None
    ranking: tuple[Candidate, ...] | None
    execution_status: str
    result: AnswerResult | None
    error: str | None

    def to_json(self) -> str:
        """Show the ranked evidence once, preserving null versus empty stages."""
        record = asdict(self)
        if self.result is not None:
            del record["result"]["candidates"]
        return json.dumps(record, indent=2, ensure_ascii=False)


def trace_query(
    query_id: str,
    query: str,
    snapshot: KnowledgeSnapshot,
    purchase_date: str | None,
    known_at: str | None,
    scope: str | None,
) -> QueryTrace:
    """Run retrieval once and retain only stages observed on this invocation."""
    run_id = str(uuid4())
    observations = RetrievalObservations()
    try:
        result = answer_query(
            query, snapshot.to_histories(), purchase_date, known_at, scope,
            observations=observations,
        )
    except Exception as failure:
        # Preserve the failure type without copying arbitrary exception text.
        result = None
        error = type(failure).__name__
    else:
        error = None

    return QueryTrace(
        run_id=run_id,
        query_id=query_id,
        query_digest=_canonical_digest(query),
        snapshot_id=snapshot.snapshot_id,
        reference_version=REFERENCE_VERSION,
        purchase_date=purchase_date,
        known_at=known_at,
        scope=scope,
        eligibility=tuple(observations.eligibility) if observations.eligibility is not None else None,
        ranking=observations.ranking,
        execution_status="COMPLETED" if error is None else "INFRA_ERROR",
        result=result,
        error=error,
    )

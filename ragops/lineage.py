"""Select reruns from passages observed before a reviewed policy edit."""

from collections.abc import Iterable
from dataclasses import dataclass

from ragops.retrieval import Evidence
from ragops.sections import SectionComparison
from ragops.traces import QueryTrace


@dataclass(frozen=True, slots=True)
class SelectionReason:
    query_id: str
    run_id: str
    snapshot_id: str
    kind: str
    key: str
    evidence: Evidence


@dataclass(slots=True)
class SelectionReport:
    eligible: set[str]
    selected: set[str]
    reasons: dict[str, tuple[SelectionReason, ...]]
    deferred: dict[str, str]
    gaps: dict[str, str]


def _observations(trace: QueryTrace) -> Iterable[tuple[str, Evidence]]:
    # A zero score still records a passage that reached the ranking stage.
    for candidate in trace.ranking or ():
        yield "RETRIEVED", candidate.evidence
    if trace.result is not None and trace.result.citation is not None:
        yield "CITED", trace.result.citation


def select_by_lineage(
    eligible: Iterable[str], traces: Iterable[QueryTrace], comparison: SectionComparison,
) -> SelectionReport:
    """Follow old passage identities, keeping distinct events in observation order."""
    universe = set(eligible)
    old_sections = {
        section.old.passage_index: section
        for section in comparison.sections if section.old is not None
    }
    seen = set()
    gaps = {}
    events: dict[str, dict[SelectionReason, None]] = {}
    for trace in traces:
        query_id = trace.query_id
        if query_id not in universe:
            continue
        seen.add(query_id)
        if trace.ranking is None:
            gaps.setdefault(query_id, "RANKING_SKIPPED")

        for kind, evidence in _observations(trace):
            if evidence.doc_id != comparison.doc_id or evidence.revision_id != comparison.old_revision_id:
                continue
            section = old_sections.get(evidence.passage_index)
            if comparison.status == "UNKNOWN" or section is None:
                gaps[query_id] = "UNKNOWN_MAPPING"
                continue
            if section.status in {"MODIFIED", "REMOVED"}:
                reason = SelectionReason(
                    query_id, trace.run_id, trace.snapshot_id, kind, section.key, evidence,
                )
                events.setdefault(query_id, {})[reason] = None

    for query_id in universe - seen:
        gaps[query_id] = "MISSING_TRACE"
    reasons = {query_id: tuple(distinct) for query_id, distinct in events.items()}
    selected = set(reasons)
    deferred = dict.fromkeys(universe - selected, "NOT_RUN")
    return SelectionReport(universe, selected, reasons, deferred, gaps)

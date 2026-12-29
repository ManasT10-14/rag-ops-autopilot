"""Compare three local rerun strategies before executing any checks."""

import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from random import Random

from ragops.lineage import SelectionReason, select_by_lineage
from ragops.models import DocumentRevision
from ragops.retrieval import _tokens
from ragops.sections import SectionComparison
from ragops.traces import QueryTrace


@dataclass(frozen=True, order=True, slots=True)
class WordMatch:
    doc_id: str
    revision_id: str
    passage_index: int
    words: tuple[str, ...]

    @property
    def score(self) -> int:
        return len(self.words)


@dataclass(slots=True)
class BudgetReport:
    eligible: set[str]
    candidates: set[str]
    observed: dict[str, tuple[SelectionReason, ...]]
    matches: dict[str, tuple[WordMatch, ...]]
    gaps: dict[str, str]
    missing_text: set[str]
    required: dict[str, int]
    ranked: tuple[str, ...]
    audit: tuple[str, ...]
    selected: tuple[str, ...]
    deferred: dict[str, str]
    missed_required: set[str]
    budget: int
    seed: int
    tie_break: str = "Ascending query ID"

    @property
    def unused_slots(self) -> int:
        return self.budget - len(self.selected)

    @property
    def insufficient_coverage(self) -> bool:
        return bool(self.missed_required)


def match_changed_text(
    questions: Mapping[str, str], comparison: SectionComparison,
    new_documents: Iterable[DocumentRevision] = (),
) -> dict[str, tuple[WordMatch, ...]]:
    """Count distinct common words per passage, including newly introduced policies."""
    passages = []
    for section in comparison.sections:
        if section.status in {"ADDED", "MODIFIED"} and section.new is not None:
            passages.append((comparison.doc_id, comparison.new_revision_id,
                             section.new.passage_index, section.new.text))
    for document in new_documents:
        for index, text in enumerate(re.split(r";|\r?\n", document.text)):
            passages.append((document.doc_id, document.revision_id, index, text))

    matches = {}
    for query_id, question in questions.items():
        tokens = set(_tokens(question))
        reasons = set()
        for doc_id, revision_id, index, text in passages:
            shared = tokens.intersection(_tokens(text))
            if shared:
                reasons.add(WordMatch(doc_id, revision_id, index, tuple(sorted(shared))))
        if reasons:
            matches[query_id] = tuple(sorted(reasons))
    return matches


def _allocate(
    eligible: set[str], observed: dict[str, tuple[SelectionReason, ...]],
    matches: dict[str, tuple[WordMatch, ...]], gaps: dict[str, str],
    missing_text: set[str], required: dict[str, int], budget: int, seed: int,
    *, random_order: bool = False,
) -> BudgetReport:
    candidates = set(observed) | set(matches)
    priority = sorted(required, key=lambda q: (-required[q], q))
    reserved = tuple(q for q in priority if q in eligible)[:budget]
    remaining = eligible.difference(reserved)
    # One audit fits only after required checks have taken their slots.
    space = budget - len(reserved)
    audit_size = min(1, space, len(remaining))

    def rank(query_id: str) -> tuple[int, str]:
        best = max((match.score for match in matches.get(query_id, ())), default=0)
        return -best, query_id

    rng = Random(seed)
    if random_order:
        candidates = eligible.copy()
        ordered = rng.sample(sorted(remaining), len(remaining))
    else:
        ordered = sorted(candidates & remaining, key=rank)
    ranked = tuple(ordered[:space - audit_size])
    pool = sorted(remaining.difference(ranked))
    audit = tuple(rng.sample(pool, audit_size))
    selected = reserved + ranked + audit
    deferred = dict.fromkeys(sorted(eligible.difference(selected)), "NOT_RUN")
    return BudgetReport(
        eligible=eligible, candidates=candidates, observed=observed, matches=matches,
        gaps=gaps, missing_text=missing_text, required=required, ranked=ranked,
        audit=audit, selected=selected, deferred=deferred,
        missed_required=set(required).difference(selected), budget=budget, seed=seed,
    )


def select_random(
    eligible: Iterable[str], *, required: Mapping[str, int], budget: int, seed: int,
) -> BudgetReport:
    """Sample without replacement under the same required and audit rules."""
    if budget < 0:
        raise ValueError("Budget cannot be negative")
    return _allocate(set(eligible), {}, {}, {}, set(), dict(required), budget, seed,
                     random_order=True)


def select_with_budget(
    eligible: Iterable[str], traces: Iterable[QueryTrace], comparison: SectionComparison,
    questions: Mapping[str, str], new_documents: Iterable[DocumentRevision] = (),
    *, required: Mapping[str, int], budget: int, seed: int,
) -> dict[str, BudgetReport]:
    """Higher required severity goes first. Each method uses the same one-audit policy."""
    if budget < 0:
        raise ValueError("Budget cannot be negative")
    lineage = select_by_lineage(eligible, traces, comparison)
    universe = lineage.eligible
    available = {q: questions[q] for q in sorted(universe) if questions.get(q, "").strip()}
    matches = match_changed_text(available, comparison, new_documents)
    observed = {}
    for query_id, reasons in lineage.reasons.items():
        observed[query_id] = tuple(sorted(reasons, key=lambda r: (r.run_id, r.kind, r.key)))

    methods = {
        "lineage": (observed, {}),
        "lexical": ({}, matches),
        "hybrid": (observed, matches),
    }
    return {
        name: _allocate(
            universe, history, words, lineage.gaps, universe - available.keys(),
            dict(required), budget, seed,
        )
        for name, (history, words) in methods.items()
    }

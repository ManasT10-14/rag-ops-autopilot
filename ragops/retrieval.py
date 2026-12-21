"""Eligibility-first lexical reference retrieval for synthetic policy facts."""

import re
from collections.abc import Mapping
from dataclasses import dataclass

from ragops.models import DocumentRevision
from ragops.resolver import resolve_eligibility


# The pilot supports a small vocabulary of unambiguous duration questions.
_QUERY_TOPICS = {
    "refund": "refund",
    "refund window": "refund",
    "refund policy": "refund",
    "refund window policy": "refund",
    "what is the refund window": "refund",
    "warranty": "warranty",
    "warranty duration": "warranty",
    "what is the warranty duration": "warranty",
    "gift card refund": "gift-card refund",
    "gift card refund window": "gift-card refund",
    "unused gift card refund": "gift-card refund",
    "unused gift card refund window": "gift-card refund",
    "what is the gift card refund window": "gift-card refund",
}

# Match complete, standalone source clauses, preserving any gift-card qualifier.
_FACT_PATTERNS = {
    "refund": r"refund(?: window)?(?: policy)?\s+([0-9]+) days?\.?",
    "warranty": r"warranty(?: duration)?\s+([0-9]+) months?\.?",
    "gift-card refund": r"unused gift[- ]card refund\s+([0-9]+) days?\.?",
}


@dataclass(frozen=True, slots=True)
class Evidence:
    doc_id: str
    revision_id: str
    source_id: str
    passage_index: int
    passage: str


@dataclass(frozen=True, slots=True)
class Candidate:
    evidence: Evidence
    score: int
    reason: str


@dataclass(frozen=True, slots=True)
class AnswerResult:
    status: str
    answer: str | None
    reason: str
    citation: Evidence | None = None
    candidates: tuple[Candidate, ...] = ()


def _tokens(text: str) -> list[str]:
    return re.findall(r"[^\W_]+", text.casefold())


def _read_fact(passage: str) -> tuple[str, str] | None:
    """Identify a supported topic and duration from its complete source text."""
    for topic, pattern in _FACT_PATTERNS.items():
        match = re.fullmatch(pattern, passage, flags=re.IGNORECASE)
        if match:
            return topic, match.group(1).lstrip("0") or "0"
    return None


def answer_query(
    query: str,
    histories: Mapping[str, tuple[DocumentRevision, ...]],
    purchase_date: str | None,
    known_at: str | None,
    scope: str | None,
) -> AnswerResult:
    """Quote a supported eligible policy clause, or return explicit uncertainty.

    The caller supplies complete histories for the relevant logical documents.
    Supported synthetic documents contain standalone semicolon/newline clauses.
    """
    query_words = _tokens(query)
    topic = _QUERY_TOPICS.get(" ".join(query_words))
    if purchase_date is None and topic in ("refund", "gift-card refund"):
        return AnswerResult(
            "CLARIFY",
            "Could you provide your purchase date so I can determine which refund policy applies to your order?",
            "The purchase date is missing.",
        )

    # Resolve an empty history to reuse the resolver's context validation and
    # distinguish ordinary absence of eligible evidence from policy uncertainty.
    absence = resolve_eligibility((), purchase_date, known_at, scope)
    eligible: list[DocumentRevision] = []
    for doc_id, history in sorted(histories.items()):
        if any(revision.doc_id != doc_id for revision in history):
            return AnswerResult(
                "ABSTAIN", None, "A document history contains unrelated document IDs."
            )
        resolution = resolve_eligibility(history, purchase_date, known_at, scope)
        if resolution.status == "ELIGIBLE" and resolution.revision is not None:
            eligible.append(resolution.revision)
        elif resolution != absence:
            return AnswerResult("ABSTAIN", None, resolution.reason)

    if not eligible:
        return AnswerResult("ABSTAIN", None, absence.reason)

    query_tokens = set(query_words)
    candidates: list[Candidate] = []
    supported: dict[Evidence, str] = {}
    ambiguous_evidence = False
    for revision in eligible:
        for passage_index, text in enumerate(re.split(r";|\r?\n", revision.text)):
            passage = text.strip()
            if not passage:
                continue
            evidence = Evidence(
                revision.doc_id,
                revision.revision_id,
                revision.source_id,
                passage_index,
                passage,
            )
            matches = query_tokens.intersection(_tokens(passage))
            reason = "Matched tokens " + ", ".join(sorted(matches)) if matches else "No matching tokens"
            fact = _read_fact(passage)
            if matches and fact is not None and fact[0] == topic:
                supported[evidence] = fact[1]
                reason += ". Supports the requested duration."
            else:
                reason += ". Does not establish the requested fact."
                if matches and topic is not None and fact is None:
                    ambiguous_evidence = True
            candidates.append(Candidate(evidence, len(matches), reason))

    ranked = tuple(sorted(
        candidates,
        key=lambda candidate: (
            -candidate.score,
            candidate.evidence.doc_id,
            candidate.evidence.revision_id,
            candidate.evidence.passage_index,
        ),
    ))
    if len(set(supported.values())) > 1:
        return AnswerResult(
            "ABSTAIN", None, "Eligible passages contain conflicting durations.", candidates=ranked
        )
    if ambiguous_evidence or not supported:
        return AnswerResult(
            "ABSTAIN", None, "Insufficient unambiguous supporting evidence.", candidates=ranked
        )

    chosen = next(candidate for candidate in ranked if candidate.evidence in supported)
    return AnswerResult(
        "ANSWERED",
        chosen.evidence.passage,
        "Selected the highest-ranked eligible passage supporting the requested duration.",
        chosen.evidence,
        ranked,
    )

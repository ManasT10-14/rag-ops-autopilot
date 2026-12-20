"""Eligibility result and resolver for a single document's policy history."""

from dataclasses import dataclass
from datetime import date

from ragops.models import DocumentRevision, _parse_date


@dataclass(frozen=True, slots=True)
class EligibilityResult:
    status: str
    revision: DocumentRevision | None
    reason: str


def resolve_eligibility(
    history: tuple[DocumentRevision, ...],
    purchase_date: str | None,
    known_at: str | None,
    scope: str | None,
) -> EligibilityResult:
    """Resolve eligible evidence for an explicit query context."""
    if purchase_date is None:
        return EligibilityResult("UNKNOWN", None, "The purchase date is missing.")
    if known_at is None:
        return EligibilityResult("UNKNOWN", None, "The knowledge cutoff is missing.")
    try:
        target_date = _parse_date("purchase date", purchase_date)
        cutoff = _parse_date("knowledge cutoff", known_at)
    except (TypeError, ValueError) as error:
        return EligibilityResult("UNKNOWN", None, str(error))

    if scope != "global":
        return EligibilityResult(
            "UNKNOWN", None, "The query requires a supported global scope."
        )

    applicable: list[DocumentRevision] = []
    for revision in history:
        if not revision.authorized or revision.scope != scope:
            continue
        if date.fromisoformat(revision.observed_at) > cutoff:
            continue
        if revision.valid_to is not None and target_date >= date.fromisoformat(revision.valid_to):
            continue
        if revision.valid_from is None:
            return EligibilityResult(
                "UNKNOWN", None, "A relevant revision has an unknown effective start."
            )
        if date.fromisoformat(revision.valid_from) <= target_date:
            applicable.append(revision)

    if not applicable:
        return EligibilityResult(
            "UNKNOWN", None, "No known, authorized revision applies to the purchase date and scope."
        )

    # Only applicable revisions can supersede another applicable revision.
    superseded_ids: set[str] = set()
    for revision in applicable:
        superseded_ids.update(revision.supersedes)

    remaining = [revision for revision in applicable if revision.revision_id not in superseded_ids]
    if len(remaining) != 1:
        return EligibilityResult(
            "UNRESOLVED", None, "Declared supersession does not establish a unique applicable revision."
        )

    return EligibilityResult(
        "ELIGIBLE",
        remaining[0],
        "The revision is known, authorized, applicable and has no applicable successor.",
    )

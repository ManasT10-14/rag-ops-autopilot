from dataclasses import FrozenInstanceError, replace

import pytest

from ragops.models import DocumentRevision
from ragops.registry import RevisionRegistry
from ragops.resolver import resolve_eligibility


@pytest.fixture
def r1():
    return DocumentRevision(
        doc_id="refund-policy",
        text="Refund 30 days; warranty 12 months",
        valid_from="2026-01-01",
        valid_to=None,
        observed_at="2026-01-01",
        scope="global",
        source_id="novacart-policy",
        owner="NovaCart",
        authority="official-policy",
        authorized=True,
    )


@pytest.fixture
def r2(r1):
    return replace(
        r1,
        text="Refund 14 days; warranty 12 months",
        valid_from="2026-11-10",
        observed_at="2026-11-01",
        supersedes=(r1.revision_id,),
    )


@pytest.mark.parametrize(
    "purchase_date, known_at, expected",
    [
        ("2026-11-09", "2026-11-12", "R1"),  # Q1
        ("2026-11-10", "2026-11-12", "R2"),  # Q2
        ("2026-11-11", "2026-10-31", "R1"),  # Q3
        ("2026-11-11", "2026-11-12", "R2"),  # Q4
        ("2026-11-10", "2026-10-31", "R1"),
        ("2026-11-10", "2026-11-01", "R2"),
    ],
)
def test_effective_and_observation_boundaries(r1, r2, purchase_date, known_at, expected):
    result = resolve_eligibility((r1, r2), purchase_date, known_at, "global")

    assert result.status == "ELIGIBLE"
    assert result.revision == (r1 if expected == "R1" else r2)
    assert result.reason


@pytest.mark.parametrize(
    "purchase_date, expected",
    [("2026-12-01", "R2"), ("2027-01-01", "F1")],
)
def test_future_revision_only_supersedes_when_effective(r1, r2, purchase_date, expected):
    f1 = replace(
        r2,
        text="Refund 10 days; warranty 12 months",
        valid_from="2027-01-01",
        observed_at="2026-11-20",
        supersedes=(r2.revision_id,),
    )

    result = resolve_eligibility((r1, r2, f1), purchase_date, "2026-11-25", "global")

    assert result.status == "ELIGIBLE"
    assert result.revision == (r2 if expected == "R2" else f1)


@pytest.mark.parametrize(
    "purchase_date, known_at, scope, reason",
    [
        (None, "2026-11-12", "global", "purchase date"),  # Q5
        ("2026-11-10", None, "global", "knowledge cutoff"),
        ("2026-11-10", "2026-11-12", None, "scope"),
        ("2026-11-10", "2026-11-12", "India", "scope"),
        ("2026-02-30", "2026-11-12", "global", "purchase date"),
        ("20261110", "2026-11-12", "global", "purchase date"),
        ("2026-11-10", "2026-11-31", "global", "knowledge cutoff"),
    ],
)
def test_missing_invalid_or_unsupported_query_context(r1, r2, purchase_date, known_at, scope, reason):
    result = resolve_eligibility((r1, r2), purchase_date, known_at, scope)

    assert result.status == "UNKNOWN"
    assert result.revision is None
    assert reason in result.reason.lower()


def test_overlapping_revisions_without_supersession_are_unresolved(r1, r2):
    conflicting = replace(r2, supersedes=())

    result = resolve_eligibility((r1, conflicting), "2026-11-11", "2026-11-12", "global")

    assert result.status == "UNRESOLVED"  # Q10
    assert result.revision is None
    assert result.reason


@pytest.mark.parametrize(
    "purchase_date, expected_status",
    [
        ("2025-12-31", "UNKNOWN"),
        ("2026-11-09", "ELIGIBLE"),
        ("2026-11-10", "UNKNOWN"),
        ("2026-11-11", "UNKNOWN"),
    ],
)
def test_valid_to_is_exclusive(r1, purchase_date, expected_status):
    bounded = replace(r1, valid_to="2026-11-10")

    result = resolve_eligibility((bounded,), purchase_date, "2026-11-12", "global")

    assert result.status == expected_status
    assert result.revision == (bounded if expected_status == "ELIGIBLE" else None)
    assert result.reason


def test_unknown_effective_start_requires_uncertainty(r1, r2):
    unknown_start = replace(r2, valid_from=None)

    result = resolve_eligibility((r1, unknown_start), "2026-11-10", "2026-11-12", "global")

    assert result.status == "UNKNOWN"
    assert result.revision is None
    assert "effective start" in result.reason.lower()


@pytest.mark.parametrize("changes", [{"authorized": False}, {"scope": "India"}])
def test_inapplicable_revision_cannot_supersede_authorized_global_evidence(r1, r2, changes):
    inapplicable = replace(r2, **changes)

    result = resolve_eligibility((r1, inapplicable), "2026-11-10", "2026-11-12", "global")

    assert result.status == "ELIGIBLE"
    assert result.revision == r1


def test_no_authorized_evidence_returns_unknown(r1):
    unauthorized = replace(r1, authorized=False)

    result = resolve_eligibility((unauthorized,), "2026-11-10", "2026-11-12", "global")

    assert result.status == "UNKNOWN"
    assert result.revision is None
    assert result.reason


def test_empty_history_returns_unknown():
    result = resolve_eligibility((), "2026-11-10", "2026-11-12", "global")

    assert result.status == "UNKNOWN"
    assert result.revision is None
    assert result.reason


def test_resolution_is_deterministic_and_preserves_registry_history(r1, r2):
    registry = RevisionRegistry()
    registry.register(r1)
    registry.register(r2)
    history = registry.history(r1.doc_id)

    result = resolve_eligibility(history, "2026-11-10", "2026-11-12", "global")
    repeated = resolve_eligibility(history, "2026-11-10", "2026-11-12", "global")
    reversed_order = resolve_eligibility(history[::-1], "2026-11-10", "2026-11-12", "global")

    assert result.status == "ELIGIBLE"
    assert result.revision == r2
    assert repeated == reversed_order == result
    assert registry.history(r1.doc_id) == history == (r1, r2)
    assert registry.get(r1.revision_id) is r1
    with pytest.raises(FrozenInstanceError):
        result.revision = r1

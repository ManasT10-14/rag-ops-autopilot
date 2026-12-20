from dataclasses import FrozenInstanceError, replace
from hashlib import sha256

import pytest

from ragops.models import DocumentRevision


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


def test_content_hash_fingerprints_exact_utf8_bytes(r1):
    assert r1.content_hash == sha256(r1.text.encode("utf-8")).hexdigest()
    changed_bytes = replace(r1, text=r1.text + "\n")
    assert changed_bytes.content_hash != r1.content_hash
    assert changed_bytes.revision_id != r1.revision_id


def test_r2_has_distinct_revision_and_preserves_r1(r1):
    r2 = replace(
        r1,
        text="Refund 14 days; warranty 12 months",
        valid_from="2026-11-10",
        observed_at="2026-11-01",
        supersedes=(r1.revision_id,),
    )

    assert r2.doc_id == r1.doc_id
    assert r2.revision_id != r1.revision_id
    assert r2.content_hash != r1.content_hash
    assert r2.valid_from == "2026-11-10"
    assert r2.observed_at == "2026-11-01"
    assert r2.supersedes == (r1.revision_id,)
    assert r1.text == "Refund 30 days; warranty 12 months"
    assert r1.valid_from == "2026-01-01"
    assert r1.valid_to is None


def test_repeated_content_and_metadata_have_stable_identity(r1):
    duplicate = replace(r1)
    later_observation = replace(r1, observed_at="2026-11-01")

    assert len(r1.revision_id) == 64
    assert duplicate.revision_id == r1.revision_id
    assert later_observation.revision_id == r1.revision_id
    assert later_observation.content_hash == r1.content_hash


def test_same_bytes_under_different_document_ids_are_distinct(r1):
    other_document = replace(r1, doc_id="return-policy")

    assert other_document.content_hash == r1.content_hash
    assert other_document.doc_id != r1.doc_id
    assert other_document.revision_id != r1.revision_id


@pytest.mark.parametrize(
    "changes",
    [
        {"valid_from": "2026-02-01"},
        {"valid_to": "2027-01-01"},
        {"scope": "India"},
        {"source_id": "novacart-policy-addendum"},
        {"owner": "Policy team"},
        {"authority": "regional-policy"},
        {"authorized": False},
        {"supersedes": ("previous-revision",)},
    ],
)
def test_semantic_metadata_changes_revision_identity(r1, changes):
    changed = replace(r1, **changes)

    assert changed.content_hash == r1.content_hash
    assert changed.revision_id != r1.revision_id


@pytest.mark.parametrize(
    "changes",
    [
        {"valid_from": "2026-02-30"},
        {"valid_from": "20261110"},
        {"valid_to": "tomorrow"},
        {"observed_at": None},
        {"observed_at": "2026-13-01"},
        {"scope": ""},
        {"scope": None},
        {"doc_id": ""},
        {"authorized": "true"},
        {"valid_to": "2026-01-01"},
        {"valid_to": "2025-12-31"},
    ],
)
def test_invalid_metadata_is_rejected(r1, changes):
    with pytest.raises((TypeError, ValueError)):
        replace(r1, **changes)


def test_unknown_effective_start_is_preserved(r1):
    unknown = replace(r1, valid_from=None)

    assert unknown.valid_from is None
    assert unknown.valid_to is None
    assert unknown.observed_at == "2026-01-01"
    assert unknown.revision_id != r1.revision_id


def test_revision_and_nested_references_are_immutable(r1):
    r2 = replace(r1, supersedes=(r1.revision_id,))

    with pytest.raises(FrozenInstanceError):
        r2.text = "Refund 99 days"
    with pytest.raises(TypeError):
        r2.supersedes[0] = "different-revision"

    assert r2.supersedes == (r1.revision_id,)
    assert r2.text == r1.text


@pytest.mark.parametrize("references", [["previous-revision"], (["mutable"],)])
def test_mutable_supersession_references_are_rejected(r1, references):
    with pytest.raises((TypeError, ValueError)):
        replace(r1, supersedes=references)

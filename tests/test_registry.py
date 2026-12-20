from dataclasses import FrozenInstanceError, replace

import pytest

from ragops.models import DocumentRevision
from ragops.registry import RevisionRegistry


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


def test_registration_counts(r1, r2):
    registry = RevisionRegistry()

    assert len(registry) == 0
    registry.register(r1)
    assert len(registry) == 1
    registry.register(replace(r1))
    assert len(registry) == 1
    registry.register(r2)
    assert len(registry) == 2
    registry.register(replace(r1, doc_id="other-policy"))
    assert len(registry) == 3
    registry.register(replace(r1, observed_at="2026-11-12"))
    assert len(registry) == 3


def test_duplicate_returns_original_observation(r1, r2):
    registry = RevisionRegistry()
    registry.register(r1)
    registry.register(r2)

    duplicate = replace(r1, observed_at="2026-11-12")
    assert duplicate.revision_id == r1.revision_id

    stored = registry.register(duplicate)

    assert stored.observed_at == "2026-01-01"
    assert stored is r1
    assert registry.get(r1.revision_id) is r1
    assert registry.history(r1.doc_id) == (r1, r2)


def test_r1_remains_readable_after_r2(r1, r2):
    registry = RevisionRegistry()
    registry.register(r1)
    registry.register(r2)

    original = registry.get(r1.revision_id)

    assert original == r1
    assert original.text == "Refund 30 days; warranty 12 months"
    assert original.valid_from == "2026-01-01"
    assert original.observed_at == "2026-01-01"
    assert original.supersedes == ()
    assert registry.get(r2.revision_id) == r2
    assert registry.history(r1.doc_id) == (r1, r2)


def test_same_content_under_different_document_ids(r1):
    registry = RevisionRegistry()
    other = replace(r1, doc_id="other-policy")
    registry.register(r1)
    registry.register(other)

    assert other.content_hash == r1.content_hash
    assert other.revision_id != r1.revision_id
    assert registry.history(r1.doc_id) == (r1,)
    assert registry.history(other.doc_id) == (other,)
    assert len(registry) == 2


@pytest.mark.parametrize("changes", [{"scope": "India"}, {"authorized": False}])
def test_changed_semantic_metadata_keeps_both_revisions(r1, changes):
    registry = RevisionRegistry()
    changed = replace(r1, **changes)
    registry.register(r1)
    registry.register(changed)

    assert changed.content_hash == r1.content_hash
    assert changed.revision_id != r1.revision_id
    assert registry.history(r1.doc_id) == (r1, changed)
    assert len(registry) == 2


def test_rename_preserves_known_document_lineage(tmp_path, r1, r2):
    registry = RevisionRegistry()
    source = tmp_path / "refund.txt"
    source.write_bytes(r1.text.encode("utf-8"))
    first = registry.register(replace(r1, text=source.read_bytes().decode("utf-8")))

    source.write_bytes(r2.text.encode("utf-8"))
    second = registry.register(replace(r2, text=source.read_bytes().decode("utf-8")))
    renamed = source.rename(tmp_path / "refund-renamed.txt")

    # The caller supplies the existing logical and source IDs after the rename.
    repeated = replace(r2, text=renamed.read_bytes().decode("utf-8"))
    assert registry.register(repeated) is second
    assert registry.history(r1.doc_id) == (first, second)
    assert len(registry) == 2

    other_folder = tmp_path / "other"
    other_folder.mkdir()
    other_file = other_folder / renamed.name
    other_file.write_bytes(renamed.read_bytes())
    other = replace(
        r2,
        doc_id="other-policy",
        source_id="other-source",
        text=other_file.read_bytes().decode("utf-8"),
        supersedes=(),
    )
    registry.register(other)

    assert other.content_hash == second.content_hash
    assert registry.history(other.doc_id) == (other,)
    assert registry.history(r1.doc_id) == (first, second)
    assert len(registry) == 3


def test_history_uses_registration_order(r1, r2):
    registry = RevisionRegistry()
    registry.register(r2)
    registry.register(r1)

    assert registry.history(r1.doc_id) == (r2, r1)
    assert registry.get(r2.revision_id).supersedes == (r1.revision_id,)


def test_returned_revision_and_history_are_immutable(r1, r2):
    registry = RevisionRegistry()
    registry.register(r1)
    registry.register(r2)
    history = registry.history(r1.doc_id)
    original = registry.get(r1.revision_id)

    with pytest.raises(FrozenInstanceError):
        original.text = "Refund 99 days"
    with pytest.raises(TypeError):
        history[0] = r2

    assert registry.get(r1.revision_id).text == "Refund 30 days; warranty 12 months"
    assert registry.history(r1.doc_id) == (r1, r2)


def test_returned_history_is_a_snapshot(r1, r2):
    registry = RevisionRegistry()
    registry.register(r1)
    earlier_history = registry.history(r1.doc_id)
    registry.register(r2)

    assert earlier_history == (r1,)
    assert registry.history(r1.doc_id) == (r1, r2)


def test_unknown_revision_raises_key_error():
    registry = RevisionRegistry()

    with pytest.raises(KeyError):
        registry.get("missing-revision")


def test_unknown_document_has_empty_history():
    registry = RevisionRegistry()

    assert registry.history("missing-document") == ()

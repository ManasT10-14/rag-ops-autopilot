from dataclasses import replace
from hashlib import sha256

import pytest

from ragops.models import DocumentRevision
from ragops.registry import RevisionRegistry
from ragops.sections import compare_sections


KEYS = ("refund", "warranty")


@pytest.fixture
def revisions():
    r1 = DocumentRevision(
        doc_id="refund-policy", text="Refund 30 days; warranty 12 months",
        valid_from="2026-01-01", valid_to=None, observed_at="2026-01-01",
        scope="global", source_id="novacart-policy", owner="NovaCart",
        authority="official-policy", authorized=True,
    )
    r2 = replace(
        r1, text="Refund 14 days; warranty 12 months", valid_from="2026-11-10",
        observed_at="2026-11-01", supersedes=(r1.revision_id,),
    )
    return r1, r2


def test_refund_changes_but_warranty_keeps_its_original_text(revisions):
    r1, r2 = revisions
    registry = RevisionRegistry()
    registry.register(r1)
    registry.register(r2)
    before = registry.history("refund-policy")
    result = compare_sections(r1, r2, KEYS, KEYS)
    actual = {section.key: section.status for section in result.sections}

    assert result.status == "COMPARED"
    assert actual == {"refund": "MODIFIED", "warranty": "UNCHANGED"}
    assert len(result.sections) == 2
    assert result.doc_id == "refund-policy"
    assert result.old_revision_id == r1.revision_id
    assert result.new_revision_id == r2.revision_id
    for section in result.sections:
        index = KEYS.index(section.key)
        for revision, evidence in ((r1, section.old), (r2, section.new)):
            clause = revision.text.split("; ")[index]
            assert evidence.passage_index == index
            assert evidence.text == clause
            assert evidence.content_hash == sha256(clause.encode("utf-8")).hexdigest()

    assert compare_sections(r1, r2, KEYS, KEYS) == result
    assert registry.history("refund-policy") == before
    assert registry.get(r1.revision_id).text == "Refund 30 days; warranty 12 months"
    assert registry.get(r2.revision_id).observed_at == "2026-11-01"


def test_added_key_has_only_new_evidence(revisions):
    _, r2 = revisions
    extended = replace(r2, text=r2.text + "; Gift-card activation required")
    result = compare_sections(r2, extended, KEYS, (*KEYS, "gift_card"))
    assert [(s.key, s.status) for s in result.sections] == [
        ("refund", "UNCHANGED"), ("warranty", "UNCHANGED"), ("gift_card", "ADDED"),
    ]
    added = result.sections[2]
    assert added.old is None
    assert added.new.text == "Gift-card activation required"
    assert added.new.passage_index == 2


def test_removed_warranty_keeps_old_evidence(revisions):
    _, r2 = revisions
    shorter = replace(r2, text="Refund 14 days")
    result = compare_sections(r2, shorter, KEYS, ("refund",))
    assert [(s.key, s.status) for s in result.sections] == [
        ("refund", "UNCHANGED"), ("warranty", "REMOVED"),
    ]
    removed = result.sections[1]
    assert removed.old.text == "warranty 12 months"
    assert removed.old.passage_index == 1
    assert removed.new is None
    assert result.old_revision_id == r2.revision_id


def test_same_revision_is_unchanged(revisions):
    _, r2 = revisions
    result = compare_sections(r2, r2, KEYS, KEYS)
    assert result.old_revision_id == result.new_revision_id == r2.revision_id
    assert tuple(s.key for s in result.sections) == KEYS
    for section in result.sections:
        assert section.status == "UNCHANGED"
        assert section.old == section.new


def test_reorder_tracks_original_passage_indexes_across_blank_lines(revisions):
    _, r2 = revisions
    moved = replace(r2, text="warranty 12 months\r\n\r\n Refund 14 days ")
    result = compare_sections(r2, moved, KEYS, ("warranty", "refund"))
    assert [(s.key, s.status, s.old.passage_index, s.new.passage_index)
            for s in result.sections] == [
        ("refund", "UNCHANGED", 0, 2), ("warranty", "UNCHANGED", 1, 0),
    ]


def test_reviewed_heading_edit_changes_exact_hash(revisions):
    _, r2 = revisions
    titled = replace(r2, text="Returns: Refund 14 days; warranty 12 months")
    result = compare_sections(r2, titled, KEYS, KEYS)
    refund = result.sections[0]
    assert refund.status == "MODIFIED"
    assert refund.new.content_hash == sha256(b"Returns: Refund 14 days").hexdigest()
    assert result.sections[1].status == "UNCHANGED"


@pytest.mark.parametrize("keys", [None, ("refund",), ("refund", " "), ("refund", "refund")])
def test_unreliable_mapping_prevents_invented_additions_or_removals(revisions, keys):
    r1, r2 = revisions
    for result in (compare_sections(r1, r2, KEYS, keys), compare_sections(r1, r2, keys, KEYS)):
        assert result.status == "UNKNOWN"
        assert result.sections == ()
        assert result.old_revision_id == r1.revision_id
        assert result.new_revision_id == r2.revision_id


def test_one_revision_cannot_have_conflicting_key_assignments(revisions):
    _, r2 = revisions
    result = compare_sections(r2, r2, KEYS, ("warranty", "refund"))
    assert result.status == "UNKNOWN"
    assert result.sections == ()


def test_gift_card_policy_is_a_separate_document(revisions):
    _, r2 = revisions
    g1 = replace(r2, doc_id="gift-card-policy", text="Unused gift-card refund 7 days",
                 supersedes=())
    with pytest.raises(ValueError, match="same document"):
        compare_sections(r2, g1, KEYS, ("refund",))

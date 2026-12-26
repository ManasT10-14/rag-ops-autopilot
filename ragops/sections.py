"""Compare reviewed section keys in two synthetic revisions of one policy."""

import re
from dataclasses import dataclass
from hashlib import sha256

from ragops.models import DocumentRevision


@dataclass(frozen=True, slots=True)
class SectionEvidence:
    passage_index: int
    text: str
    content_hash: str


@dataclass(frozen=True, slots=True)
class SectionChange:
    key: str
    status: str
    old: SectionEvidence | None
    new: SectionEvidence | None


@dataclass(frozen=True, slots=True)
class SectionComparison:
    doc_id: str
    old_revision_id: str
    new_revision_id: str
    status: str
    sections: tuple[SectionChange, ...]


def _index_sections(
    revision: DocumentRevision, keys: tuple[str, ...] | None
) -> dict[str, SectionEvidence] | None:
    """Assign one reviewed key per nonempty passage, keeping retrieval indexes."""
    if keys is None or isinstance(keys, str):
        return None
    sections = {}
    for index, raw in enumerate(re.split(r";|\r?\n", revision.text)):
        text = raw.strip()
        if not text:
            continue
        if len(sections) >= len(keys):
            return None
        key = keys[len(sections)]
        if not isinstance(key, str) or not key or key != key.strip() or key in sections:
            return None
        sections[key] = SectionEvidence(index, text, sha256(text.encode("utf-8")).hexdigest())
    if len(sections) != len(keys):
        return None
    return sections


def compare_sections(
    old: DocumentRevision,
    new: DocumentRevision,
    old_keys: tuple[str, ...] | None,
    new_keys: tuple[str, ...] | None,
) -> SectionComparison:
    """Compare exact clause text under stable keys supplied in each revision's order."""
    if old.doc_id != new.doc_id:
        raise ValueError("Revisions must belong to the same document")

    identity = (old.doc_id, old.revision_id, new.revision_id)
    before = _index_sections(old, old_keys)
    after = _index_sections(new, new_keys)
    # An incomplete mapping can make a rename look like a deletion and addition.
    if before is None or after is None or (old.revision_id == new.revision_id and before != after):
        return SectionComparison(*identity, "UNKNOWN", ())

    changes = []
    for key, original in before.items():
        current = after.get(key)
        if current is None:
            status = "REMOVED"
        elif original.content_hash == current.content_hash:
            status = "UNCHANGED"
        else:
            status = "MODIFIED"
        changes.append(SectionChange(key, status, original, current))

    for key, current in after.items():
        if key not in before:
            changes.append(SectionChange(key, "ADDED", None, current))
    return SectionComparison(*identity, "COMPARED", tuple(changes))

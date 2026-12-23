"""Immutable, content-addressed knowledge snapshots for the local pilot."""

import json
from collections.abc import Iterable, Mapping
from dataclasses import asdict, dataclass, field
from hashlib import sha256

from ragops.models import DocumentRevision


def _canonical_digest(value: object) -> str:
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return sha256(encoded.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class KnowledgeSnapshot:
    histories: tuple[tuple[str, tuple[DocumentRevision, ...]], ...]
    snapshot_id: str = field(init=False)

    def __post_init__(self) -> None:
        documents: dict[str, tuple[DocumentRevision, ...]] = {}
        revision_ids: set[str] = set()
        for doc_id, history in self.histories:
            if not isinstance(doc_id, str) or not doc_id.strip() or doc_id in documents:
                raise ValueError("Each snapshot document must have a distinct, nonempty ID.")
            members = tuple(history)
            for revision in members:
                if not isinstance(revision, DocumentRevision) or revision.doc_id != doc_id:
                    raise ValueError("A snapshot history must contain revisions of its own document.")
                if revision.revision_id in revision_ids:
                    raise ValueError("A snapshot cannot contain a duplicate revision identity.")
                revision_ids.add(revision.revision_id)
            documents[doc_id] = members

        frozen_histories = tuple(sorted(documents.items()))
        # Include all stored fields, especially observed_at, which is excluded
        # from revision identity. Preserve per-document registration order.
        serialized_histories = [
            (doc_id, [asdict(revision) for revision in history])
            for doc_id, history in frozen_histories
        ]
        object.__setattr__(self, "histories", frozen_histories)
        object.__setattr__(self, "snapshot_id", _canonical_digest({"histories": serialized_histories}))

    def to_histories(self) -> dict[str, tuple[DocumentRevision, ...]]:
        """Return a fresh mapping of immutable histories for the reference API."""
        return dict(self.histories)


def freeze_snapshot(histories: Mapping[str, Iterable[DocumentRevision]]) -> KnowledgeSnapshot:
    """Copy caller-selected complete histories without retaining mutable containers."""
    frozen_histories = tuple((doc_id, tuple(history)) for doc_id, history in histories.items())
    return KnowledgeSnapshot(frozen_histories)

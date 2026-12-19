"""In-memory storage for immutable document revisions."""

from ragops.models import DocumentRevision


class RevisionRegistry:
    """Retain each unique revision and its document's registration history."""

    def __init__(self) -> None:
        self._revisions: dict[str, DocumentRevision] = {}
        self._histories: dict[str, list[DocumentRevision]] = {}

    def register(self, revision: DocumentRevision) -> DocumentRevision:
        """Store a new revision or return the original observation."""
        existing = self._revisions.get(revision.revision_id)
        if existing is not None:
            return existing

        self._revisions[revision.revision_id] = revision
        self._histories.setdefault(revision.doc_id, []).append(revision)
        return revision

    def get(self, revision_id: str) -> DocumentRevision:
        return self._revisions[revision_id]

    def history(self, doc_id: str) -> tuple[DocumentRevision, ...]:
        """Return an immutable snapshot in registration order."""
        return tuple(self._histories.get(doc_id, ()))

    def __len__(self) -> int:
        return len(self._revisions)

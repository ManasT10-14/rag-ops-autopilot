"""File-backed storage for immutable document revisions."""

import json
import sqlite3
from pathlib import Path

from ragops.models import DocumentRevision


class SQLiteRevisionRegistry:
    """Retain unique revisions and their registration history across restarts."""

    def __init__(self, path: str | Path) -> None:
        self._connection = sqlite3.connect(
            path,
            autocommit=sqlite3.LEGACY_TRANSACTION_CONTROL,
            isolation_level=None,
        )
        self._connection.row_factory = sqlite3.Row
        try:
            self._connection.execute("PRAGMA foreign_keys = ON")
            with self._connection:
                self._connection.execute("BEGIN IMMEDIATE")
                self._connection.execute("""
                    CREATE TABLE IF NOT EXISTS documents (
                        doc_id TEXT PRIMARY KEY NOT NULL
                    )
                """)
                self._connection.execute("""
                    CREATE TABLE IF NOT EXISTS revisions (
                        registration_order INTEGER PRIMARY KEY,
                        revision_id TEXT NOT NULL UNIQUE,
                        doc_id TEXT NOT NULL REFERENCES documents(doc_id),
                        content_hash TEXT NOT NULL,
                        text TEXT NOT NULL,
                        valid_from TEXT,
                        valid_to TEXT,
                        observed_at TEXT NOT NULL,
                        scope TEXT NOT NULL,
                        source_id TEXT NOT NULL,
                        owner TEXT NOT NULL,
                        authority TEXT NOT NULL,
                        authorized INTEGER NOT NULL CHECK (authorized IN (0, 1)),
                        supersedes_json TEXT NOT NULL
                    )
                """)
                self._connection.execute("""
                    CREATE INDEX IF NOT EXISTS revisions_document_order
                    ON revisions (doc_id, registration_order)
                """)
        except BaseException:
            self._connection.close()
            raise

    def register(self, revision: DocumentRevision) -> DocumentRevision:
        """Commit a new revision or return the original observation."""
        with self._connection:
            # Serialize writes so another connection cannot race duplicate registration.
            self._connection.execute("BEGIN IMMEDIATE")
            self._connection.execute(
                "INSERT INTO documents (doc_id) VALUES (?) ON CONFLICT (doc_id) DO NOTHING",
                (revision.doc_id,),
            )
            self._connection.execute(
                """
                INSERT INTO revisions (
                    revision_id, doc_id, content_hash, text, valid_from,
                    valid_to, observed_at, scope, source_id, owner, authority,
                    authorized, supersedes_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT (revision_id) DO NOTHING
                """,
                (
                    revision.revision_id,
                    revision.doc_id,
                    revision.content_hash,
                    revision.text,
                    revision.valid_from,
                    revision.valid_to,
                    revision.observed_at,
                    revision.scope,
                    revision.source_id,
                    revision.owner,
                    revision.authority,
                    int(revision.authorized),
                    json.dumps(revision.supersedes, ensure_ascii=False),
                ),
            )
            return self.get(revision.revision_id)

    def get(self, revision_id: str) -> DocumentRevision:
        row = self._connection.execute(
            "SELECT * FROM revisions WHERE revision_id = ?", (revision_id,)
        ).fetchone()
        if row is None:
            raise KeyError(revision_id)
        return self._read_revision(row)

    def history(self, doc_id: str) -> tuple[DocumentRevision, ...]:
        """Return an immutable snapshot in the original registration order."""
        rows = self._connection.execute(
            "SELECT * FROM revisions WHERE doc_id = ? ORDER BY registration_order",
            (doc_id,),
        ).fetchall()
        return tuple(self._read_revision(row) for row in rows)

    def __len__(self) -> int:
        return self._connection.execute("SELECT COUNT(*) FROM revisions").fetchone()[0]

    def close(self) -> None:
        """Release the database connection after committed work."""
        self._connection.close()

    @staticmethod
    def _read_revision(row: sqlite3.Row) -> DocumentRevision:
        supersedes = json.loads(row["supersedes_json"])
        if not isinstance(supersedes, list):
            raise ValueError("Stored supersession references must be a JSON array.")
        if row["authorized"] not in (0, 1):
            raise ValueError("Stored authorization must be zero or one.")

        revision = DocumentRevision(
            doc_id=row["doc_id"],
            text=row["text"],
            valid_from=row["valid_from"],
            valid_to=row["valid_to"],
            observed_at=row["observed_at"],
            scope=row["scope"],
            source_id=row["source_id"],
            owner=row["owner"],
            authority=row["authority"],
            authorized=bool(row["authorized"]),
            supersedes=tuple(supersedes),
        )
        if revision.revision_id != row["revision_id"] or revision.content_hash != row["content_hash"]:
            raise ValueError("Stored revision identity or content hash does not match its fields.")
        return revision

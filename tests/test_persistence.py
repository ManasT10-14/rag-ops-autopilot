from contextlib import closing
from dataclasses import FrozenInstanceError, replace
import sqlite3

import pytest

from ragops.models import DocumentRevision
from ragops.resolver import resolve_eligibility
from ragops.sqlite_registry import SQLiteRevisionRegistry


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


@pytest.fixture
def database_path(tmp_path):
    return tmp_path / "pilot.sqlite3"


@pytest.fixture
def open_registry(database_path):
    def open_storage():
        return closing(SQLiteRevisionRegistry(database_path))

    return open_storage


def test_reopen_preserves_history_and_original_observation(open_registry, r1, r2):
    duplicate = replace(r1, observed_at="2026-11-12")

    with open_registry() as registry:
        assert registry.register(r1) == r1
        assert len(registry) == 1
        assert registry.register(duplicate) == r1
        assert len(registry) == 1
        assert registry.register(r2) == r2
        assert len(registry) == 2

    with open_registry() as registry:
        assert len(registry) == 2
        assert registry.history(r1.doc_id) == (r1, r2)
        assert registry.get(r1.revision_id) == r1
        assert registry.get(r2.revision_id) == r2
        assert registry.register(duplicate).observed_at == "2026-01-01"
        assert len(registry) == 2
        assert registry.history(r1.doc_id) == (r1, r2)


@pytest.mark.parametrize("changes", [{"doc_id": "return-policy"}, {"scope": "India"}, {"authority": "regional-policy"}])
def test_identical_bytes_with_different_identity_remain_distinct(open_registry, r1, changes):
    distinct = replace(r1, **changes)
    assert distinct.content_hash == r1.content_hash
    assert distinct.revision_id != r1.revision_id

    with open_registry() as registry:
        registry.register(r1)
        registry.register(distinct)

    with open_registry() as registry:
        assert len(registry) == 2
        assert registry.get(r1.revision_id) == r1
        assert registry.get(distinct.revision_id) == distinct
        if distinct.doc_id == r1.doc_id:
            assert registry.history(r1.doc_id) == (r1, distinct)
        else:
            assert registry.history(r1.doc_id) == (r1,)
            assert registry.history(distinct.doc_id) == (distinct,)


def test_round_trip_preserves_exact_fields_and_registration_order(open_registry, r1, r2):
    revised = replace(
        r2,
        text="Réfund customer's ₹100\nSecond line.",
        valid_from=None,
        valid_to="2027-01-01",
        authorized=False,
        supersedes=(r2.revision_id, r1.revision_id),
    )

    with open_registry() as registry:
        registry.register(revised)
        registry.register(r2)
        registry.register(r1)

    with open_registry() as registry:
        assert registry.history(r1.doc_id) == (revised, r2, r1)
        stored = registry.get(revised.revision_id)
        assert stored == revised
        assert stored.content_hash == revised.content_hash
        assert stored.revision_id == revised.revision_id
        assert stored.authorized is False
        assert stored.supersedes == (r2.revision_id, r1.revision_id)
        assert isinstance(stored.supersedes, tuple)


def test_known_document_identity_survives_file_rename(open_registry, tmp_path, r1, r2):
    source = tmp_path / "refund.txt"
    source.write_text(r2.text, encoding="utf-8")

    with open_registry() as registry:
        registry.register(r1)
        registry.register(replace(r2, text=source.read_text(encoding="utf-8")))

    renamed = source.rename(tmp_path / "refund-renamed.txt")

    with open_registry() as registry:
        repeated = replace(r2, text=renamed.read_text(encoding="utf-8"), observed_at="2026-11-12")
        assert registry.register(repeated) == r2
        assert registry.history(r1.doc_id) == (r1, r2)
        assert len(registry) == 2


def test_reopened_records_and_history_are_immutable_snapshots(open_registry, r1, r2):
    with open_registry() as registry:
        registry.register(r1)

    with open_registry() as registry:
        history = registry.history(r1.doc_id)
        with pytest.raises(FrozenInstanceError):
            history[0].text = "Changed policy"
        with pytest.raises(TypeError):
            history[0] = r2
        registry.register(r2)
        assert history == (r1,)
        assert registry.history(r1.doc_id) == (r1, r2)


def test_unknown_document_and_revision(open_registry):
    with open_registry() as registry:
        assert registry.history("unknown-doc") == ()
        with pytest.raises(KeyError):
            registry.get("unknown-revision")


def test_open_connections_share_committed_revisions(open_registry, r1):
    with open_registry() as first, open_registry() as second:
        first.register(r1)
        assert second.register(replace(r1, observed_at="2026-11-12")) == r1
        assert len(first) == len(second) == 1


def test_resolver_uses_reopened_history(open_registry, r1, r2):
    with open_registry() as registry:
        registry.register(r1)
        registry.register(r2)

    with open_registry() as registry:
        history = registry.history(r1.doc_id)

    early = resolve_eligibility(history, "2026-11-10", "2026-10-31", "global")
    later = resolve_eligibility(history, "2026-11-10", "2026-11-12", "global")
    missing = resolve_eligibility(history, None, "2026-11-12", "global")
    assert (early.status, early.revision) == ("ELIGIBLE", r1)
    assert (later.status, later.revision) == ("ELIGIBLE", r2)
    assert (missing.status, missing.revision) == ("UNKNOWN", None)


def test_failed_insert_rolls_back_document_and_preserves_history(open_registry, database_path, r1, r2):
    with open_registry() as registry:
        registry.register(r1)

    # Introduce a controlled storage failure only inside this temporary database.
    with closing(sqlite3.connect(database_path)) as connection:
        connection.execute("""
            CREATE TRIGGER reject_revision BEFORE INSERT ON revisions
            WHEN NEW.doc_id = 'reject-policy'
            BEGIN
                SELECT RAISE(ABORT, 'test write failure');
            END
        """)
        connection.commit()

    with open_registry() as registry:
        with pytest.raises(sqlite3.IntegrityError, match="test write failure"):
            registry.register(replace(r1, doc_id="reject-policy"))
        assert registry.history(r1.doc_id) == (r1,)
        assert registry.history("reject-policy") == ()
        assert len(registry) == 1
        registry.register(r2)

    with open_registry() as registry:
        assert registry.history(r1.doc_id) == (r1, r2)

    with closing(sqlite3.connect(database_path)) as connection:
        assert connection.execute("SELECT doc_id FROM documents").fetchall() == [(r1.doc_id,)]


def test_corrupted_revision_is_rejected(open_registry, database_path, r1):
    with open_registry() as registry:
        registry.register(r1)

    # Simulate tampering in the disposable database, preserving the recorded hash.
    with closing(sqlite3.connect(database_path)) as connection:
        connection.execute(
            "UPDATE revisions SET text = ? WHERE revision_id = ?",
            ("Changed without a new revision", r1.revision_id),
        )
        connection.commit()

    with open_registry() as registry:
        with pytest.raises(ValueError, match="identity|hash"):
            registry.get(r1.revision_id)

"""Immutable knowledge records for the local RAGOps pilot."""

import json
from dataclasses import dataclass, field
from datetime import date
from hashlib import sha256


def _parse_date(name: str, value: str) -> date:
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a YYYY-MM-DD string")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as error:
        raise ValueError(f"{name} must be a valid YYYY-MM-DD date") from error
    if parsed.isoformat() != value:
        raise ValueError(f"{name} must use YYYY-MM-DD format")
    return parsed


@dataclass(frozen=True, slots=True)
class DocumentRevision:
    """One source revision with explicit validity and observation dates."""

    doc_id: str
    text: str
    valid_from: str | None
    valid_to: str | None
    observed_at: str
    scope: str
    source_id: str
    owner: str
    authority: str
    authorized: bool
    supersedes: tuple[str, ...] = ()
    content_hash: str = field(init=False)
    revision_id: str = field(init=False)

    def __post_init__(self) -> None:
        required_fields = {
            "doc_id": self.doc_id,
            "scope": self.scope,
            "source_id": self.source_id,
            "owner": self.owner,
            "authority": self.authority,
        }
        for name, value in required_fields.items():
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be a non-empty string")
        if not isinstance(self.text, str):
            raise TypeError("text must be a string")
        if not isinstance(self.authorized, bool):
            raise TypeError("authorized must be a bool")
        if not isinstance(self.supersedes, tuple) or any(
            not isinstance(ref, str) or not ref.strip() for ref in self.supersedes
        ):
            raise ValueError("supersedes must be a tuple of non-empty revision IDs")

        start = _parse_date("valid_from", self.valid_from) if self.valid_from is not None else None
        end = _parse_date("valid_to", self.valid_to) if self.valid_to is not None else None
        _parse_date("observed_at", self.observed_at)
        if start is not None and end is not None and end <= start:
            raise ValueError("valid_to must be later than valid_from")

        content_hash = sha256(self.text.encode("utf-8")).hexdigest()
        identity = {
            "doc_id": self.doc_id,
            "content_hash": content_hash,
            "valid_from": self.valid_from,
            "valid_to": self.valid_to,
            "scope": self.scope,
            "source_id": self.source_id,
            "owner": self.owner,
            "authority": self.authority,
            "authorized": self.authorized,
            "supersedes": self.supersedes,
        }
        encoded_identity = json.dumps(
            identity, sort_keys=True, separators=(",", ":"), ensure_ascii=False
        ).encode("utf-8")

        # A frozen dataclass can initialize computed fields during construction.
        object.__setattr__(self, "content_hash", content_hash)
        object.__setattr__(self, "revision_id", sha256(encoded_identity).hexdigest())

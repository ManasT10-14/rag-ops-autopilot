"""Source identities shared by runtime observations and evaluation manifests."""

from pathlib import Path

from ragops.snapshots import _canonical_digest


def source_version(*filenames: str) -> str:
    # Text mode normalizes platform line endings in this local source checkout.
    directory = Path(__file__).parent
    sources = {name: (directory / name).read_text(encoding="utf-8") for name in filenames}
    return _canonical_digest(sources)


REFERENCE_VERSION = source_version("models.py", "resolver.py", "retrieval.py")

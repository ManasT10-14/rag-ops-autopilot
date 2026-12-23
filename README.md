# RAGOps Autopilot

RAGOps Autopilot is a local learning project that uses synthetic NovaCart policies. Its deterministic reference pipeline preserves policy history, answers questions from applicable evidence and evaluates changes against reviewed expectations. Later milestones cover impact analysis, diagnosis and simulated repairs.

Use `ragops-dev` for the current development checkpoint and `main` for reviewed milestones. Development uses Python 3.15.3 and `uv`. From the repository root:

```sh
uv sync --locked
uv run --locked python -m pytest --version
uv run --locked python -m pytest -q
```

The `uv run --locked python -m ragops` command prints `LOCAL PILOT`. See the [development guide](docs/DEVELOPMENT.md) for laptop and phone setup and the [active milestone](docs/ACTIVE_MILESTONE.md) for the current ticket and acceptance examples.

## Current verified capabilities

- Immutable policy revisions and original observation dates, with deduplication and file-backed SQLite history.
- Explicit date, global scope, authorization and supersession checks before lexical passage ranking.
- Deterministic source quotations, exact citations, clarification and abstention for supported policy questions.
- Independent fact, citation and response-status evaluation against reviewed labels, with explicit failure and missing-result statuses.
- Frozen knowledge snapshots and versioned run manifests, replay, and legitimate-change, unchanged-pass, harmful-regression and inconclusive comparisons.

The [Week 2 review](docs/PROGRESS.md#d14-sign-off--22-december-2026) verified all 190 existing tests, nine visible NovaCart cases, deliberate failing controls and reproducible before/after comparisons.

## Known limitations

- Synthetic refund, warranty and gift-card duration clauses, global scope and complete caller-supplied histories. Retrieval and evaluation share eligibility rules.
- SQLite persists revisions. Snapshots and manifests are immutable in-memory objects with verified reconstruction from pinned members and reviewed cases. Source digests identify local implementations, with full environment replay still deferred.
- Visible teaching fixtures establish bounded local correctness. Real LLMs, external RAG applications and production performance are outside the current evidence.
- Impact selection, diagnosis, candidate repair and human-approved simulated release remain future milestones.

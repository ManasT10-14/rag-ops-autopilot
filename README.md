# RAGOps Autopilot

RAGOps Autopilot is a local learning project that uses synthetic NovaCart policies. The first milestone is a small Python CLI and an in-memory registry that preserves policy history. Given the same inputs, the pilot produces the same results, so we can check its behavior without external services. Later milestones cover diagnosing RAG application problems and reviewing simulated repairs.

Development uses Python 3.15.3 and `uv`. From the repository root:

```sh
uv sync --locked
uv run --locked python -m pytest --version
```

At this checkpoint, pytest is available and the application suite is pending. See the [development guide](docs/DEVELOPMENT.md) for laptop and phone setup and the [active milestone](docs/ACTIVE_MILESTONE.md) for the current ticket and acceptance examples.

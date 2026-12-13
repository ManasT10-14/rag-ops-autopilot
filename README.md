# RAGOps Autopilot

A deterministic local pilot for tracking policy revisions, diagnosing problems in a RAG application, and reviewing simulated repairs. The pilot uses synthetic NovaCart policies.

Development uses Python 3.15.3 and `uv`. From the repository root:

```sh
uv sync --locked
uv run --locked python -m pytest --version
```

At this checkpoint, pytest is available and the application suite is pending. See the [development guide](docs/DEVELOPMENT.md) for laptop and phone setup and the [active milestone](docs/ACTIVE_MILESTONE.md) for the next approved task.

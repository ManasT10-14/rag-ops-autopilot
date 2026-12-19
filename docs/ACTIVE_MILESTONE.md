# Active milestone — change this page as you progress

**Week:** 1 — Foundation (8–14 December 2026)
**Target:** a small local package and revision registry that preserves historical versions.
**Current ticket:** Day 4 — [D04: First tiny program and test](plans/WEEK_01.md#d04--day-4-first-tiny-program-and-test-11-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), and [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026)

## Today's ticket

- **Goal** Understand Python packages, the `__main__` entry point, assertions and pytest by tracing one small command from execution to output.
- **Deliverable** A minimal Python package and a pytest smoke test. Running `python -m ragops` from the repository root with the project interpreter prints `LOCAL PILOT` and exits successfully.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 4](RAGOps_28_Day_Codex_Ownership_Guide.md#day-4--first-tiny-program-and-test), [pytest getting started](https://docs.pytest.org/en/stable/getting-started.html), and accepted [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference). Follow the current Python/uv setup in [Development](DEVELOPMENT.md#shared-setup-and-checks). D04 is foundation work with no product feature or scenario ID claimed.
- **You do first (5–15 minutes)** In a scratch `learning_test.py` outside the project suite, type a `status()` function returning `"LOCAL PILOT"` and a `test_status()` function that asserts `status() == "LOCAL PILOT"`. Run the scratch test using the project interpreter with `-m pytest learning_test.py -q` from the scratch folder (use the interpreter's full path). Predict what happens if the assertion expects `"LIVE"`, try it, then restore the correct scratch assertion. Expect one pass for the correct expectation and one failure for the wrong expectation.
- **Ask Codex** Start with a read-only plan for the smallest package (`ragops/__init__.py`, `ragops/__main__.py`) and behavioral smoke test. Approve the plan, review the focused test and meaningful failure where practical, then separately approve implementation. Use the existing locked pytest dependency and ordinary Python. Defer the data model and registry to D05–D06. Database, network, RAG integration and release logic are outside D04.
- **Planned acceptance checks (after implementation, from the repo root)**
  - `.\.venv\Scripts\python.exe -m ragops` prints exactly `LOCAL PILOT` and exits with code 0.
  - Run the focused smoke test using `.\.venv\Scripts\python.exe -m pytest -q` followed by its reviewed test file path, then run `.\.venv\Scripts\python.exe -m pytest -q` for the full suite. Expect the CLI behavior to pass and at least one test to be collected.
  - Observe a meaningful assertion failure (for example, wrong status `LIVE`) and a correct pass using the scratch or reviewed failing test. An import error or zero collected tests cannot establish the intended failure or success. Preserve the reviewed project expectation.
  - Inspect `git diff` and new files, record actual commands, output, test counts and exit codes, and trace how `python -m ragops` reaches the status output. Use the [Development guide](DEVELOPMENT.md#shared-setup-and-checks) for the Linux equivalents if working in Cloud or Codespaces.
- **If blocked** Verify the working directory, project interpreter and import path, then fix only the minimal setup/package issue. Record the exact failing command and error if unresolved. The minimum is one working command and one behavioral test that I personally run.
- **Done when** I independently run the CLI and passing test, observe the meaningful failure, review the changed files, and explain the entry point and assertion. I sign off D04 after reviewing the evidence.

## Week 1 registry examples

Retained from the signed-off D03 ticket for later registry work (B04–B06, S02–S04).

1. Ingest R1 again with the same document ID, content, and relevant metadata. Expect the existing revision to be reused.
2. Ingest changed R2 under the same document ID. Expect a new revision with R1 still readable and unchanged.
3. Ingest identical content under two different document IDs. Expect both documents to keep their separate identities.
4. **Rename example (S04)** Rename a file while keeping its known logical document ID, content, and revision-defining metadata. Expect the existing revision to be reused and the full revision history to remain readable.

## Week 1 acceptance gate

- I can locate the correct repo and interpreter; a CLI and tests run locally.
- In the narrow pilot: R1 duplicate is idempotent, R2 creates a distinct immutable revision, same bytes in distinct logical docs do not merge, and old source stays readable.
- Feature context: B04–B06, B09–B10 (contract setup); scenarios S02–S04. Only claim the portion actually tested.
- If essentials are incomplete, keep the current ticket active. Optional work may wait.

## Update at the start of the next day (replace the current ticket, not this whole document)

- Week / dates:
- Current ticket ID + link to week file:
- Goal (one small behavior):
- Relevant feature/scenario IDs:
- My input, expected output and one negative case:
- Allowed change / out of scope:
- Evidence required:
- Blocker or decision:
- State (NOT_STARTED / IN_PROGRESS / PARTIAL / BLOCKED / DONE):

**Do not update future days in advance.** Week plan files are the pre-written schedule. This page tells Codex what it may work on right now. PROGRESS.md says what actually happened.

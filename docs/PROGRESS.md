# Progress — facts, not calendar promises

**Published main baseline** Manas pushed the initial project setup to `ManasT10-14/rag-ops-autopilot`. On 13 December 2026, local `main` and GitHub `main` were verified at commit `8738b83` (`Initial project setup`).
**Last signed-off ticket** [D05 — DONE](#d05-sign-off--19-december-2026).
**Last application test run** 19 December 2026, local Windows, `28 passed` (exit code 0).
**Next action** Start [D06 — Register revisions immutably](plans/WEEK_01.md#d06--day-6-register-revisions-immutably-13-dec-2026) after Manas selects it.

## Latest development checkpoint

- **Resume point** [D05 — Design core data model](ACTIVE_MILESTONE.md) is signed off. Once Manas selects D06, begin with the revision registry count predictions and the read-only implementation plan.
- **Implementation** The local package retains `ragops/__init__.py` with `status()`, `ragops/__main__.py` with the CLI entry point, and `tests/test_cli.py` with the behavioral smoke test. D05 adds `ragops/models.py` with immutable `DocumentRevision` records and `tests/test_models.py` with 27 cases covering stable hashes, distinct document and revision identities, semantic metadata, dates and immutability. The registry acceptance examples remain in the milestone. Registry and evaluations are pending.
- **D05 verification (19 December 2026)** On Python 3.15.3, `.\.venv\Scripts\python.exe -m pytest -q tests/test_models.py --tb=short` initially reported `26 failed, 1 passed` (exit 1) because computed identities were empty and malformed dates and mutable references were accepted. After the approved implementation, `.\.venv\Scripts\python.exe -m pytest -q tests/test_models.py` reported `27 passed in 0.15s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `28 passed in 0.26s` (both exit 0). A separate sample confirmed identical hashes with different document IDs or scopes, distinct revision IDs, R2's separate observation and effective dates, and rejection of `2026-02-30`. This verifies model portions of B04–B06, B09–B10 and prerequisites for S02–S04; registry history and deduplication will be tested in D06.
- **D05 sign-off verification (19 December 2026)** The focused model tests were rerun and reported `27 passed in 0.17s` (exit 0). The full suite was rerun and reported `28 passed in 0.41s` (exit 0). Manas reported successful independent pytest checks, completed the teach-back and authorized sign-off and the scoped local commit. See [D05 sign-off](#d05-sign-off--19-december-2026).
- **D05 checkpoint** The reviewed D05 work and sign-off are recorded in commit `eb227a0` (`feat: complete RAGOps D05 core data model`) on `ragops-dev`. Manas authorized publishing D05 and established that the day sign-off command authorizes both the scoped commit and its safe push. Follow [the sign-off procedure](../AGENTS.md#sign-off-the-day) and compare the local and published SHAs before switching devices. Owner scratch files are separate from the day commit.
- **Verification (19 December 2026)** The focused CLI smoke test initially ran the package successfully and failed its output assertion (`''` vs `LOCAL PILOT\n`, exit 1). After implementation, the CLI printed `LOCAL PILOT` (exit 0), and the focused and full pytest runs each reported `1 passed` (exit 0). Manas independently ran the CLI and full suite and reported the expected output and `1 passed in 0.67s`.
- **Verification (13–14 December 2026)** A fresh Windows clone installed the locked environment and reported Python 3.15.3 and pytest 9.2.0. `python -m pytest -q` collected zero tests (exit `5`). A local Git rehearsal recovered an unfinished checkpoint and rejected a divergent fast-forward. In Cloud Linux, `uv sync --locked --offline --check` verified the existing environment with no changes. Python reported 3.15.3 and pytest 9.2.0. `uv run --no-sync python -m pytest -q -p no:cacheprovider` collected zero tests (exit `5`).
- **Decisions and ownership** The [D01 product decisions](DECISIONS.md#d01--product-decisions-for-the-four-week-novacart-pilot) cover applicable refund answers, missing purchase dates and mandatory G1 gate evidence. Manas accepted [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference) and [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability) and completed the D03–D05 teach-backs. He previously deferred his D03 [learning log](LEARNING_LOG.md) entry.
- **Git** The signed-off D04 commit `da6967a` (`feat: complete RAGOps D04 status CLI and smoke test`) remains in the history of the shared development branch `ragops-dev`. The native GitHub branch rename and documentation/CI migration were published at `cd973d4` (`chore: rename development branch to ragops-dev`). Compare the latest local and published SHAs before resuming on another device.
- **Branch migration verification (19 December 2026)** The local and GitHub branches matched at `cd973d4`. A fresh clone ran the CLI and reported `1 passed`; separate standard-clone and single-branch-clone rehearsals fast-forwarded from the D03 checkpoint to the renamed branch with the correct upstream and matching SHAs. [GitHub Actions run 50493211141](https://github.com/ManasT10-14/rag-ops-autopilot/actions/runs/50493211141) succeeded on Ubuntu, with locked dependency setup, Python 3.15.3, pytest 9.2.0 and `1 passed`. The saved RAGOps Codex Cloud environment was reported ready and runnable with `main` as its configured starting ref. Select `ragops-dev` when starting the development task.
- **Open setup work** Verify any actual saved Codespace or existing Cloud task checkout when it is next opened. The Codespaces API returned HTTP 403 for the existing GitHub credential, and the existing Cloud task's checkout was not inspected. Follow the [branch migration procedure](DEVELOPMENT.md#existing-checkouts-after-the-branch-rename) to preserve local work and confirm the new upstream. See the [setup and handoff procedures](DEVELOPMENT.md).

| Week | Planned dates | Actual state | Evidence / blockers |
|---|---|---|---|
| W01 | 8–14 Dec 2026 | IN_PROGRESS | D01–D05 signed off. Week 1 gate pending. |
| W02 | 15–21 Dec 2026 | NOT_STARTED | — |
| W03 | 22–28 Dec 2026 | NOT_STARTED | — |
| W04 | 29 Dec 2026–4 Jan 2027 | NOT_STARTED | — |

## D01 sign-off — 13 December 2026

- **Status:** DONE. Manas wrote the four-week pilot scope and drew the policy source, RAG application, RAGOps, and human reviewer flow. Both were reviewed in chat. The three product decisions are recorded in [DECISIONS.md](DECISIONS.md).
- **Teach-back evidence:** Owner-reported score of 95/100. Manas independently predicted 30 days under R1 for November 9 and 14 days under R2 for November 10. He explained how to verify a missing index member and why skipping the mandatory G1 check keeps the candidate on `HOLD`.
- **Lesson:** Compare the expected policy snapshot with actual index membership to diagnose the missing passage. The release gate checks required evidence for the exact candidate independently of impact selection.
- **Application tests:** `NOT_RUN`. D01 was a product-scope and understanding check.
- **Next:** D02 workspace setup. Read-only preflight found Git 2.47.1.windows.1 and Python 3.11.4 in the starter workspace. Git found no repository, and the folder has no `.gitignore` or project virtual-environment interpreter.

## D02 sign-off — 13 December 2026

- **Status** DONE. Manas initialized Git and verified that `git rev-parse --show-toplevel` reports `C:\Users\offic\OneDrive\Desktop\rag-ops-autopilot`. Git reported version `2.47.1.windows.1`.
- **Ignore rules** Manas created `.gitignore` before `.venv`. `git check-ignore` confirmed rules for `.venv`, `.env`, secret files, Python caches, local databases and their sidecars, and generated local artifacts. `.env.example` and `docs/DECISIONS.md` remain eligible for tracking.
- **Python and pytest** Manas used `uv` 0.11.16 to create `.venv` and install pytest there. Running `.\.venv\Scripts\python.exe` reported its executable under the project’s `.venv` and Python `3.15.3`. Running `.\.venv\Scripts\python.exe -m pytest --version` reported `pytest 9.2.0`.
- **Teach-back** Manas correctly explained that `AM README.md` combines a staged addition with an unstaged edit. After the exercise, Git showed `?? README.md` and `!! .venv/`.
- **Application tests** `NOT_RUN`. The session verified workspace setup and preserved the Day 1 records. Week 1 acceptance remains pending.

## D03 sign-off — 14 December 2026

- **Status** DONE. Manas reviewed and approved the four D03 documentation changes and accepted [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference). The deterministic reference will remain useful for regression testing after real RAG integration.
- **Teach-back evidence** In the desk exercise, Manas predicted three revisions across two logical document IDs. He explained why reingestion and a rename reuse a revision and why identical bytes can belong to distinct documents. He also explained how the active milestone defines the current scope and how `AGENTS.md` and the progress log guide the session.
- **Verification** The milestone records all four registry acceptance examples. Application tests are `NOT_RUN`. The prior Cloud pytest command collected zero tests and exited with code 5. The Week 1 gate is pending.
- **Learning log** Manas deferred his own entry to a later session.
- **Next** When Manas selects D04, begin with the owner exercise and a read-only plan for the CLI smoke test.

## D04 sign-off — 19 December 2026

- **Status** DONE. Manas reported completing the scratch exercise, approved the test-first plan, reviewed the meaningful failing assertion and approved implementation. The scratch source was preserved outside the project suite.
- **Deliverable** `ragops/__init__.py`, `ragops/__main__.py`, and `tests/test_cli.py`. The CLI prints `LOCAL PILOT` using the existing Python 3.15.3 and pytest 9.2.0 setup.
- **Test-first evidence** `.\.venv\Scripts\python.exe -m pytest -q tests/test_cli.py` initially reported `1 failed` (exit 1) because the program exited successfully with empty stdout instead of the expected `LOCAL PILOT\n`. The reviewed assertion remained in place.
- **Passing checks** `.\.venv\Scripts\python.exe -m ragops` printed `LOCAL PILOT` (exit 0). The focused test and `.\.venv\Scripts\python.exe -m pytest -q` each reported `1 passed` (exit 0). Manas independently obtained `LOCAL PILOT` and `1 passed in 0.67s`.
- **Teach-back evidence** Manas explained that importing `ragops` defines the status function and that calling it returns `LOCAL PILOT`. He correctly identified the output assertion as the one that would fail if the status became `LIVE`.
- **Next** D05, core data model. The Week 1 registry gate remains pending.

## D05 sign-off — 19 December 2026

- **Status** DONE. Manas proposed and reviewed the frozen document revision model, approved implementation after the meaningful failing tests, reported passing independent pytest checks, completed the teach-back and authorized the scoped local commit.
- **Deliverable** `ragops/models.py`, `tests/test_models.py`, and accepted [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability). Stable SHA-256 fingerprints, deterministic revision identities, explicit dates and scope, and immutable supersession references are implemented with the Python standard library. Model portions of B04–B06, B09–B10 and prerequisites for S02–S04 were verified.
- **Test-first evidence** `.\.venv\Scripts\python.exe -m pytest -q tests/test_models.py --tb=short` initially reported `26 failed, 1 passed` (exit 1) because computed identities were empty and validation was missing. The reviewed test expectations remained in place.
- **Passing checks** At sign-off, `.\.venv\Scripts\python.exe -m pytest -q tests/test_models.py` reported `27 passed in 0.17s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `28 passed in 0.41s` (both exit 0). Manas independently reported passing pytest results without providing the terminal output or exact counts.
- **Teach-back evidence** Manas explained that identical text under another document ID has the same content hash and a distinct revision identity, that R2 is known on November 5 but only becomes effective on November 10, and that its supersession references must stay immutable. After discussion of explicit supersession, he correctly identified that R4's tuple contains only R2 if the owner declares supersession of R2 alone.
- **Lesson** The tuple preserves nested immutability, and explicit policy metadata determines supersession. Observation order alone cannot establish applicability or supersession.
- **Next** D06, in-memory immutable revision registry. Registry ingestion, historical lookup, deduplication and rename behavior remain pending. The Week 1 gate is pending.

## Daily entry (copy one each day, 5 minutes)

### D__ | Actual date: __
- Ticket status: NOT_STARTED / IN_PROGRESS / PARTIAL / BLOCKED / DONE
- What actually works:
- Relevant files or evidence (include exact spec portion if implemented):
- Commands run and actual result (or NOT_RUN + reason):
- What failed / remains:
- Commit ID (if reviewed and committed):
- Next smallest step / blocker:
- Week gate: pending / met / not met (only for review days)

When handing off, refresh the latest checkpoint above with the branch, last published base if useful, relevant code or files, actual test and evaluation results, bugs or unresolved questions, pending approval or teach-back, and the exact next action. Link to decisions and owner learning records. Identify the checkpoint commit by the published branch SHA after committing. Keep public notes focused on project facts.

## Status meanings

- DONE: the day's required output exists, I independently checked it, and I can explain it.
- PARTIAL: some behavior works, but a required check or understanding is missing.
- BLOCKED: a specific issue prevents progress; write the exact issue and next action.
- NOT_RUN: a test did not execute; it is not a pass.

The complete master backlog remains unchanged. A date passing is not evidence that a ticket is done. Never fill future entries with imagined results.

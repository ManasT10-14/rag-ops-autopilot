# Progress — facts, not calendar promises

**Published main baseline** Manas pushed the initial project setup to `ManasT10-14/rag-ops-autopilot`. On 13 December 2026, local `main` and GitHub `main` were verified at commit `8738b83` (`Initial project setup`).
**Last signed-off ticket** [D07 — DONE](#d07-sign-off--20-december-2026). Week 1 gate met.
**Last application test run** 20 December 2026, local Windows, `40 passed in 0.18s` (exit code 0).
**Next action** Select [D08 — Policy timeline by hand](plans/WEEK_02.md#d08--day-8-policy-timeline-by-hand-15-dec-2026) when Manas is ready for Week 2.

## Latest development checkpoint

- **Resume point** [D07 — Week 1 review](ACTIVE_MILESTONE.md) is signed off. The Week 1 acceptance gate is met. Once Manas selects D08, begin with his policy timeline and observation-cutoff owner exercise before proposing a resolver contract.
- **D07 verification (20 December 2026)** Python 3.15.3 resolved to the project `.venv`; the CLI printed `LOCAL PILOT` (exit 0). At sign-off the focused registry checks and full suite reported `12 passed in 0.10s` and `40 passed in 0.18s` (exit 0). Manas reported independent checks and registry counts `1, 1, 2, 3, 4`, completed the five-question teach-back, and authorized sign-off and publication. The read-only review found no essential defect in the supported registry operations. D07 changes documentation only. See the [D07 sign-off](#d07-sign-off--20-december-2026). The pre-sign-off local and remote development tips matched at `92d1552`.
- **Implementation** The local package retains the D04 CLI and its smoke test, the D05 immutable `DocumentRevision` model and 27 model tests, and now includes `ragops/registry.py` with `RevisionRegistry` and 12 cases in `tests/test_registry.py`. The registry uses a revision ID lookup and ordered document histories, reuses the original observation on duplicate registration, and returns immutable history snapshots. The registry acceptance examples remain in the milestone. Persistence, policy eligibility, retrieval and evaluations are pending.
- **D06 verification (19 December 2026)** The test-first run of `.\.venv\Scripts\python.exe -m pytest -q tests/test_registry.py --tb=short` reported `10 failed, 2 passed in 0.57s` (exit 1) against the minimal interface. After implementation, the unchanged focused suite reported `12 passed in 0.08s` and the full suite reported `40 passed in 0.29s`. At sign-off the focused and full checks reported `12 passed in 0.08s` and `40 passed in 0.24s` (both exit 0). Manas independently reported the expected command results and completed the teach-back. The [D06 sign-off](#d06-sign-off--19-december-2026) records the exact scope. The pre-sign-off local and remote development tips matched at `5c0f595`.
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
| W01 | 8–14 Dec 2026 | DONE | D01–D07 signed off. Week 1 gate met on 20 Dec 2026; CLI exit 0, 40 tests passed, owner review completed. |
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

## D06 sign-off — 19 December 2026

- **Status** DONE. Manas approved the two-dictionary registry design, reviewed the failing acceptance tests, approved implementation, reported the expected results of independent pytest checks, completed the teach-back and authorized the scoped commit and publication.
- **Deliverable** `ragops/registry.py` and `tests/test_registry.py`. The in-memory `RevisionRegistry` retains unique `DocumentRevision` records by revision ID, keeps a separate ordered history per logical document and returns tuple snapshots. It provides `register`, `get`, `history` and `len` with no new dependencies or changes to the D05 model.
- **Test-first evidence** `.\.venv\Scripts\python.exe -m pytest -q tests/test_registry.py --tb=short` initially reported `10 failed, 2 passed in 0.57s` (exit 1). The interface stored no revisions, could not retrieve R1 and returned the duplicate's later observation date. The two missing-record cases passed. The reviewed test file stayed unchanged through implementation.
- **Passing checks** At sign-off, `.\.venv\Scripts\python.exe -m pytest -q tests/test_registry.py` reported `12 passed in 0.08s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `40 passed in 0.24s` (both exit 0). Manas reported the expected independent results without supplying exact terminal counts. A separate executed example produced counts `1, 1, 2, 3, 3`, retrieved R1's 30-day text after R2 and preserved R1's original `2026-01-01` observation after reingestion.
- **Verified scope** Registry portions of B04–B06 and S02–S04: immutable historical lookup, deduplication of the same revision, distinct identities for identical bytes under different logical IDs or meaningful metadata, and a temporary-file rename with the existing logical/source IDs explicitly supplied. A matching filename and bytes under another document do not merge histories. The tests also cover immutable snapshots, registration order, `KeyError` for an unknown revision and empty history for an unknown document. Automatic identity discovery, section diffs, indexing, evaluation and persistence remain pending.
- **Teach-back evidence** Manas predicted all five registry counts, identified revision ID as the duplicate-check key with average O(1) dictionary lookup, explained why content alone is insufficient and why the original observation date is retained. After discussion of history versus supersession, he identified the collection's immutability as well as the frozen records. Returning the internal list would allow a caller to clear or reorder stored history.
- **Next** D07, Week 1 review. Verify the foundation against the Week 1 gate before progressing to dependent work.

## D07 sign-off — 20 December 2026

- **Status** DONE. Week 1 acceptance gate **MET**. Manas reported completing the independent CLI/test and implementation-inspection exercises, shared the new registry demonstration and confirmed completion of the owner exercise at sign-off. No application code, dependencies or tests changed on this review day.
- **Verification commands** From the repository root, `.\.venv\Scripts\python.exe --version` reported Python 3.15.3 and `sys.executable` resolved to the project interpreter. `.\.venv\Scripts\python.exe -m ragops` printed `LOCAL PILOT` (exit 0). During the review, `.\.venv\Scripts\python.exe -m pytest -q tests/test_registry.py` reported `12 passed in 0.06s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `40 passed in 0.19s`. The sign-off rerun reported `12 passed in 0.10s` and `40 passed in 0.18s` respectively (all exit 0).
- **Demo input and command** Codex independently reproduced the owner's five-registration exercise with a fresh registry: R1 (refund 30 days, effective and observed `2026-01-01`), a duplicate R1 (observed `2026-11-12`), R2 (refund 14 days, effective `2026-11-10`, observed `2026-11-01`, explicitly superseding R1), R3 (R2 text and metadata with `valid_from=2026-11-11`), and R4 (same text under `other-policy`, with a different source ID and no inherited supersession). Codex ran an inline Python script via PowerShell here-string piped into `.\.venv\Scripts\python.exe -`, constructing `DocumentRevision` values with `dataclasses.replace`, registering them in sequence and reading `len(registry)`, hashes and historical lookups.
- **Actual demo output** Registry counts `1, 1, 2, 3, 4`, equal R2/R3/R4 content hashes, four distinct revision IDs, and R1 still readable with its original 30-day text and `2026-01-01` observation. Deleting a returned tuple item raised `TypeError`; assigning to a frozen record raised `FrozenInstanceError`. Slicing the local history shortened it from three to two entries while stored history remained three. After registering another revision, the earlier snapshot still contained three entries and the fresh history contained four. The registry suite also verified rename with explicitly retained document/source IDs and no merge with unrelated matching bytes or filenames.
- **Critical review** No essential defect found in public `register`, `get` or `history` for the approved pilot contract. Manas initially reported a history mutation and clarified that he directly assigned to `registry._histories`. This bypasses the public API and can make the private storage inconsistent. The public immutability tests and direct demonstration passed (`ragops/registry.py:19–28`, `tests/test_registry.py:154–177`). No fix was required. The combined date-only metadata scenario was checked manually; model and registry tests cover identity changes and deduplication. Durable storage, automatic identity discovery and protection against arbitrary private-state mutation are outside the completed slice.
- **Ownership and reflection** Manas completed five teach-back questions, including corrections on explicitly declared supersession and immutable history snapshots. He explained original observation preservation, distinct document identities despite identical bytes, and why correct registration alone cannot establish refund-answer correctness. His stated learning weakness is persistence and his questions concerned append-only history and preserving the registry interface when storage changes. The separate [learning log](LEARNING_LOG.md) remains owner-written; his reflection was supplied in chat.
- **Verified scope** B04–B06, the B09–B10 model date contract, and narrow registry portions of S02–S04. The gate verifies local CLI/tests, idempotent registration, historical evidence, distinct logical identities and immutable returned snapshots. The pilot stores records in process memory; records disappear on restart. Temporal/scope eligibility, retrieval, evaluation, section diffs, indexing, persistence and external integration remain pending.
- **Next** D08, policy timeline by hand. Select the next ticket separately. Reconcile the owner's PostgreSQL/Docker preference with the existing SQLite plan at D10 before approving persistence work.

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

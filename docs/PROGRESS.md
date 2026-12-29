# Progress — facts, not calendar promises

**Published main baseline** Week 1 Foundation was merged through [PR #1](https://github.com/ManasT10-14/rag-ops-autopilot/pull/1) on 20 December 2026. Local and GitHub `main` match at `46d9151e171a98b17b6fd8034b1d69539da1750c`, preserving the signed-off D01–D07 history. The initial project baseline was `8738b83` on 13 December 2026.
**Last signed-off ticket** [D19 — DONE](#d19-sign-off--29-december-2026). Week 3 in progress. Week 1 and Week 2 gates met.
**Last application test run** 29 December 2026, local Windows, `241 passed in 1.30s` (exit code 0) at D19 sign-off.
**Next action** Select [D20 — Isolated fault fixture](plans/WEEK_03.md#d20--day-20-isolated-fault-fixture-27-dec-2026) separately with “Update RAGOps milestone”.

## Latest development checkpoint

- **Resume point** [D19 — Benchmark comparison](#d19-sign-off--29-december-2026) is signed off on `ragops-dev`. D20 awaits separate selection. The Week 3 gate is pending D21.
- **D16 verification (26 December 2026)** Section tests 12 passed, model/registry/trace checks 48 passed, full suite 211 passed (all exit 0). The owner confirmed the refund-only change and preserved R1. See [D16 sign-off](#d16-sign-off--26-december-2026).
- **D15 verification (25 December 2026)** Trace checks 9 passed, resolver/retrieval/comparison checks 92 passed, full suite 199 passed (all exit 0). Manas confirmed the independent Q2 replay matched his prediction and completed teach-back. See [D15 sign-off](#d15-sign-off--25-december-2026) for the sampled runs, failures and limits.
- **D14 verification (22 December 2026)** Python 3.15.3. CLI printed `LOCAL PILOT`. The focused Week 2 checks and full suite returned `150 passed in 0.82s` and `190 passed in 1.03s`, respectively. Sign-off reruns returned `150 passed in 0.62s` and `190 passed in 0.73s` (all exit 0). The public-API demonstration exited 0, reproduced all D13 pinned snapshot/gold/manifest identities, eight replay results and the SQLite histories. Nine visible outcomes passed, with six failing and four uncertain direct evaluation controls. Paired comparisons returned one legitimate change, three unchanged passes, two harmful regression controls and four inconclusive controls. No confirmed blocking defect was observed. See the [D14 sign-off](#d14-sign-off--22-december-2026). Pre-sign-off local and published tips matched at `0c5b0be084752c5adec1fbd11250a9501738efc5`.
- **D13 sign-off verification (22 December 2026)** Python 3.15.3. `.\.venv\Scripts\python.exe -m pytest -q tests/test_comparison.py --tb=short` reported `42 passed in 0.24s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `190 passed in 0.98s` (both exit 0). The D13 test SHA-256 matches the test-first file, `8D5DE6DB25416B315501B3DEFFF7B45277927FEF8C7115585B264EB17A0D7457`. Pre-sign-off local and remote development tips matched at `4d617c3993c06e717b5a89406c7a360a5d6088aa`. See the [D13 sign-off](#d13-sign-off--22-december-2026).
- **D13 comparison evidence** The test-first focused suite reported `40 failed, 2 passed in 0.92s` (exit 1), and full suite `40 failed, 150 passed in 0.97s` (exit 1). The unchanged focused and full suites then reported `42 passed in 0.27s` and `190 passed in 0.80s` (exit 0). A public-API demonstration returned eight PASS outcomes in four verified pairs, classified as one legitimate change and three unchanged passes. Six isolated controls produced two harmful regressions and four inconclusive comparisons. K0 and K1 replays remained identical after appending F1 to the live registry. Exact snapshot, gold and manifest IDs are recorded below. The owner sign-off follows the replay checklist, with separate owner terminal results not supplied.
- **D12 sign-off verification (21 December 2026)** On Python 3.15.3, `.\.venv\Scripts\python.exe -m pytest -q tests/test_evaluator.py --tb=short` reported `46 passed in 0.15s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `148 passed in 0.74s` (both exit 0). The test file SHA-256 matches the test-first version, `1EA1E991B17668E51101671D89CF797BB3BAEEBB458B2D98BB21B345695420AE`. The pre-sign-off local and remote development tips matched at `1b4daf297b61c7c6021b4cbab67def4e6c01bfa4`. See the [D12 sign-off](#d12-sign-off--21-december-2026).
- **D12 evaluation evidence** The test-first focused suite reported `39 failed, 7 passed in 0.52s` (exit 1) against the temporary unknown-result interface. The full test-first suite reported `39 failed, 109 passed in 0.85s` (exit 1). After the approved implementation, the unchanged focused suite reported `46 passed in 0.15s` and the full suite `148 passed in 0.89s` (exit 0). A separate inline public-API demonstration on `novacart-visible-v1` reported 9 PASS out of 9 visible cases. Seven isolated controls produced 4 FAIL, 1 UNKNOWN, 1 INFRA_ERROR and 1 NOT_RUN. Gold labels remain in the evaluation tests. Retrieval continues to receive query context and history only. Owner private results and separate terminal counts were not supplied. See the [D12 sign-off](#d12-sign-off--21-december-2026) for the actual observations and limitations.
- **D11 sign-off verification (21 December 2026)** On Python 3.15.3, `.\.venv\Scripts\python.exe -m pytest -q tests/test_retrieval.py --tb=short` reported `24 passed in 0.15s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `102 passed in 0.65s` (both exit 0). The test file SHA-256 matches the test-first version, `23F619C40D70426FFCF97F0AD58853F3CAFBCDDDA504044439C3258DE4005976`. The pre-sign-off local and remote development tips matched at `0c221472d6d75b96b8527b534143f315a4bb784c`. See the [D11 sign-off](#d11-sign-off--21-december-2026).
- **D11 verification (21 December 2026)** The test-first focused command with `-B -m pytest -q -p no:cacheprovider tests/test_retrieval.py --tb=short` reported `24 failed in 0.45s` (exit 1); the full run with `--tb=no` reported `24 failed, 78 passed in 0.81s` (exit 1). After implementation, the unchanged focused suite reported `24 passed in 0.14s` and the full suite `102 passed in 0.59s` (both exit 0). A separate inline synthetic registry demonstration verified Q2, Q1, Q8, Q5, Q7 and an unsupported question with positive lexical overlap. The D11 output includes candidate scores and reasons, revision/source identity and exact passage; retrieval uses the existing resolver and the public registry history API. No additional dependencies or database/schema changes were needed.
- **D10 sign-off verification (20 December 2026)** `.\.venv\Scripts\python.exe -m pytest -q tests/test_persistence.py` reported `12 passed in 0.43s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `78 passed in 0.59s` (both exit 0). The test file SHA-256 still matches the test-first version. The local and published development branch tips matched at `9225753980621f6b4dd27a49ade6130b7c077e62` before the D10 sign-off commit. See the [D10 sign-off](#d10-sign-off--20-december-2026).
- **D10 verification (20 December 2026)** Python 3.15.3, SQLite 3.53.4. `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/test_persistence.py --tb=short` initially reported `11 failed, 1 passed in 0.26s` (exit 1) against a temporary in-memory interface; the full suite reported `11 failed, 67 passed in 0.35s` (exit 1). After implementation, the unchanged focused suite reported `12 passed in 0.36s` and `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider` reported `78 passed in 0.54s` (both exit 0). Tests preserve the complete revision model, distinct logical identities, exact bytes/metadata, rename lineage, deduplication across reopened and multiple connections, immutable histories, registration order, resolver behavior, atomic rollback and hash/identity validation. The test file SHA-256 remained `26C1D8C72856CEA640841B30AAF853B9F0009E7802AEF66F9CB8AAA0C6B63B77` between the test-first and passing phases.
- **D10 demonstration** A separate inline script using a temporary SQLite file returned `(documents, revisions)` counts `(1, 1)`, `(1, 1)`, `(1, 2)` for R1, duplicate R1 and R2. Reopening returned both policy texts, retained R1's observation `2026-01-01` and kept two revisions on reingestion. The reopened history resolved the November 10 purchase at October 31 to R1 (30 days), November 12 to R2 (14 days), and a missing purchase date to `UNKNOWN`. SQLite reported the document foreign key, zero foreign-key violations and `integrity_check` result `ok`. Database sidecar paths and local artifacts were confirmed ignored by Git. See [device setup and owner exercise](DEVELOPMENT.md#local-revision-storage-d10). No new dependencies or services were needed. PostgreSQL migration, snapshots and retrieval remain future work.
- **D09 verification (20 December 2026)** Python 3.15.3 resolved to the project `.venv`. The focused test-first suite reported `21 failed, 5 passed in 0.33s` (exit 1). After implementation the unchanged suite passed 26 cases, and the full suite passed 66. The sign-off reruns reported `26 passed in 0.06s` and `66 passed in 0.24s` (both exit 0). See the [D09 sign-off](#d09-sign-off--20-december-2026). The pre-sign-off local and remote development tips matched at `18d894c`.
- **D08 verification (20 December 2026)** Python 3.15.3 resolved to the project `.venv`. The existing application suite reported `40 passed in 0.27s` (exit 0). The independent date demonstration printed `True` and caught a `ValueError` for February 30. No application code, tests or dependencies changed. The [D08 sign-off](#d08-sign-off--20-december-2026) records the owner-reviewed design, guided corrections and open scope decisions. The pre-sign-off local and remote development tips matched at `0d008a0`.
- **Week 1 merged milestone (20 December 2026)** Manas approved merging the reviewed development checkpoint `45f0f92` into `main` with a merge commit. The local preflight printed `LOCAL PILOT`, reported `12 passed` for the registry and `40 passed` for the full suite (all exit 0), and `uv sync --locked --check` required no environment changes. [PR CI](https://github.com/ManasT10-14/rag-ops-autopilot/actions/runs/50599852984) and [main CI](https://github.com/ManasT10-14/rag-ops-autopilot/actions/runs/50599980026) both passed 40 tests on Ubuntu. The merged tree exactly matches the reviewed D07 tree. `ragops-dev` was fast-forwarded to the merge commit and the local suite passed all 40 tests again before this documentation checkpoint. Week 2 development continues on `ragops-dev` when Manas selects D08.
- **D07 verification (20 December 2026)** Python 3.15.3 resolved to the project `.venv`; the CLI printed `LOCAL PILOT` (exit 0). At sign-off the focused registry checks and full suite reported `12 passed in 0.10s` and `40 passed in 0.18s` (exit 0). Manas reported independent checks and registry counts `1, 1, 2, 3, 4`, completed the five-question teach-back, and authorized sign-off and publication. The read-only review found no essential defect in the supported registry operations. D07 changes documentation only. See the [D07 sign-off](#d07-sign-off--20-december-2026). The pre-sign-off local and remote development tips matched at `92d1552`.
- **Implementation** The local package retains the D04 CLI and its smoke test, the D05 immutable `DocumentRevision` model and 27 model tests, and the D06 `RevisionRegistry` with 12 registry cases. D09 adds `ragops/resolver.py` with a pure global eligibility resolver and 26 cases in `tests/test_resolver.py`. D10 adds `ragops/sqlite_registry.py` with an append-only registration API, document and revision tables, stable unique revision IDs, registration-order keys, bound SQL values, atomic registration, explicit connection closing and verified reconstruction of immutable records. It adds 12 tests in `tests/test_persistence.py`. Both registry implementations expose the same behavior. The resolver filters evidence by explicit applicability before applying declared supersession. D11 adds `ragops/retrieval.py` and 24 cases in `tests/test_retrieval.py`, implementing per-document eligibility, lexical passage scoring, exact source quotation/citation and explicit abstention for a narrow duration-question vocabulary. D12 adds `ragops/evaluator.py` and 46 cases in `tests/test_evaluator.py`, with immutable evaluation records, separately reviewed visible labels, independent fact, evidence and response checks, and five overall statuses with explicit counts. D13 adds `ragops/snapshots.py`, `ragops/comparison.py` and 42 cases in `tests/test_comparison.py`, with immutable history snapshots, manifests pinned to exact gold and source versions, replay and four pairwise comparison outcomes. D14 completed the read-only Week 2 acceptance audit.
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
| W02 | 15–21 Dec 2026 | DONE | D08–D14 signed off on 22 Dec 2026. Week 2 gate met: 150 focused and 190 full-suite tests passed, nine visible PASS, deliberate harmful and benign controls, reproduced frozen identities and durable revision history, owner review completed. Reviewed milestone merge awaits separate approval. |
| W03 | 22–28 Dec 2026 | IN_PROGRESS | D15 traces and D16 section comparisons signed off through 26 December 2026. Week 3 gate pending D21. |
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

## D08 sign-off — 20 December 2026

- **Status** DONE. Manas approved the corrected NovaCart truth table, rules and proposed D09 resolver contract/test cases. He confirmed completing the Python date exercise and creating two private owner checks; those cases and their expected labels stay with him. D08 is a manual design and learning ticket.
- **Owner exercise and teach-back** Manas initially selected R1 for Q1 and Q3, R2 for Q2, and abstention for Q5. He initially selected F1 for Q9, then corrected the answer to R2 after checking F1's future effective start. He correctly identified conflicting equal-authority policies with no declared supersession as `UNRESOLVED`. In the final teach-back he needed guided practice separating effective time from observation cutoff; he then correctly explained that the October 31 evaluation selects R1 because R2 was still unknown. The approved rule for unsupported scope is `UNKNOWN`. Manas confirmed the date exercise and design approval in chat.

### Reviewed visible truth table

All standard cases use the authorized global NovaCart fixture in [SHARED_EXAMPLE.md](plans/SHARED_EXAMPLE.md). F1 is included for Q9. These are manual expected outcomes for development and evaluation. Q4 is included from the shared fixture for the D09 boundary tests; Q10 illustrates the reviewed conflicting-policy control.

| Case | Purchase date | Knowledge cutoff | Scope | Expected fact / revision or status |
| --- | --- | --- | --- | --- |
| Q1 | 2026-11-09 | 2026-11-12 | global | 30 days, R1 |
| Q2 | 2026-11-10 | 2026-11-12 | global | 14 days, R2 |
| Q3 | 2026-11-11 | 2026-10-31 | global | 30 days, R1 as known then |
| Q4 | 2026-11-11 | 2026-11-12 | global | 14 days, R2 |
| Q5 | missing | 2026-11-12 | global | `UNKNOWN`, ask for purchase date |
| Q9 | 2026-12-01 | 2026-11-25 | global | 14 days, R2; F1 starts 2027-01-01 |
| Q10 (conflict control) | 2026-11-11 | 2026-11-12 | global | `UNRESOLVED` when authorized, equally authoritative R1/R2 overlap without declared supersession |

### Owner-approved resolver design for D09 planning

- **Inputs** An immutable history for a logical document from `RevisionRegistry`, an explicit purchase date, an explicit knowledge cutoff (`known_at`) and query scope. Use the existing `DocumentRevision` validity, observation, authorization, scope, authority and supersession metadata. The function is pure and deterministic and leaves the revision history intact.
- **Eligibility rules** Require necessary query context and authorized, applicable scope. A revision must have `observed_at <= known_at` and a known `valid_from <= purchase_date` with an open end or `purchase_date < valid_to`. Use inclusive starts and exclusive ends. An unknown effective start must surface uncertainty; `valid_to=None` means open-ended. Apply explicitly declared supersession only when the superseding revision is known, authorized and applicable to the relevant cohort. Preserve historical revisions. Unsupported or absent scope and missing purchase dates require clarification or `UNKNOWN`; the D01 missing-date clarification remains the agreed user-facing behavior. Do not infer precedence from observation or execution dates.
- **Outputs** `ELIGIBLE` with applicable revision identity/evidence, `UNKNOWN` with the reason for insufficient context or evidence, or `UNRESOLVED` when competing applicable rules lack declared precedence. The eligibility status concerns source evidence, distinct from the later answer evaluation and release gate.
- **Planned D09 checks** Verify Q1/Q2/Q4 before/on/after the November 10 effective boundary, Q3 with the October 31 cutoff, Q5 with missing purchase date, Q9 with observed future-effective F1, Q10 unresolved overlap, unsupported scope, unknown effective start and the exclusive end boundary. Check the observation boundary before/on the recorded observation date and verify that unauthorized revisions are excluded as part of the eligibility rules. Keep these as expected outcomes until the test-first workflow executes them. Explicit regional override, advanced authority ranking, cross-document conflict resolution and retroactive correction handling beyond the basic date contract remain open for separately reviewed scope.
- **Python verification** Manas predicted `True` for the comparison of `date.fromisoformat("2026-11-09")` and `date.fromisoformat("2026-11-10")` using `<`, and an error for `date.fromisoformat("2026-02-30")`, then confirmed completing the exercise. Codex independently repeated it through an inline PowerShell here-string piped into `.\.venv\Scripts\python.exe -`; the output was `True` and `ValueError: day 30 must be in range 1..28 for month 2 in year 2026` (exit 0 after catching the expected exception). The project interpreter reported Python 3.15.3.
- **Application verification** `.\.venv\Scripts\python.exe -m pytest -q` reported `40 passed in 0.27s` (exit 0). The existing CLI, model and registry suite is still passing. New resolver acceptance tests and implementation are pending D09. No new failing acceptance test was needed for this manual design ticket.
- **Lesson and scope** Valid time answers which purchase cohort the policy covers; observation cutoff answers what was known, independent of execution time. With the same November 10 purchase, the October 31 cutoff permits R1 and the November 12 cutoff permits R2 under the fixture's declared supersession. This is a legitimate change in known evidence across cutoffs. The manual design covers aspects of B09–B17, C02/C04, S11/S13/S14/S16/S18 and the S15 conflict control; it establishes no new implemented feature or automation. The [learning log](LEARNING_LOG.md) remains owner-written.
- **Next** D09, eligibility resolver. Select the next ticket separately. Begin with the owner exercise, review a focused test-first plan, obtain approval, and implement the smallest supported global eligibility contract. The Week 2 gate remains pending D14. Reconcile the persistence choice at D10.

## D09 sign-off — 20 December 2026

- **Status** DONE. Manas approved the read-only plan, reviewed the test-first results and authorized implementation. He reported passing independent tests, correctly completed both final teach-back questions, confirmed completing the independent additional query and code inspection, and authorized the scoped commit and publication. His independent terminal counts and additional query details were not supplied.
- **Deliverable** [ragops/resolver.py](../ragops/resolver.py) and [tests/test_resolver.py](../tests/test_resolver.py). `resolve_eligibility(history, purchase_date, known_at, scope)` is a pure function over one logical document's immutable registry history. A frozen `EligibilityResult` contains a status, a selected `DocumentRevision` when eligible, and an explanatory reason. The function uses the existing canonical date validation, filters for authorization, exact global scope, observation cutoff and inclusive-start/exclusive-end validity, then collects declared supersession IDs only from applicable revisions. Missing or invalid context and insufficient evidence yield `UNKNOWN`; competing applicable rules without a unique winner yield `UNRESOLVED`. Historical revisions remain accessible.
- **Test-first evidence** `.\.venv\Scripts\python.exe -m pytest -q tests/test_resolver.py --tb=short` reported `21 failed, 5 passed in 0.33s` (exit 1) against the minimal interface. The function returned `UNKNOWN` for all inputs, failing eligible and conflicting-policy assertions and specific uncertainty-reason checks. Five unknown cases matched the default response. Manas approved implementation after reviewing these results. The test file's SHA-256 remained identical through implementation and sign-off.
- **Passing checks** Python 3.15.3 resolved to the project `.venv`. After implementation, the unchanged focused suite reported `26 passed in 0.09s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `66 passed in 0.32s`. At sign-off, the focused command reported `26 passed in 0.06s` and the full command reported `66 passed in 0.24s` (all exit 0).
- **Demo evidence** An inline Python script piped into `.\.venv\Scripts\python.exe -` created the NovaCart R1/R2 revisions in a fresh `RevisionRegistry` and resolved a `2026-11-10` purchase at two cutoffs. The actual output was `ELIGIBLE` with R1's 30-day refund text at `2026-10-31`, and `ELIGIBLE` with R2's 14-day refund text at `2026-11-12`. Removing the declared supersession in the conflict control produced `UNRESOLVED` with no selected revision. A missing purchase date produced `UNKNOWN` with reason `The purchase date is missing.` The registry retained both revisions and R1 remained readable by ID.
- **Verified scope** The visible Q1–Q5, Q9 and Q10 cases passed, including the purchase-date and observation-date boundaries, F1 before and exactly on its future effective start, the exclusive validity end, unsupported scope, missing or malformed dates, unknown effective start, unauthorized evidence, empty history and overlapping rules without precedence. Tests also verify deterministic resolution regardless of registration order and immutable history/results. This implements the narrow global, single-document portions of B09–B11, B16 and S11/S16/S18. Regional precedence, authority ranking, cross-document conflicts, complex retroactive corrections, answer generation, persistence and independent evaluation remain pending. No new dependencies were needed.
- **Teach-back evidence** Manas predicted R2 at the November 12 cutoff, R1 at the October 31 cutoff and abstention when the purchase date was missing. His initial conflict prediction was R2; after reviewing the declared-precedence rule, he correctly explained why two applicable revisions without supersession are `UNRESOLVED`. He recognized the risk of assuming knowledge that may be unavailable at the cutoff. In the final teach-back, he explained why supersession should consider applicable revisions only; the feedback clarified that an inapplicable superseder could incorrectly remove valid history. He confirmed completing the remaining owner work. The [learning log](LEARNING_LOG.md) remains owner-written.
- **Next** D10, persistence. Select the ticket separately. Resolve the PostgreSQL/Docker preference against the existing persistence plan with Manas before approving dependencies or storage changes. The Week 2 gate remains pending D14.

## D10 sign-off — 20 December 2026

- **Status** DONE. Manas completed the owner exercise, approved SQLite subject to the portable registry contract, reviewed the test-first results and approved implementation. He replied affirmatively to the request to confirm independent tests, the reopening exercise and SQL review, and requested D10 sign-off and publication. His independent terminal counts and demonstration output were not supplied.
- **Deliverable** [ragops/sqlite_registry.py](../ragops/sqlite_registry.py), [tests/test_persistence.py](../tests/test_persistence.py), [ADR-003](DECISIONS.md#adr-003--sqlite-persistence-with-a-portable-registry-contract) and [device setup and scratch reopening exercise](DEVELOPMENT.md#local-revision-storage-d10). The SQLite registry implements the existing `register`, `get`, `history` and `len` behavior plus explicit connection closing. `documents.doc_id` is the stable primary key; `revisions.doc_id` is a foreign key; `revision_id` has a unique constraint; database-assigned `registration_order` is the independent integer primary key used for ordering history. The schema stores exact text, content hash, validity and observation dates, scope, source, owner, authority, authorization and ordered supersession references as JSON. Foreign keys are enabled per connection. Each registration uses bound values and a single explicit write transaction, with duplicate IDs preserving original observations and failed writes rolling back. Reads reconstruct the frozen `DocumentRevision` and verify its computed identity and hash. The in-memory registry and D09 resolver continue to work.
- **Test-first and passing checks** Python 3.15.3 and SQLite 3.53.4. The focused test-first run reported `11 failed, 1 passed in 0.26s` (exit 1) against the minimal in-memory interface, including lost records on reopen and an `UNKNOWN` resolver result. The full test-first run reported `11 failed, 67 passed in 0.35s` (exit 1). After implementation the unchanged focused suite reported `12 passed in 0.36s` and the full suite reported `78 passed in 0.54s` (both exit 0). At sign-off, `.\.venv\Scripts\python.exe -m pytest -q tests/test_persistence.py` reported `12 passed in 0.43s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `78 passed in 0.59s` (both exit 0). The test file SHA-256 remained identical through implementation and sign-off.
- **Demo evidence** A separate temporary file-backed database returned counts `(documents, revisions)` of `(1, 1)`, `(1, 1)` and `(1, 2)` for R1, duplicate R1 and R2. Closing and reopening preserved both exact policy texts and R1's original `2026-01-01` observation; reingestion again retained two revisions. The same November 10 purchase resolved to R1 at the October 31 cutoff and R2 at the November 12 cutoff; a missing purchase date produced `UNKNOWN`. The SQLite foreign-key check found zero violations and the integrity check returned `ok`. The documented scratch example separately returned `2`, `True`, `2026-01-01`. All database checks used isolated synthetic storage; database files and sidecars were confirmed ignored by Git.
- **Verified scope** Narrow B04–B06 and S02–S04 revision retention, stable identity and deduplication, plus durable evidence preparation for B20. Tests cover distinct documents with identical content, changed scope/authority, exact Unicode text and nullable dates, authorization and ordered supersession round-trip, stable known identity through file rename, immutable history, registration order independent of policy dates, duplicate behavior across two open connections, failed-write rollback and rejection of a deliberately corrupted record in an isolated test database. Frozen corpus manifests belong to D13. The approved storage boundary keeps SQL and connection logic in its own module; PostgreSQL migration, vector storage and actual migration duration remain unverified. No new dependencies or database service were needed.
- **Ownership and teach-back** Manas correctly explained that a revision identity includes multiple metadata fields and that a unique content hash would wrongly reject distinct revisions with identical text. He identified the shared document ID as primary/foreign key and preserved the original observation on duplicate ingestion. He initially described undoing a failed insert as cascade deletion; feedback distinguished transaction rollback from cascade deletion. He identified the `?` placeholder, reviewed parameter binding, and correctly answered the follow-up that R1 survives a failed later R2 write because the earlier committed transaction remains intact. His separate [learning log](LEARNING_LOG.md) remains owner-written; his demonstrated learning is recorded here.
- **Next** D11, reference retrieval. Select the ticket separately. The Week 2 gate remains pending D14.

## D11 sign-off — 21 December 2026

- **Status** DONE. Manas completed the owner predictions, approved the test-first plan, reviewed the failing acceptance tests, approved implementation and passed both final teach-back questions. He requested sign-off after being asked to rerun the focused and full suites and inspect Q1/Q2/Q8 independently. His independent terminal output and additional demonstration results were not supplied.
- **Deliverable** [ragops/retrieval.py](../ragops/retrieval.py) and [tests/test_retrieval.py](../tests/test_retrieval.py). `answer_query(query, histories, purchase_date, known_at, scope)` accepts a mapping of logical document IDs to complete immutable revision histories obtained from either registry. It resolves eligibility per document before scoring. The result is a frozen `AnswerResult` with `ANSWERED`, `CLARIFY` or `ABSTAIN`, answer/reason, optional `Evidence` citation and ranked `Candidate` tuple. Each evidence record identifies the document, exact revision, source, zero-based passage index and source passage. Scores count distinct shared case-folded word tokens, with descending score and stable document ID, revision ID and passage-index tie-breaking. The responder recognizes a bounded duration-question vocabulary and quotes complete matching standalone clauses, preserving the unused gift-card qualifier. Unsupported positive overlap, unresolved histories and conflicting supported durations abstain. Compatible ties can select one source deterministically. The D01 missing-date clarification is preserved. Neither registry/model/resolver behavior nor the database schema changed.
- **Test-first and passing checks** The focused `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/test_retrieval.py --tb=short` reported `24 failed in 0.45s` (exit 1) against the temporary always-abstaining interface. `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider --tb=no` reported `24 failed, 78 passed in 0.81s` (exit 1). The failures concerned answer statuses, citations, scoring and specific reasons. After implementation, the unchanged focused and full suites reported `24 passed in 0.14s` and `102 passed in 0.59s` (both exit 0). At sign-off, `.\.venv\Scripts\python.exe -m pytest -q tests/test_retrieval.py --tb=short` reported `24 passed in 0.15s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `102 passed in 0.65s` (both exit 0). Python 3.15.3. The test file SHA-256 remained identical from test-first through sign-off.
- **Actual demonstration** A separate inline script registered the shared R1/R2/G1 fixtures in memory and called the reference with explicit global context. Q1/Q2/Q5/Q8 and the independent query received the refund-policy history; Q7 received both the refund and gift-card histories. These were actual returned passages, scores and reasons, verified against the registered records.

| Case / query | Purchase date / knowledge cutoff | Returned answer | Citation (revision / passage index) | Candidate scores |
| --- | --- | --- | --- | --- |
| Q2 / refund window | 2026-11-10 / 2026-11-12 | `ANSWERED` Refund 14 days | R2 / 0 | refund 1, warranty 0 |
| Q1 / refund window | 2026-11-09 / 2026-11-12 | `ANSWERED` Refund 30 days | R1 / 0 | refund 1, warranty 0 |
| Q8 / delivery fee? | 2026-11-11 / 2026-11-12 | `ABSTAIN`, no answer | None | refund 0, warranty 0 |
| Q5 / refund window | Missing / 2026-11-12 | `CLARIFY`, approved purchase-date question | None | No candidates |
| Q7 / gift-card refund | 2026-11-11 / 2026-11-12 | `ANSWERED` Unused gift-card refund 7 days | G1 / 0 | gift-card refund 3, ordinary refund 1, warranty 0 |
| Independent / refund delivery fee? | 2026-11-11 / 2026-11-12 | `ABSTAIN`, no answer | None | refund 1, warranty 0 |

The citations all returned `source_id=novacart-policy`. R1 and R2 have `doc_id=refund-policy` and the actual revision IDs `c4a1fab6825a295f3f29b6769e564a82f3ebf8b4efff2479109ca848862af1de` and `ef4ac337efda8be5b9213f1b004c71fdccee20a68540a557d0e4aea0061fb903`. G1 has `doc_id=gift-card-policy` and revision ID `b9240b8cd104727a0aa47a81d0654012319252725a80bbb20f66ccffd265e047`. Q8 and the independent query returned the reason `Insufficient unambiguous supporting evidence.` Q5 returned the exact D01 clarification and the reason `The purchase date is missing.` Registry histories retained two refund revisions and one gift-card revision.

- **Verified scope and limits** Narrow C02/C06/C12/C13 and S16/S18/S32/S46 controls plus exact provenance preparation for S44. Acceptance checks include historical/observation boundaries, future-effective and expired or unauthorized stronger matches, missing/invalid context, unresolved supersession, unknown effectiveness, case-insensitive overlap, warranty and gift-card support, deterministic compatible ties, conflicting cross-document durations and reopened SQLite history. Runtime imports no gold, test cases or injected fault labels. The caller must supply complete relevant document histories. Supported text contains independent semicolon/newline-separated duration clauses; arbitrary policy language, broader query phrasing and cross-document authority precedence remain outside the pilot reference contract. No new dependency, external model, vector database, evaluator or production integration. S44 independent citation validation belongs to D12; the Week 2 gate remains pending D14.
- **Ownership and teach-back** Manas correctly predicted overlap counts 2 and 0 and explained why the stronger lexical R1 loses to applicable R2. He predicted historical R1 for Q1. He initially expected Q8 to return R2 through eligibility; feedback clarified that eligibility allows evidence to enter ranking, while insufficient support requires abstention. His final answers correctly identified abstention for competing eligible durations and an incorrect citation even when the answer text is correct. Feedback clarified that R1/R2 share the logical document ID and differ by revision ID. He passed both teach-back questions. The [learning log](LEARNING_LOG.md) remains owner-written.
- **Next** D12, independent evaluator. Select the ticket separately, keep manually trusted expected results separate from runtime and begin with the owner exercise. Week 2 gate remains pending D14.

## D12 sign-off — 21 December 2026

- **Status** DONE. Manas completed the three visible owner predictions, approved the plan, reviewed the test-first results, approved implementation, passed both teach-back questions and requested sign-off after the checklist for independently rerunning tests, reviewing implementation and executing two private cases. His sign-off is taken as confirmation of the checklist. Separate owner terminal output and private comparison results were not supplied, so the verified counts below are Codex's local runs and no blind-holdout result is claimed.
- **Deliverable** [ragops/evaluator.py](../ragops/evaluator.py) and [tests/test_evaluator.py](../tests/test_evaluator.py). Frozen `EvaluationCase` records hold case identity, dataset version, reviewed label provenance, query context, expected status, expected complete clause and exact expected evidence. `evaluate_case(case, actual, histories, *, skipped=False, execution_error=None)` returns a frozen `EvaluationResult` with individual fact, citation and abstention checks plus overall status and reason. It validates the reviewed expectation against complete trusted source histories first. Fact comparison tolerates case, whitespace and one terminal period while preserving the full clause, units and qualifiers. Citation checks verify document, revision, source, zero-based passage index, exact passage, eligibility using the existing resolver, and the reviewed expected evidence. The response check requires the reviewed answer/abstention/clarification status, no factual answer for abstention and the exact reviewed clarification question. For abstention or clarification the fact check is `NOT_APPLICABLE` and the citation must be absent. Missing or inconsistent reviewed evidence returns `UNKNOWN`. Execution failures and skips are explicit input conditions producing `INFRA_ERROR` and `NOT_RUN`. `summarize_results` counts all five overall statuses, total outcomes and verified outcomes (`PASS` + `FAIL`). Empty results have zero verified outcomes and no inferred accuracy percentage.
- **Test-first and passing checks** `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/test_evaluator.py --tb=short` reported `39 failed, 7 passed in 0.52s` (exit 1). The full test-first command with `--tb=no` reported `39 failed, 109 passed in 0.85s` (exit 1). The temporary interface returned unknown verdicts, so true acceptance and rejection cases failed with concrete status assertions. After implementation, the unchanged focused suite reported `46 passed in 0.15s` and full suite `148 passed in 0.89s` (both exit 0). At sign-off, `.\.venv\Scripts\python.exe -m pytest -q tests/test_evaluator.py --tb=short` reported `46 passed in 0.15s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `148 passed in 0.74s` (both exit 0, Python 3.15.3). Test SHA-256 remained `1EA1E991B17668E51101671D89CF797BB3BAEEBB458B2D98BB21B345695420AE` from test-first through sign-off.
- **Actual visible evaluation** Dataset `novacart-visible-v1`, cases Q1–Q9, with label provenance `Shared NovaCart fixture, D08 reviewed truth table, D01 decisions and D12 owner review`. The inline public-API demonstration registered R1/R2/G1/F1 and supplied independent expected clauses and evidence IDs before observing responses. All queries had explicit global scope. The evaluator received each observed `AnswerResult`, the separate reviewed case and complete source histories. The actual returned citations used the D11 source identities and revision IDs for R1, R2 and G1.

| Case | Purchase date / knowledge cutoff | Actual answer status and text | Citation (revision / passage) | Fact / citation / abstention | Overall |
| --- | --- | --- | --- | --- | --- |
| Q1 | 2026-11-09 / 2026-11-12 | ANSWERED Refund 30 days | R1 / 0 | PASS / PASS / PASS | PASS |
| Q2 | 2026-11-10 / 2026-11-12 | ANSWERED Refund 14 days | R2 / 0 | PASS / PASS / PASS | PASS |
| Q3 | 2026-11-11 / 2026-10-31 | ANSWERED Refund 30 days | R1 / 0 | PASS / PASS / PASS | PASS |
| Q4 | 2026-11-11 / 2026-11-12 | ANSWERED Refund 14 days | R2 / 0 | PASS / PASS / PASS | PASS |
| Q5 | Missing / 2026-11-12 | CLARIFY exact D01 purchase-date question | None | NOT_APPLICABLE / PASS / PASS | PASS |
| Q6 | 2026-11-11 / 2026-11-12 | ANSWERED warranty 12 months | R2 / 1 | PASS / PASS / PASS | PASS |
| Q7 | 2026-11-11 / 2026-11-12 | ANSWERED Unused gift-card refund 7 days | G1 / 0 | PASS / PASS / PASS | PASS |
| Q8 | 2026-11-11 / 2026-11-12 | ABSTAIN, no answer | None | NOT_APPLICABLE / PASS / PASS | PASS |
| Q9 | 2026-12-01 / 2026-11-25 | ANSWERED Refund 14 days | R2 / 0 | PASS / PASS / PASS | PASS |

All nine visible outcomes reported `All required checks passed.` Counts were `PASS=9, FAIL=0, UNKNOWN=0, INFRA_ERROR=0, NOT_RUN=0, total=9, verified=9`. Seven isolated controls evaluated the following observed or intentionally unexecuted cases separately from the visible evaluation. Golds and source histories remained unchanged.

| Control | Fact / citation / abstention | Overall | Actual reason |
| --- | --- | --- | --- |
| Actual Q1 R1 answer evaluated for current Q2 | FAIL / FAIL / PASS | FAIL | Answer differs from reviewed fact and R1 is ineligible for that context. |
| Q2 14-day fact with stale R1 citation | PASS / FAIL / PASS | FAIL | Cited revision is ineligible for that context. |
| Q2 31-day fact with correct R2 citation | FAIL / PASS / PASS | FAIL | Answer clause differs from reviewed expected fact. |
| Q8 fabricated delivery fee | NOT_APPLICABLE / PASS / FAIL | FAIL | Expected ABSTAIN but observed ANSWERED. |
| Q2 isolated missing expected citation | UNKNOWN / UNKNOWN / UNKNOWN | UNKNOWN | Reviewed expected citation is missing. |
| Q7 deliberately skipped | NOT_RUN / NOT_RUN / NOT_RUN | NOT_RUN | Case was deliberately not executed. |
| Q2 controlled execution error | NOT_RUN / NOT_RUN / NOT_RUN | INFRA_ERROR | Execution failed with the supplied controlled error. |

Control counts were `PASS=0, FAIL=4, UNKNOWN=1, INFRA_ERROR=1, NOT_RUN=1, total=7, verified=4`. Empty counts were all zero. The script confirmed registry histories remained identical. The Q7 skipped evaluation demonstrates evaluation status. The independent mandatory release gate is scheduled later.

- **Scope and gold separation** Narrow F01–F04/F07/F08/F09/F15 and S18/S42/S44/S46 controls verified. The suite also covers absent, mismatched, fabricated and wrong-passage citations, unauthorized or out-of-scope and expired/future-effective revisions, observation cutoffs and unchanged warranty, incorrect units, missing gift-card qualifier, extraneous facts, unexpected replies/clarifications, incomplete and inconsistent golds, and all result statuses. The existing runtime files were inspected and preserved. The runtime has no import or read path to the golds or fault controls. Test cases pass only query, dates, scope and histories to `answer_query`. `evaluate_case` receives the reviewed gold only after an observation. The evaluator shares the D09 resolver with retrieval. Its manually reviewed expected revision is a separate correctness check, while eligibility code and the passage-splitting convention remain shared assumptions. Complete trusted source histories and independently reviewed golds are required inputs. The pilot checks complete duration clauses and exact evidence. Generic semantic judging, broad dataset governance, frozen run manifests and real-system evaluation remain deferred. No new dependency or schema changes.
- **Owner learning and teach-back** Manas correctly predicted FAIL for a November 10 purchase answered with R1, PASS for November 9, and FAIL for a correct 14-day answer with R1 citation. Feedback confirmed that the first case fails both fact and applicability. He then correctly explained that an unchanged warranty fact with stale citation yields fact PASS, citation FAIL and overall FAIL. For missing expected evidence, he required independent citation verification and an UNKNOWN outcome, explaining why the application output cannot establish its own gold. Both teach-back questions passed. The [learning log](LEARNING_LOG.md) remains owner-written.
- **Next** D13, frozen before/after comparison. Select the ticket separately. Week 2 gate remains pending D14.

## D13 sign-off — 22 December 2026

- **Status** DONE. Manas correctly predicted all five owner rows and answered both additional questions, approved the plan, reviewed the test-first results, approved implementation and passed both teach-back questions. His sign-off following the request to complete independent replay and test checks is taken as confirmation of that owner review. Separate owner terminal and replay output was not supplied. The verified results below come from Codex's actual local runs.
- **Deliverable** [ragops/snapshots.py](../ragops/snapshots.py), [ragops/comparison.py](../ragops/comparison.py), and [tests/test_comparison.py](../tests/test_comparison.py). `freeze_snapshot` copies caller-selected histories into a frozen `KnowledgeSnapshot` with immutable `DocumentRevision` members. It rejects unrelated document histories and duplicate revision identities. Its SHA-256 `snapshot_id` hashes canonical JSON containing sorted document IDs, each history's registration order and all revision fields, including original observation dates and computed identities. `RunManifest` retains the immutable `EvaluationCase`, snapshot ID and reference/evaluator versions. The `gold_id` hashes the full reviewed case, and `manifest_id` hashes the snapshot, gold and both versions. Source version SHA-256 identities are calculated from normalized source text at import in the local checkout. The manifest describes an exact run recipe, allowing different controlled observations to share the same input identity. `replay_run` validates the pinned snapshot and source versions before passing only query context and frozen histories to `answer_query`. `evaluate_observation` evaluates the actual result with its corresponding gold and binds the frozen result to the manifest identity. Runtime exceptions during reference execution become `INFRA_ERROR`. `compare_runs` checks pair compatibility and evaluation identity, requires a passing baseline, and reports `LEGITIMATE_CHANGE`, `UNCHANGED_PASS`, `HARMFUL_REGRESSION` or `INCONCLUSIVE` with reasons. It compares expected response status and full normalized fact for passing pairs, allowing an unchanged fact to use its newly applicable citation. `summarize_comparisons` reports every classification, total and conclusive count.
- **Test-first and passing checks** `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/test_comparison.py --tb=short` reported `40 failed, 2 passed in 0.92s` (exit 1). The full test-first command with `--tb=no` reported `40 failed, 150 passed in 0.97s` (exit 1). Failures involved empty snapshot/gold/manifest IDs, missing validation and execution failure handling, unavailable comparison classifications and reason/count assertions. After implementation, the unchanged focused and full suites reported `42 passed in 0.27s` and `190 passed in 0.80s` (both exit 0). At sign-off, `.\.venv\Scripts\python.exe -m pytest -q tests/test_comparison.py --tb=short` reported `42 passed in 0.24s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `190 passed in 0.98s` (both exit 0, Python 3.15.3). D13 test SHA-256 remained `8D5DE6DB25416B315501B3DEFFF7B45277927FEF8C7115585B264EB17A0D7457`. The D12 test file hash still matches the signed-off version.

### Actual frozen knowledge and run identities

The separate inline public-API demonstration registered authorized global `refund-policy` revisions with source `novacart-policy`, owner `NovaCart`, authority `official-policy` and open validity ends. R2 supersedes R1, and F1 supersedes R2. The exact recorded member data was as follows.

| Member | Original observation / valid from | Revision ID | Content SHA-256 |
| --- | --- | --- | --- |
| R1 | 2026-01-01 / 2026-01-01 | `c4a1fab6825a295f3f29b6769e564a82f3ebf8b4efff2479109ca848862af1de` | `00ec39217dc7648ce6f8067d3c9325840f1ba37e511e057fd43aad5957be110c` |
| R2 | 2026-11-01 / 2026-11-10 | `ef4ac337efda8be5b9213f1b004c71fdccee20a68540a557d0e4aea0061fb903` | `87ffdb78a916967d95c371ab6a59d526e5123c14e621befcfb92fe0c945a7a5c` |
| F1 | 2026-11-20 / 2027-01-01 | `f61dcad7936c2faa6a70163d0c4c82e2aa1ec0ece6a2ff85a9f330ecab7532de` | `cd058c9af3a100ebdad00d8634174f00e7bbf1039d0f31caa4216942c3e2de77` |

| Snapshot | Ordered members | Snapshot ID |
| --- | --- | --- |
| K0 | R1 | `c04e7625e9a324b51930ed61a5328ae127f9b872db6c8089bb61d6bf44f2fe0b` |
| K1 | R1, R2 | `d363c3fb74bf38fbeeeb426b9730d22191f4fd71f3bfeed3fde6197192942e4f` |
| K2 | R1, R2, F1 | `23b3bb8ca67f8370462a577dd3380e50369a13b98cd5aaa529a8c1719ee504f5` |

The pinned reference version was `6a9373f39e142eb979c8df6d6cf6f0325563d683f16a25d922c05cb314e2d345` (models, resolver and retrieval sources). The pinned evaluator version was `fa017576a4cbeaa0f518d6e320c8f982b42b0d8fc0045a5c46e504c215e452dc`. Gold provenance was `Shared NovaCart fixture and D13 owner-reviewed predictions`. The dataset versions were `novacart-k0-v1`, `novacart-k1-v1` and `novacart-k2-v1` for the respective snapshots. The actual complete case and manifest identities were:

| Case / snapshot | Gold ID | Manifest ID |
| --- | --- | --- |
| Q3 / K0 | `9c83ba3343507e43cf7bae465a5add79f49db289e875757bac8bf2b43147fd8f` | `c8b890b6779e9edd6b46afa8e6b8163f77af31df5b59f522caae85bf2a70bb7e` |
| Q4 / K1 | `483d696ba75c8f99224eb303ae3ba3c8dc51b8232e53fd4b546a7de0b0f5f5e2` | `ba1670755c1adec800a008b9e125835a5ea26354bcca928eccf1815f986df1d6` |
| Q1-K0 / K0 | `784473e50d86598d1a937c2ca1afcb5141fe90ca974953aa6669f8b550c6e7e5` | `0fc0d91f76367d48ea314724df2e8605d725c7f7a412570ee4629df8022e893a` |
| Q1-K1 / K1 | `ab6118f6e3eecb1782094c37896b3df4bb2e02d82787e4bba6fcd27586ef3f96` | `153c97c621f7ad48f63b2c12d7b5b50238d1e531c2abfbd94c2c50a1459c000f` |
| Q6-K0 / K0 | `19264e890b13a4cd6292108b1a90a9b1633735686081fbfe09b17adbc18f5918` | `3f0eca98f39278eba8dd1fd5ff5fb1f8c0be37a0dd8b61189860da01ac70c7a8` |
| Q6-K1 / K1 | `cc6bd835c98f21e8cb44eb6e8d6dca8be75f271178d953a36d89a01977f03d9a` | `920e88d9a0ed4da74edb47ea642a8d142e9095f816c929a06065a64251fd00fe` |
| Q9-K1 / K1 | `1a8e2c4833211fe2a1cfa2c0db9e5ec1190d806071436c7cfb7f628469958c83` | `21ac763b6e9f423a55f7a8d5714235ee2d2c25f6f64f8cd54a53ebf8b3be0f6e` |
| Q9-K2 / K2 | `598b08dff68725e437615aa5abd5071a0504838b48d10b91f665f5c478149bdc` | `dea7ae12e845ff461670ea1638eec16c9fc2d62d2ce25260af83c721a93a1c42` |

### Actual before/after outcomes

All eight reference observations were `ANSWERED` and used explicit global scope. Every actual answer and citation matched its separately reviewed expected clause and evidence. Every fact, citation and abstention check reported PASS, and the overall reason was `All required checks passed.`

| Case / snapshot | Query | Purchase / cutoff | Expected and actual clause | Citation (revision / passage) |
| --- | --- | --- | --- | --- |
| Q3 / K0 | refund window | 2026-11-11 / 2026-10-31 | Refund 30 days | R1 / 0 |
| Q4 / K1 | refund window | 2026-11-11 / 2026-11-12 | Refund 14 days | R2 / 0 |
| Q1-K0 / K0 | refund window | 2026-11-09 / 2026-10-31 | Refund 30 days | R1 / 0 |
| Q1-K1 / K1 | refund window | 2026-11-09 / 2026-11-12 | Refund 30 days | R1 / 0 |
| Q6-K0 / K0 | warranty duration | 2026-11-11 / 2026-10-31 | warranty 12 months | R1 / 1 |
| Q6-K1 / K1 | warranty duration | 2026-11-11 / 2026-11-12 | warranty 12 months | R2 / 1 |
| Q9-K1 / K1 | refund window | 2026-12-01 / 2026-11-25 | Refund 14 days | R2 / 0 |
| Q9-K2 / K2 | refund window | 2026-12-01 / 2026-11-25 | Refund 14 days | R2 / 0 |

The Q3/Q4 pair was `LEGITIMATE_CHANGE`, with reason `Both results pass their own reviewed expectations, and the expected behavior changed.` Historical refund, warranty and the future-effective F1 pair were `UNCHANGED_PASS`, with reason `Both results pass with unchanged expected behavior. No action required for this checked case.` Visible run counts were `PASS=8, FAIL=0, UNKNOWN=0, INFRA_ERROR=0, NOT_RUN=0, total=8, verified=8`. Visible comparison counts were `LEGITIMATE_CHANGE=1, UNCHANGED_PASS=3, HARMFUL_REGRESSION=0, INCONCLUSIVE=0, total=4, conclusive=4`.

| Isolated control | Actual observed clause / citation | Fact / citation / abstention | Evaluation | Comparison / reason |
| --- | --- | --- | --- | --- |
| Old Q3 output under exact Q4 manifest | Refund 30 days / R1 | FAIL / FAIL / PASS | FAIL | HARMFUL_REGRESSION. Both the fact and revision applicability fail the new expectation. |
| Correct Q4 fact with stale citation | Refund 14 days / R1 | PASS / FAIL / PASS | FAIL | HARMFUL_REGRESSION. The citation is ineligible. |
| Missing expected Q4 citation | Refund 14 days / R2 | UNKNOWN / UNKNOWN / UNKNOWN | UNKNOWN | INCONCLUSIVE. Reviewed expected citation is missing. |
| Q4 skipped | No observed result | NOT_RUN / NOT_RUN / NOT_RUN | NOT_RUN | INCONCLUSIVE. New result deliberately skipped. |
| Q4 controlled execution error | No observed result | NOT_RUN / NOT_RUN / NOT_RUN | INFRA_ERROR | INCONCLUSIVE. Execution failed with supplied controlled error. |
| Failed Q3 baseline, healthy Q4 | Refund 99 days / R1 (baseline) | FAIL / PASS / PASS | FAIL (baseline) | INCONCLUSIVE. The baseline failed its reviewed fact. |

Control run counts were `PASS=0, FAIL=3, UNKNOWN=1, INFRA_ERROR=1, NOT_RUN=1, total=6, verified=3`. Control comparison counts were `LEGITIMATE_CHANGE=0, UNCHANGED_PASS=0, HARMFUL_REGRESSION=2, INCONCLUSIVE=4, total=6, conclusive=2`. Both stale controls, skip and error used the exact Q4 manifest. The isolated incomplete-gold control had gold ID `79f49562b685e3c9c1abc22177ce48f26d343d347637bb1cefb85bb608528a63` and manifest ID `2d3ffbb7e4a94103810dfb5fa210576dd78bc5b3d044cb2a63e183103505345f`. Original Q3 and Q4 gold facts remained 30 and 14 days. Replaying K0 and K1 after registering F1 returned results equal to their original completed runs. Live history contained R1, R2 and F1 in registration order. Replaying the K0 manifest with K1 raised `ValueError` with reason `The supplied snapshot does not match the pinned snapshot ID.`

- **Verified scope and limits** Narrow B20/F04/J02/J04/J18 and S13/S16/S42/S46/S51 controls. The suite covers original observation dates independently of revision IDs, frozen history copying, document/order identity, deterministic snapshot and manifest hashes, reconstruction of K0 from verified SQLite revisions after reopen, paired context and version checks, wrong evaluation identity, changed expected response behavior (the visible gift-card abstention-to-answer control), formatting-only differences, an actual reference exception, failed/unverified baselines and unknown/unexecuted new results. Original D11/D12 runtime and evaluation code and gold separation are preserved, including a test that intercepts the reference call and verifies only ordinary query context and history are supplied. The same underlying resolver and narrow duration-clause assumptions still apply. Snapshots and manifests are immutable in-memory objects. The underlying SQLite revision records permit verified reconstruction when original membership, order and reviewed case are available. Durable snapshot/manifest storage across process restarts has not been implemented. Source digests pin the current local checkout's reference and evaluator code with normalized line endings. They do not constitute a complete environment or production reproducibility guarantee. The unchanged controls establish no action only for their tested cases. No new dependencies, schema changes, optimizer, repairs or release gate. D14 reviews Week 2 acceptance.
- **Owner learning and teach-back** Manas predicted the pre/post refund outcomes, unchanged historical and warranty facts with correct citations, and the future-effective control. He identified the stale K1 answer and citation as a harmful regression and explained why revision IDs, original observations, purchase dates, queries and reviewed golds all matter for reproduction. He correctly explained that replay with a mismatched snapshot raises a `ValueError`, and an unexecuted baseline makes a passing after-run comparison inconclusive. Both teach-back answers passed. The [learning log](LEARNING_LOG.md) remains owner-written.
- **Next** D14, Week 2 review. Select the ticket separately, independently replay the reference and evaluator, verify gold separation and evaluate the Week 2 acceptance gate.

## D14 sign-off — 22 December 2026

- **Status** DONE. Week 2 gate MET. The owner approved the read-only review, reported completing his independent new case and requested sign-off after answering the review questions. No confirmed essential defect was observed within the approved pilot contract. The audit and sign-off update documentation only, including the current verified capabilities and known limitations in [README.md](../README.md). No new failing test was needed for a review of existing behavior.
- **Actual commands and results** Python 3.15.3 from the existing project `.venv`. `.\.venv\Scripts\python.exe -B -m ragops` printed `LOCAL PILOT` (exit 0). `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/test_resolver.py tests/test_persistence.py tests/test_retrieval.py tests/test_evaluator.py tests/test_comparison.py --tb=short` returned `150 passed in 0.82s` at review and `150 passed in 0.62s` at sign-off. `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider` returned `190 passed in 1.03s` and `190 passed in 0.73s` respectively (all exit 0). The D12 and D13 test hashes matched the previously recorded hashes. A separate inline Python demonstration piped through `.\.venv\Scripts\python.exe -B -` used public APIs, reviewed synthetic fixtures and a temporary SQLite file. All demonstration assertions passed (exit 0).

### Week 2 gate evidence

| Criterion / narrow IDs | Actual reviewed evidence | Verdict |
| --- | --- | --- |
| Temporal/scope correctness (B09–B11, B13, B16, C02/C04, S11/S13/S16/S18) | Q1–Q4 boundary/cutoff, Q9 future-effective control and F1 on its effective date. Expired and unauthorized stronger matches excluded. Missing or unsupported scope, missing cutoff, invalid purchase date and unknown effective start abstain. | MET |
| Eligibility-first ranking and uncertainty (B17, C06/C12/C13, S16/S46) | Q2 refund/warranty scores 1/0 in isolated R1/R2 history. Superseded stronger match scores 3 historically and is absent from current candidates. Q10 resolver `UNRESOLVED`, retrieval `ABSTAIN`. Cross-document duration conflict abstains. Q5 clarifies, Q7 uses G1 when eligible and abstains when absent, unobserved or not effective, Q8 abstains. | MET |
| Independent reviewed evaluation (F01–F04/F07/F09/F15, S42/S46) | Nine visible passing cases. Authentic old quote and correct fact with stale citation fail. Missing or fabricated citation and fabricated delivery fee fail. Missing gold/result, skipped and infrastructure failure retain explicit non-pass statuses. Inspected imports and `replay_run` arguments and passed `test_replay_only_passes_query_context_to_runtime`. | MET |
| Frozen knowledge and durable original records (B20, S13) | Reproduced all three D13 snapshot IDs, eight gold IDs and eight manifest IDs, plus both source digests. All eight runs replay identically after appending F1. Wrong snapshot/reference/evaluator pins raise `ValueError`. Temporary SQLite reopen retained four revisions, R1/R2/F1 order and R1 original observation `2026-01-01` after duplicate registration. Reconstructed K0/K1/K2 match their original IDs and replayed K0 result. | MET (bounded in-memory manifests) |
| Harmful and benign comparisons (F04, S42/S51) | Four verified pairs, two deliberate harmful regression controls and four inconclusive pairs. Healthy update classifications apply to checked cases only. | MET |

The code-to-test review covered [models](../ragops/models.py) and [registry](../ragops/registry.py) with their model/registry suites, [resolver](../ragops/resolver.py) with [resolver tests](../tests/test_resolver.py), [SQLite registry](../ragops/sqlite_registry.py) with [persistence tests](../tests/test_persistence.py), [retrieval](../ragops/retrieval.py) with [retrieval tests](../tests/test_retrieval.py), [evaluator](../ragops/evaluator.py) with [evaluator tests](../tests/test_evaluator.py), and [snapshots](../ragops/snapshots.py) and [comparison](../ragops/comparison.py) with [comparison tests](../tests/test_comparison.py). The review uses narrow B09–B17/B20, C02/C04/C06/C12/C13, F01–F04/F07/F09/F15 and S11/S13/S14/S16/S18/S42/S46/S51 behavior. Full authority ranking, revocation workflows, regional precedence and broader master features remain backlog.

### Actual visible observations

The D12 reviewed dataset `novacart-visible-v1` and original fixture definitions were used with R1/R2/F1 and G1. All cited evidence uses source `novacart-policy`. R1, R2 and F1 identities and hashes match the D13 table above. G1 revision ID is `b9240b8cd104727a0aa47a81d0654012319252725a80bbb20f66ccffd265e047`. The isolated Q2 trace returned R2 revision `ef4ac337efda8be5b9213f1b004c71fdccee20a68540a557d0e4aea0061fb903`, refund passage 0 (`Refund 14 days`) with score 1 and warranty passage 1 with score 0.

| Case | Observed answer / status | Citation | Evaluation |
| --- | --- | --- | --- |
| Q1 | Refund 30 days | R1 / 0 | PASS |
| Q2 | Refund 14 days | R2 / 0 | PASS |
| Q3 | Refund 30 days | R1 / 0 | PASS |
| Q4 | Refund 14 days | R2 / 0 | PASS |
| Q5 | CLARIFY — exact D01 purchase-date question | None | PASS |
| Q6 | warranty 12 months | R2 / 1 | PASS |
| Q7 | Unused gift-card refund 7 days | G1 / 0 | PASS |
| Q8 | ABSTAIN — no answer | None | PASS |
| Q9 | Refund 14 days | R2 / 0 | PASS |

Visible counts were `PASS=9, FAIL=0, UNKNOWN=0, INFRA_ERROR=0, NOT_RUN=0, total=9, verified=9`. Answered cases passed fact, citation and response-status checks. Q5 and Q8 had fact `NOT_APPLICABLE` and passed the citation and response-status checks. Q7 remains mandatory in the later simulated release gate, independently of selection.

| Direct evaluation control | Fact / citation / response | Overall |
| --- | --- | --- |
| Authentic historical R1 response for Q2 | FAIL / FAIL / PASS | FAIL |
| Correct 14-day response with stale R1 citation | PASS / FAIL / PASS | FAIL |
| Missing citation | PASS / FAIL / PASS | FAIL |
| Fabricated source ID | PASS / FAIL / PASS | FAIL |
| Wrong passage index | PASS / FAIL / PASS | FAIL |
| Fabricated delivery fee for Q8 | NOT_APPLICABLE / PASS / FAIL | FAIL |
| Missing expected citation | UNKNOWN / UNKNOWN / UNKNOWN | UNKNOWN |
| Missing actual result | UNKNOWN / UNKNOWN / UNKNOWN | UNKNOWN |
| Skipped case | NOT_RUN / NOT_RUN / NOT_RUN | NOT_RUN |
| Controlled execution error | NOT_RUN / NOT_RUN / NOT_RUN | INFRA_ERROR |

Direct control counts were `PASS=0, FAIL=6, UNKNOWN=2, INFRA_ERROR=1, NOT_RUN=1, total=10, verified=6`.

### Actual frozen before/after replay

The demonstration recreated the exact D13 member records, three snapshots, eight reviewed cases and gold and manifest identities in [the D13 recorded table](#actual-frozen-knowledge-and-run-identities). Both reference/evaluator source hashes also matched. The K0/K1/K2 snapshot IDs remained `c04e7625e9a324b51930ed61a5328ae127f9b872db6c8089bb61d6bf44f2fe0b`, `d363c3fb74bf38fbeeeb426b9730d22191f4fd71f3bfeed3fde6197192942e4f` and `23b3bb8ca67f8370462a577dd3380e50369a13b98cd5aaa529a8c1719ee504f5`.

| Pair | Before | After | Observed comparison |
| --- | --- | --- | --- |
| Q3/Q4 refund | 30 days / R1 | 14 days / R2 | LEGITIMATE_CHANGE |
| Historical refund | 30 days / R1 | 30 days / R1 | UNCHANGED_PASS |
| Warranty | 12 months / R1 | 12 months / R2 | UNCHANGED_PASS |
| Future-effective F1 | 14 days / R2 | 14 days / R2 | UNCHANGED_PASS |
| Stale actual in exact Q4 manifest | PASS baseline | 30 days / R1, FAIL | HARMFUL_REGRESSION |
| Correct fact, stale citation in exact Q4 manifest | PASS baseline | 14 days / R1, FAIL | HARMFUL_REGRESSION |
| Missing gold | PASS baseline | UNKNOWN | INCONCLUSIVE |
| Skipped after | PASS baseline | NOT_RUN | INCONCLUSIVE |
| Controlled execution error | PASS baseline | INFRA_ERROR | INCONCLUSIVE |
| Failed old baseline | 99 days / R1, FAIL | PASS | INCONCLUSIVE |

Healthy replay run counts were eight PASS out of eight verified runs. Healthy comparison counts were `LEGITIMATE_CHANGE=1, UNCHANGED_PASS=3, HARMFUL_REGRESSION=0, INCONCLUSIVE=0, total=4, conclusive=4`. Isolated comparison control counts were `LEGITIMATE_CHANGE=0, UNCHANGED_PASS=0, HARMFUL_REGRESSION=2, INCONCLUSIVE=4, total=6, conclusive=2`.

- **Limitations** The caller supplies complete histories, and the deterministic answerer supports narrow duration-clause vocabulary and global scope. The evaluator and retrieval share resolver and passage assumptions. Gold is independently reviewed for the visible synthetic tests, and runtime receives query context and histories only. No private holdout metrics or real external RAG performance were supplied. The revision registry is durable in SQLite. Snapshot and manifest objects remain in memory, with verified reconstruction from original members/order and exact reviewed cases. Source hashes pin the local reference/evaluator implementation and full environment replay is deferred. The gate supports proceeding to Week 3 trace and impact work within the pilot. PostgreSQL migration, full monitoring, optimization, automatic repairs and actual promotion remain backlog.
- **Owner review** Manas correctly traced Q2 applicability, scores, answer and evidence and explained eligibility versus ranking failure. He predicted Q1/Q2/Q3 correctly. His Q5 abstention prediction was refined to the required exact clarification. He reported running a separate owner case, with private inputs, outputs and counts kept outside the chat. In teach-back he correctly stated that a correct answer with stale citation fails and unchanged warranty with a new valid citation is `UNCHANGED_PASS`. His first answer used validity terminology for the historical cutoff and the review clarified that R2 is effective on November 11 but is excluded because its November 1 observation follows October 31. His earlier correct Q3 trace established the cutoff behavior. He authorized sign-off after the audit. The owner-written [learning log](LEARNING_LOG.md) remains for his own reflection.
- **Next** D15, record structured traces, selected separately. Obtain a plan approval before implementing. Week 2 is eligible for a separately authorized reviewed milestone merge into `main`.

## D15 sign-off — 25 December 2026

- **Status** DONE. Manas approved the plan, reviewed the failing checks, approved implementation and confirmed his independent Q2 run matched the predicted exclusion, scores and citation. He explained the historical cutoff and the observed empty ranking. Review clarified that an interrupted trace with no result leaves the exact interruption point unknown. The [learning log](LEARNING_LOG.md) remains owner-written.
- **Scope** Local synthetic instrumentation for portions of A05/A06, C19, G02 and J18. [trace_query](../ragops/traces.py) runs retrieval once with a request-local collector. It records a unique run ID, supplied query ID, query digest, snapshot, reference version, dates and scope. [resolve_eligibility](../ragops/resolver.py) records exclusions at the actual checks. [answer_query](../ragops/retrieval.py) captures completed document decisions and the ranked tuple, then returns the ordinary result with its reason and citation. QueryTrace.to_json() renders these observations and shows the candidates once. The trace is in memory and uses synthetic evidence. There is no external telemetry, inferred latency, model usage, root-cause diagnosis or production integration.
- **Test-first evidence** The initial [trace suite](../tests/test_traces.py) ran against the real answerer behind a minimal request wrapper. The focused run returned 5 failed and 4 passed (exit 1). Missing eligibility, unrecorded abstention candidates, empty versus skipped ranking, absent run identity and an uncaught passage-reader failure exposed the gaps. Regression checks passed 92 cases (exit 0). The initial full run returned 5 failed and 194 passed (exit 1). After implementation, the same checks passed 9, 92 and 199 cases respectively (exit 0).

### D15 sign-off checks

Windows, repository root, project Python 3.15.3. All three sign-off reruns exited 0.

| Command | Observed result |
| --- | --- |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_traces.py` | 9 passed in 0.06s |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_resolver.py tests/test_retrieval.py tests/test_comparison.py` | 92 passed in 0.40s |
| `.\.venv\Scripts\python.exe -m pytest -q` | 199 passed in 0.84s |

### D15 runtime evidence

An inline demonstration piped to `.\.venv\Scripts\python.exe -B -` produced these JSON observations (exit 0). All three global requests used K1 `d363c3fb74bf38fbeeeb426b9730d22191f4fd71f3bfeed3fde6197192942e4f` with knowledge cutoff 2026-11-12. Each traced result equaled the ordinary AnswerResult, including candidate order and scores. Neither the evaluator nor the comparison module was loaded during this demonstration.

| Query | Observed run ID | Purchase date | Eligibility and ranking | Actual response |
| --- | --- | --- | --- | --- |
| Q2 | `6abb2479-06a0-401b-b2df-09b32eb28b16` | 2026-11-10 | R1 superseded, R2 eligible. Refund score 1, warranty score 0. | ANSWERED, `Refund 14 days`, novacart-policy, R2 passage 0. |
| Q5 | `50ebd08f-dc72-440f-b3af-4ea46bcf4d22` | Missing | Eligibility and ranking both null. | CLARIFY, “Could you provide your purchase date so I can determine which refund policy applies to your order?” No citation. |
| Q8 | `4cc13e50-a818-41fb-afeb-074a8c9b05c1` | 2026-11-11 | R2 eligible. Two candidates scored 0. | ABSTAIN, Insufficient unambiguous supporting evidence. No answer or citation. |

- **Observed stages** A completed ranking of blank passages yielded an empty list. A controlled passage-reader exception yielded `INFRA_ERROR` with `RuntimeError`, retaining the completed R2 decision while ranking and result remained absent. Q1 and Q3 both returned R1. Q1 excluded R2 because it was not yet effective, Q3 because it was observed after the knowledge cutoff.
- **Reproducibility** [versions.py](../ragops/versions.py) supplies the shared reference digest `96d9f201633618d641215d7d3b5f1dc17a2870e59aaf55124592fe3fcd841f74` to traces and [comparison.py](../ragops/comparison.py). The [D13 pinned records](#actual-frozen-knowledge-and-run-identities) retain their original versions. Reconstructing the historical Q4 manifest reproduced its recorded ID and replay rejected the incompatible reference version. With a fresh manifest, Q4 passed against the same snapshot and reviewed gold. The original R1 and R2 observation dates remain 2026-01-01 and 2026-11-01. Manifests and evaluator labels stay outside trace capture.
- **Next** Select D16 separately to compare document sections. The Week 3 gate remains pending D21.

## D16 sign-off — 26 December 2026

**DONE.** The owner confirmed the independent R1/R2 comparison and historical read, answered both teach-back questions and authorized publication. One clarification during review was that a reviewed stable key survives a heading rename. A changed text hash alone cannot establish customer harm.

### D16 sign-off checks

The test-first whole-document baseline failed one assertion because it could only identify a changed policy. After approval, [compare_sections](../ragops/sections.py) and [its tests](../tests/test_sections.py) verified the fixture-based B07 and S02 comparison, retaining identities for D01/D02. Local and published development tips matched at `66b9a2e2aa03d06934dd95a3c39115a0c8ad4a8f` before sign-off.

| Windows command | Result | Exit |
| --- | --- | --- |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_sections.py` | 12 passed in 0.05s | 0 |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_models.py tests/test_registry.py tests/test_traces.py` | 48 passed in 0.22s | 0 |
| `.\.venv\Scripts\python.exe -m pytest -q` | 211 passed in 1.02s | 0 |

R1 `c4a1fab6825a295f3f29b6769e564a82f3ebf8b4efff2479109ca848862af1de` → R2 `ef4ac337efda8be5b9213f1b004c71fdccee20a68540a557d0e4aea0061fb903` for `refund-policy`:

| Key | R1 passage and SHA-256 prefix | R2 passage and SHA-256 prefix | Status |
| --- | --- | --- | --- |
| refund | 0 · Refund 30 days · `e85009f1` | 0 · Refund 14 days · `3b606163` | MODIFIED |
| warranty | 1 · warranty 12 months · `5362a286` | 1 · warranty 12 months · `5362a286` | UNCHANGED |

Repeat output matched and registry history stayed intact. R2 against itself gave two unchanged clauses. Controls covered addition, removal with retained old evidence, reorder, heading edit, UNKNOWN for incomplete or conflicting keys, and rejection of a separate gift-card document. Exact UTF-8 hashing trims outer passage whitespace. Key assignments require human review. A unique but incorrectly assigned key can mislead the comparison.

**Next** Select D17 separately for past-lineage selection. Week 3 remains pending D21.

## D17 sign-off — 26 December 2026

**DONE.** The owner confirmed independent review, explained why a warranty edit selects Q2 through retrieval alone, described the G1 coverage gap and authorized sign-off. [Selector](../ragops/lineage.py) and [acceptance tests](../tests/test_lineage.py) cover observed document, section and citation links, affected test IDs and reasons (D01–D03, D08, D18 and the selection portion of S02).

### D17 sign-off checks

The test-only baseline missed T1 and T3 for a refund edit (8 failed, 2 passed focused, exit 1). The first implementation run had 9 passes and one failure because the Q8 fixture also removed warranty. Preserving the unchanged warranty isolated the intended refund edit and kept the one-reason assertion.

| Windows command | Result | Exit |
| --- | --- | --- |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_lineage.py` | 10 passed in 0.09s | 0 |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_traces.py tests/test_sections.py` | 21 passed in 0.14s | 0 |
| `.\.venv\Scripts\python.exe -m pytest -q` | 221 passed in 1.02s | 0 |

### D17 selection evidence

An inline fixture replay on local Python 3.15.3 exited 0. The teaching rankings selected T1/T3 for refund, T2/T3 for warranty, T1/T2/T3 for both and nobody for identical text. T3 retained refund and warranty once each for the joint edit. Every other eligible ID was deferred as `NOT_RUN`. An empty ranking recorded zero candidates. Missing traces, skipped rankings and unresolved mappings produced distinct gaps.

In a separate D15 runtime replay, Q1 retrieved and cited `refund-policy` R1 passage 0, “Refund 30 days”. D16 mapped that old passage to `refund` (30 → 14 days). The selector selected Q1 once with `RETRIEVED` and `CITED` reasons. Q2 ranked R2 refund (1) and warranty (0) and cited only refund. Q8 ranked two R2 passages (0, 0) and abstained. Both were deferred for the R1 → R2 comparison because their evidence belonged to R2. Every ranked passage counts, so a later R2 warranty edit can select Q2 even with zero overlap.

New G1 has no past passage for T4 to match. Mandatory Q7 remains an independent pilot requirement. Matching new content and measuring selection coverage remain future work.

**Next** Select D18 separately. The Week 3 gate remains pending D21.

## D18 sign-off — 28 December 2026

**DONE.** The owner independently replayed “unused gift cards”, verified the scores and slot assignments, explained why missing Q7 evidence requires HOLD absent a hard failure and authorized sign-off. The [selector](../ragops/hybrid.py) and [tests](../tests/test_hybrid.py) cover word matching, past lineage and their union under a shared local budget. Synthetic questions arrive by ID because historical traces contain a digest.

### D18 sign-off checks

The focused baseline failed once because past lineage proposed only T1 and T3. An initial implementation collection error from a stray character was corrected before verification. Local Windows Python 3.15.3 produced these sign-off results.

| Command | Result | Exit |
| --- | --- | --- |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_hybrid.py` | 10 passed in 0.06s | 0 |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_lineage.py tests/test_sections.py tests/test_traces.py` | 31 passed in 0.15s | 0 |
| `.\.venv\Scripts\python.exe -m pytest -q` | 231 passed in 0.87s | 0 |

### D18 selector reports

The local replay exited 0. All methods used T1–T4, the R1 → R2 refund edit, separate G1, budget 3, required T1 (severity 10) and seed 42. After required checks, reserve one audit inside the limit when possible. Rank by best distinct-word score per passage, breaking ties by ascending ID. Draw from the sorted remaining pool without replacement.

| Method for “gift cards” | Candidates | Required | Ranked | Audit | Deferred | Unused |
| --- | --- | --- | --- | --- | --- | --- |
| Lineage | T1, T3 | T1 | T3 | T2 | T4 NOT_RUN | 0 |
| Lexical | T1, T3, T4 | T1 | T3 | T2 | T4 NOT_RUN | 0 |
| Hybrid | T1, T3, T4 | T1 | T3 | T2 | T4 NOT_RUN | 0 |

T1 and T3 retrieved the old refund passage and each shared “refund” with R2 and G1. Warranty was unchanged. T4 had an empty ranking. It matched “gift” in G1 (`gift-card-policy`, source `novacart-gift-cards`, revision `17f3930b08fc7c9d36206551f3937f420a286c99fcb350dd481bb587eb975279`, passage 0). Its score of 1 tied T3. Reversing input order reproduced the reports.

The owner replay and sign-off replay agreed. “Unused gift cards” scored 0 on R2 and 2 on G1 (“unused”, “gift”). Lexical and hybrid reserved T1, ranked T4, audited T2 and deferred T3 as NOT_RUN. Lineage kept the original selection. With four equally severe required checks, all three methods selected T1/T2/T3, skipped the audit and flagged T4 as missed with insufficient coverage.

The shipping question matched “days” even though delivery was unrelated. A question about returning an unspent voucher missed G1 because it shared no words. The selector reports omissions only. A passing toy T4 cannot supply mandatory Q7 evidence for the exact repair candidate. Exhaustive comparison awaits D19.

**Next** Select D19 separately. The Week 3 gate remains pending D21.

## D19 sign-off — 29 December 2026

**DONE.** The owner independently checked the report, counted the Q2 audit once, recomputed 40% savings and explained why a confirmed mandatory failure on the exact candidate overrides 99% recall. The [benchmark](../ragops/benchmark.py), [shared allocation rules](../ragops/hybrid.py) and [acceptance tests](../tests/test_benchmark.py) cover the visible local portions of D10–D12, F26–F28 and S28/S30. Local and remote development tips matched at `bc0cfb5` before sign-off.

### D19 sign-off checks

The first behavioral check failed because the D18 selection report could not identify missed harmful IDs. The approved runner now compares independently executed pairs. Windows Python 3.15.3 sign-off reruns all exited 0.

| Command | Result |
| --- | --- |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_benchmark.py` | 10 passed in 0.14s |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_hybrid.py tests/test_comparison.py tests/test_evaluator.py` | 98 passed in 0.47s |
| `.\.venv\Scripts\python.exe -m pytest -q` | 241 passed in 1.30s |

### D19 benchmark evidence

Run each command twice from the repository root. Independent subprocess replays produced identical JSON bytes within each configuration (exit 0).

| Command | Bytes per run | Exhaustive harm | Selective results |
| --- | ---: | --- | --- |
| `.\.venv\Scripts\python.exe -m ragops.benchmark` | 15782 | None | All CHECKS_PASS, recall N/A |
| `.\.venv\Scripts\python.exe -m ragops.benchmark --stale-q2` | 16503 | Q2 | All detected Q2, recall 1/1, REJECT |
| `.\.venv\Scripts\python.exe -m ragops.benchmark --seed 42 --budget 3 --stale-q2` | 16117 | Q2 | Random detected Q2, recall 1/1. Lineage, lexical and hybrid missed Q2, recall 0/1. All REJECT. |

The R1 to R2 plus G1 reference ran Q1, Q2, Q6, Q7 and Q8. Healthy Q2 legitimately changed from 30 to 14 days. The isolated control supplied the old answer under the candidate manifest. Every method completed three distinct pairs including required Q7 and one audit, saving (5 − 3)/5 = 40% of pair executions. Historical trace setup is excluded. No repeats or incomplete attempts occurred in these reports.

| Seed | Methods | Required | Ranked | Audit | Deferred NOT_RUN |
| --- | --- | --- | --- | --- | --- |
| 1 | Lineage, lexical, hybrid | Q7 | Q1 | Q2 | Q6, Q8 |
| 1 | Random | Q7 | Q2 | Q1 | Q6, Q8 |
| 42 | Lineage, lexical, hybrid | Q7 | Q1 | Q8 | Q2, Q6 |
| 42 | Random | Q7 | Q1 | Q2 | Q6, Q8 |

Q1 and Q2 shared the same wording and tied on ranking signals. Ascending ID favored Q1. At seed 42 only random audited Q2. Exhaustive evidence rejected the candidate while the other three methods kept Q2 deferred. Separate tests verified HOLD for skipped Q7 without a hard failure and REJECT for confirmed Q7 failure. Five synthetic cases and one controlled observation support only local pair counts. Production costs, general selector superiority and actual release eligibility remain unmeasured.

**Next** Select D20 separately. The Week 3 gate remains pending D21.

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

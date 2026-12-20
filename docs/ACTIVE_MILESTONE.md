# Active milestone — change this page as you progress

**Week:** 1 — Foundation (8–14 December 2026)
**Target:** a small local package and revision registry that preserves historical versions.
**Current ticket:** Day 7 — [D07: Week 1 review](plans/WEEK_01.md#d07--day-7-week-1-review-14-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026), [D06 — DONE](PROGRESS.md#d06-sign-off--19-december-2026), and [D07 — DONE](PROGRESS.md#d07-sign-off--20-december-2026)

## Today's ticket

- **Goal** Independently verify the Week 1 foundation and explain how the CLI, data model, registry and tests work together.
- **Deliverable** A short Week 1 review and demo record containing the actual input, command, output, limitations and explicit gate result. D07 starts with review and ownership checks, with no new feature implementation.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 7](RAGOps_28_Day_Codex_Ownership_Guide.md#day-7--week-one-review-and-catch-up), [D06 sign-off](PROGRESS.md#d06-sign-off--19-december-2026), accepted [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference) and [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability), and [NovaCart knowledge](plans/SHARED_EXAMPLE.md#knowledge). Review B04–B06 and S02–S04 in the [master problem statement](RAGOps_Autopilot_2.0_Master_Problem_Statement.md), with B09–B10 limited to the D05 date contract. The latest recorded D06 checks are 12 focused and 40 full tests passed; the Week 1 gate still requires my review.
- **You do first (5–15 minutes)** Without Codex explaining first, run the planned local checks below, inspect the recent commit (`git show --stat HEAD`) and working diff, and locate the duplicate check in [registry.py](../ragops/registry.py) and revision identity calculation in [models.py](../ragops/models.py). Draw the flow between them, predict a new registry input beyond the visible tests and try it. Write one learning weakness and two questions I still have.
- **Suggested new prediction (if I need a starting point)** In an empty registry, register R1 and R2, then create a revision with R2's text and a changed explicit `valid_from` of `2026-11-11`. Predict the total count, content hash equality, revision ID and what historical lookup of R1/R2 returns before running it. Expected registry behavior is three separate revisions, equal content hashes for R2 and the new revision, distinct revision identities and unchanged historical records. Eligibility for order dates is deferred to Week 2.
- **Planned independent checks (from the repo root)**
  - `git rev-parse --show-toplevel`, `git status --short --branch`, `git rev-parse --short HEAD` and `git diff` to identify the repo and reviewed state. Preserve any owner scratch files.
  - `.\.venv\Scripts\python.exe --version` and `.\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"` to confirm Python 3.15.3 and the project interpreter. Use [Development](DEVELOPMENT.md#shared-setup-and-checks) for the Linux equivalents.
  - `.\.venv\Scripts\python.exe -m ragops` should print `LOCAL PILOT` and exit successfully. Run `.\.venv\Scripts\python.exe -m pytest -q`; the current baseline is 40 passing tests. Record actual results, counts and exit codes. Inspect [CLI](../tests/test_cli.py), [model](../tests/test_models.py) and [registry](../tests/test_registry.py) test coverage.
  - Manually demonstrate duplicate R1, changed R2, old R1 lookup, distinct documents with identical bytes, meaningful metadata changes and a rename using supplied stable IDs. Try mutating a returned record/history, and confirm the stored history is unchanged. Check against the [Week 1 acceptance gate](#week-1-acceptance-gate).
- **Ask Codex** Once I have performed my independent checks, start with a read-only critical review of the Week 1 code, tests and commits. Report confirmed defects ordered by severity with exact files/lines, reproductions and relevant test gaps. Mark hypotheses separately. Look for incorrect deduplication, mutable history, changed metadata, missing inputs and unnecessary complexity. Ask five short teach-back questions one at a time without giving the answers. Discuss confirmed issues before any narrow, separately approved fix and rerun. Persistence, resolver, retrieval, evaluation and integrations remain deferred.
- **Evidence and sign-off** Record the actual demo, full-suite output, review findings, any fixed or outstanding issue, and explicit Week 1 gate status in [PROGRESS.md](PROGRESS.md). I write my own reflection in [LEARNING_LOG.md](LEARNING_LOG.md). Report only the narrow feature/scenario portions demonstrated and record any fallbacks. Keep the week target and original planned dates distinct from actual review/sign-off dates.
- **If blocked** Keep D07 active, record the exact failing check or missing foundation and catch up before Week 2. Repeat the relevant identity/hash or immutability exercise if needed. Address confirmed essential defects one at a time through the normal approval workflow, then rerun the checks.
- **Done when** I independently run the CLI and tests, demonstrate the registry gate with a new input, explain document/revision identity, hash and immutable history, review the findings and record my reflection. The actual Week 1 gate is explicitly verified before I sign off D07 and select any dependent Week 2 work.
- **Sign-off (20 December 2026)** Manas completed the independent review, reported the new registry counts `1, 1, 2, 3, 4`, confirmed the owner exercise and completed all five teach-back questions with corrections where needed. The CLI printed `LOCAL PILOT` (exit 0), the registry suite reported `12 passed in 0.10s` and the full suite reported `40 passed in 0.18s` (both exit 0). The reported history mutation used direct access to private storage. Public history snapshots and frozen revisions passed the immutability checks. The Week 1 gate is **MET**. See [D07 sign-off](PROGRESS.md#d07-sign-off--20-december-2026) for the demo, review and scope limitations. D08 is next when Manas selects the new milestone.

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

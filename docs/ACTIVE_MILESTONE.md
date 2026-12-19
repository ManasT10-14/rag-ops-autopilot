# Active milestone — change this page as you progress

**Week:** 1 — Foundation (8–14 December 2026)
**Target:** a small local package and revision registry that preserves historical versions.
**Current ticket:** Day 6 — [D06: Register revisions immutably](plans/WEEK_01.md#d06--day-6-register-revisions-immutably-13-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026), and [D06 — DONE](PROGRESS.md#d06-sign-off--19-december-2026)

## Today's ticket

- **Goal** Understand idempotent registration and how an ordered history of immutable revisions preserves earlier policy evidence.
- **Deliverable** A small in-memory revision registry that registers existing `DocumentRevision` records, reuses an already registered revision, and allows a specific historical revision and a document's revision history to be read safely. Exact method names and storage structures belong to the reviewed design.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 6](RAGOps_28_Day_Codex_Ownership_Guide.md#day-6--implement-immutable-revision-registration), [NovaCart knowledge](plans/SHARED_EXAMPLE.md#knowledge), and accepted [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference) and [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability). Read B04–B06 and S02–S04 in the [master problem statement](RAGOps_Autopilot_2.0_Master_Problem_Statement.md). Reuse [models.py](../ragops/models.py) and its [D05 tests](../tests/test_models.py). D06 adds [registry.py](../ragops/registry.py) and [its acceptance tests](../tests/test_registry.py).
- **You do first (5–15 minutes)** Draw or simulate a dictionary mapping each logical document ID to its ordered revisions. Predict the number of stored records after registering R1, registering the same R1 again, registering changed R2, and adding `other-policy` with R1's identical text. Predict which record should be returned if R1 is registered again with a later `observed_at`. Sketch how you would retrieve R1 after R2 and explain where your duplicate check happens and its expected complexity.
- **Fixture details** R1 and R2 belong to `refund-policy`. R1 was observed and effective from `2026-01-01` and says refund 30 days. R2 was observed on `2026-11-01`, effective from `2026-11-10`, and says refund 14 days with explicitly declared supersession. Both preserve the same 12-month warranty. ADR-002 excludes `observed_at` and filename from revision identity and requires the original observation record to be preserved when a matching revision is reingested. Registration order does not establish eligibility or supersession.
- **Ask Codex** Start with a read-only plan for the simplest registry using the existing `DocumentRevision` and its computed `revision_id`. Define registration, lookup, history ordering and what callers receive. Explain the duplicate-check data structure and how a known logical/source ID survives a filename change, given that the model has no filename field. Keep the existing model contract, unless I explicitly approve a change. After plan approval, show focused tests and their meaningful failing results where practical, then wait for separate implementation approval. Implement only the in-memory registry. Defer persistence, date/scope eligibility, retrieval, evaluation, APIs and external RAG integration to later tickets.
- **Planned acceptance checks (after implementation)**
  - Register R1, then its duplicate, then R2 under `refund-policy`. Expect total stored revision counts of 1, 1 and 2. Re-registering a matching revision with a different observation date must reuse the stored revision and preserve its original observation date. Reading R1 by its revision ID after R2 must return the original text and metadata unchanged.
  - Add `other-policy` with the same bytes as R1. Expect three stored revisions across two logical documents. The equal content hash must not merge distinct document or revision identities.
  - In a separate R1 case, change meaningful metadata such as scope while keeping the bytes unchanged. Expect the same content hash and a new, separately retained revision according to ADR-002.
  - For a known logical document/source ID, simulate a filename rename with unchanged text and revision-defining metadata. Expect the same revision and intact history. An unrelated document must retain its own identity even if bytes or filenames match. Agree on how the test expresses rename within the existing model before implementation.
  - Try changing a revision or a history collection returned by the registry. The attempt must leave the original stored revision and complete history unchanged. Verify by looking up R1 again. Use explicit known IDs and existing model validation, and preserve observed dates, authority and supersession as supplied.
  - Run the reviewed registry test file using `.\.venv\Scripts\python.exe -m pytest -q` followed by its actual path, then run `.\.venv\Scripts\python.exe -m pytest -q` for the full suite from the repository root. Expect the registry cases and all existing D04/D05 tests to pass. Independently read R1 after R2. Inspect the diff and new files, record actual results and the narrow portions of B04–B06 and S02–S04 verified. Use [Development](DEVELOPMENT.md#shared-setup-and-checks) for Linux equivalents.
- **If blocked** Complete deduplication, changed revision registration, distinct document identity and immutable historical lookup first. Explicitly record any extra rename/metadata cases that require more design. Keep D06 active if these essential checks or history immutability are incomplete.
- **Done when** I can independently demonstrate the expected counts, retrieve R1 after R2, explain the duplicate check and why returned records or history cannot change stored evidence, and verify the focused and full test results. I use the day sign-off command after reviewing the evidence. Week 1 review remains D07.
- **Current checkpoint (19 December 2026)** Manas predicted counts `1, 1, 2, 3, 3`, approved the registry design and implementation after the test-first run of `10 failed, 2 passed` (exit 1), reported the expected independent test results, completed the teach-back and authorized sign-off. At sign-off the unchanged registry tests reported `12 passed` and the full suite reported `40 passed` (both exit 0). R1 remains readable after R2, duplicate registration preserves the first observation, and the history tuple protects the stored collection. See [D06 sign-off](PROGRESS.md#d06-sign-off--19-december-2026). D07 is next when selected. The Week 1 gate awaits that review.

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

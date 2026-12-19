# Active milestone — change this page as you progress

**Week:** 1 — Foundation (8–14 December 2026)
**Target:** a small local package and revision registry that preserves historical versions.
**Current ticket:** Day 5 — [D05: Design core data model](plans/WEEK_01.md#d05--day-5-design-core-data-model-12-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), and [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026)

## Today's ticket

- **Goal** Understand how a logical document ID, revision ID, SHA-256 content hash and immutable metadata represent one document's history.
- **Deliverable** A reviewed minimal Python document/revision data model and focused validation tests. The contract explicitly defines fields, allowed unknowns, immutable values and which semantic metadata participates in revision identity.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 5](RAGOps_28_Day_Codex_Ownership_Guide.md#day-5--design-the-core-data-model), [NovaCart knowledge example](plans/SHARED_EXAMPLE.md#knowledge), accepted [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference) and [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability), and B04–B06, B09–B10 and S02–S04 in the [master problem statement](RAGOps_Autopilot_2.0_Master_Problem_Statement.md). D05 prepares the identity, immutability and time contracts.
- **You do first (5–15 minutes)** In a scratch file, type a tiny dataclass containing `doc_id` and `text`. Create two records under `refund-policy` with text `30 days` and `14 days`. Use `hashlib.sha256(text.encode('utf-8')).hexdigest()` to calculate both fingerprints. Predict what happens when `30 days` is hashed again or belongs to a different logical document. Sketch `refund-policy` → R1, R2 and write two small JSON examples using the fixture below.
- **Fixture details** R1 was observed and effective from `2026-01-01`. R2 was observed on `2026-11-01`, is effective from `2026-11-10`, and explicitly supersedes R1 for that cohort. Sketch logical and revision IDs, text/hash, valid-from/valid-to, observed-at, explicit scope, source/owner and authority or supersession information as applicable. R1 and R2 remain separate historical records. The reviewed contract determines exact fields and how unknown or open-ended dates are represented.
- **Ask Codex** Start with a read-only plan comparing plain dicts, dataclasses and validation libraries. Recommend the simplest explicit model under ADR-001 and wait for my approval of the model contract or any new dependency. Define deterministic hash inputs, semantic revision metadata, valid and observation time, allowed unknowns and nested-data immutability. Review the design and proposed ADR-002 with me. After design approval, show focused acceptance tests and a meaningful failure where practical, then wait for separate implementation approval. Implement only the data model and validation. Defer registry ingestion, deduplication workflow and rename handling to D06, policy eligibility to later tickets, and database, retrieval, RAG or API work to their scheduled scope.
- **Current checkpoint (19 December 2026)** Manas approved the model and implementation after the initial focused test run reported `26 failed, 1 passed` (exit 1). `ragops/models.py` now validates the record and calculates both hashes. The unchanged focused suite reports `27 passed` (exit 0), and the full suite reports `28 passed` (exit 0). Manas reported passing independent pytest checks, completed the teach-back and authorized D05 sign-off. See the [D05 sign-off](PROGRESS.md#d05-sign-off--19-december-2026). D06 is next when selected; the Week 1 gate remains pending.
- **Planned acceptance checks (after implementation)**
  - Construct valid R1 and R2 records with the same logical document ID, distinct revision identities for changed content, the expected explicit dates and a stable content fingerprint. The same input bytes produce the same hash. Equal bytes under different logical document IDs keep distinct document identities.
  - Review a same-bytes case with changed revision-defining metadata (such as effective date or scope). The content hash stays equal, and the model must distinguish the material metadata change according to the reviewed identity contract.
  - Reject a malformed date such as `2026-02-30`. Missing required scope or dates must follow the reviewed validation or explicit unknown policy. Never default a missing effective date to today's date. Keep valid time separate from when the record was observed, with inclusive start and exclusive end for known intervals.
  - Verify immutability, including any nested metadata retained by the model. An attempted mutation must leave the original record intact. Actual historical registration and deduplication are tested in D06.
  - From the repo root, run the focused model tests with `.\.venv\Scripts\python.exe -m pytest -q` followed by the reviewed test file path, then the full suite with `.\.venv\Scripts\python.exe -m pytest -q`. Expect the reviewed model tests and existing D04 smoke test to pass. Use the [Development guide](DEVELOPMENT.md#shared-setup-and-checks) for Linux equivalents. Inspect the diff and new files, record actual commands, counts, output and exit codes, and document the portions of the feature IDs tested.
- **If blocked** Review the smallest plain-Python immutable record contract with explicit IDs, metadata, hashes and basic validation. Defer advanced validation as needed while retaining unknown date/scope semantics. Keep D05 active if the minimum contract and validation tests are unfinished.
- **Done when** I have reviewed the data model and its identity decision, independently checked valid and invalid inputs and the focused/full test results, and can explain document ID versus revision ID versus hash, valid versus observation time, and why nested data must preserve history. I sign off D05 after reviewing the evidence.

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

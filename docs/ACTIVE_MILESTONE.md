# Active milestone — change this page as you progress

**Week:** 1 — Foundation (8–14 December 2026)
**Target:** a small local package and revision registry that preserves historical versions.
**Current ticket:** Day 3 — [D03: Set Codex context](plans/WEEK_01.md#d03--day-3-set-codex-context-10-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), and [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026)

## Today's ticket

- **Goal** Give Codex enough context to work on the Week 1 revision registry and agree on what the registry should do.
- **Read first** `AGENTS.md`, `ADR-001` in `docs/DECISIONS.md`, and B04–B06 and S02–S04 in the master problem statement.
- **Write three acceptance examples in my own words**
  1. Ingest R1 again with the same document ID, content, and relevant metadata. Expect the existing revision to be reused.
  2. Ingest changed R2 under the same document ID. Expect a new revision with R1 still readable and unchanged.
  3. Ingest identical content under two different document IDs. Expect both documents to keep their separate identities.
- **Rename example (S04)** Rename a file while keeping its known logical document ID, content, and revision-defining metadata. Expect the existing revision to be reused and the full revision history to remain readable.
- **Ask Codex** Review the starter docs, propose a short update to the existing `README.md`, and check that Week 1 scope matches these examples. Keep D03 focused on documentation and expected behavior.
- **Done when** I can explain the difference between a document ID and a revision ID, why the pilot starts with a deterministic local setup, and what each example should prove. I have reviewed the README and Week 1 scope.
  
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

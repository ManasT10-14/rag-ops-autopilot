# Active milestone — change this page as you progress

**Week:** 2 — Correctness (15–21 December 2026)
**Target:** correct temporal/scope-aware reference pipeline, frozen knowledge and independently evaluated examples.
**Current ticket:** Day 9 — [D09: Eligibility resolver](plans/WEEK_02.md#d09--day-9-eligibility-resolver-16-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026), [D06 — DONE](PROGRESS.md#d06-sign-off--19-december-2026), [D07 — DONE](PROGRESS.md#d07-sign-off--20-december-2026), [D08 — DONE](PROGRESS.md#d08-sign-off--20-december-2026), and [D09 — DONE](PROGRESS.md#d09-sign-off--20-december-2026)

## Today's ticket

- **Goal** Learn how a pure, deterministic function filters immutable revision history by explicit purchase date, observation cutoff, authorization, scope and declared supersession, returning eligible evidence or an explicit uncertainty status.
- **Deliverable** A small Python eligibility resolver and focused pytest suite for the owner-approved global NovaCart cases, using the existing `DocumentRevision` and `RevisionRegistry.history(doc_id)` contracts. Return eligible revision identity/evidence and reasons, or explicit `UNKNOWN` / `UNRESOLVED`.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 9](RAGOps_28_Day_Codex_Ownership_Guide.md#day-9--implement-the-eligibility-resolver), the [D08 sign-off and reviewed truth table](PROGRESS.md#d08-sign-off--20-december-2026), [owner-approved resolver design](PROGRESS.md#owner-approved-resolver-design-for-d09-planning), [NovaCart knowledge and tutorial checks](plans/SHARED_EXAMPLE.md#tutorial-checks--learn-these-then-create-independent-cases-yourself), accepted [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference), [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability) and [D01 refund/missing-date decisions](DECISIONS.md#d01--product-decisions-for-the-four-week-novacart-pilot). Review B09–B11/B16 and S11/S16/S18 in the [master problem statement](RAGOps_Autopilot_2.0_Master_Problem_Statement.md), especially [valid time/observation time](RAGOps_Autopilot_2.0_Master_Problem_Statement.md#41-bitemporal-correctness) and [scope/conflicts](RAGOps_Autopilot_2.0_Master_Problem_Statement.md#42-conflict-scope-permissions-and-absence). The Week 1 gate is met, and the D08 baseline before D09 was 40 passing tests.
- **You do first (5–15 minutes)** Write two global query contexts for a purchase made `2026-11-10` with `known_at=2026-11-12` and `known_at=2026-10-31`. Predict the eligible revisions and trace the observation, validity and declared-supersession checks on paper. Also predict what happens if the purchase date is missing or two overlapping authorized, equally authoritative revisions have no declared supersession. Before looking at resolver code, explain what could go wrong if the observation-cutoff check is removed.
- **Ask Codex (plan first)** Review my predictions and read [models.py](../ragops/models.py), [registry.py](../ragops/registry.py), the [model tests](../tests/test_models.py) and [registry tests](../tests/test_registry.py). Propose a narrow plan covering the resolver function, result/reason representation, inputs, date/scope validation, files, tests, failure paths and dependencies. Wait for my approval. Add selected focused tests first, run them and show a meaningful logic failure, then wait for my test review and implementation approval. Use ordinary Python and existing revision metadata. Implement the smallest pure resolver within the approved plan. No new dependency is expected.
- **Approved behavior to preserve** Consider a revision only when query context, authorization and applicable scope are established, `observed_at <= known_at`, and the known validity interval contains the purchase date (`valid_from <= purchase_date`, with `valid_to=None` or `purchase_date < valid_to`). Surface uncertainty for an unknown effective start. Apply explicitly declared supersession only when the superseding revision is known, authorized and applicable to that cohort. Historical records and their original observation dates remain intact. Return `UNKNOWN` with a reason for missing or insufficient context/evidence, and `UNRESOLVED` for competing applicable rules without declared precedence. The resolver returns source eligibility evidence. Refund answer generation belongs to D11.
- **Planned acceptance checks (after owner predictions and approvals)**
  - Global R1/R2 fixture Q1, Q2, Q4: November 9 purchase known November 12 selects R1 (`30 days` evidence); November 10 and November 11 purchases known November 12 select R2 (`14 days` evidence). Q3: November 11 purchase known October 31 selects R1 as known then. The same November 10 purchase selects R1 on the October 31 cutoff and R2 on the November 12 cutoff.
  - Q5: missing purchase date returns `UNKNOWN` and preserves the need for clarification. Q9: with F1 observed by November 25, a December 1 purchase still selects R2 because F1 starts January 1, 2027. Q10: overlapping authorized, equally authoritative revisions with no explicit supersession return `UNRESOLVED`.
  - Test the observation cutoff just before and exactly on R2's observation date, the exclusive `valid_to` boundary, missing cutoff/scope, unsupported scope, unknown effective start, and unauthorized revisions. An unauthorized or future-effective superseding revision must not silently exclude applicable authorized history. Review uncertain cases without inventing precedence.
  - Verify the resolver is deterministic and preserves the immutable registry history (including R1 after R2). Keep expected labels in test/evaluation inputs only. Independently try one additional case and inspect the returned revision/reason.
  - **Verified commands:** `.\.venv\Scripts\python.exe -m pytest -q tests/test_resolver.py --tb=short` initially reported `21 failed, 5 passed` (exit 1). At sign-off, the unchanged focused suite reported `26 passed in 0.06s` and `.\.venv\Scripts\python.exe -m pytest -q` reported `66 passed in 0.24s` (both exit 0). Use the Linux equivalents in [Development](DEVELOPMENT.md#shared-setup-and-checks). See the [D09 sign-off](PROGRESS.md#d09-sign-off--20-december-2026) for all results and owner review.
- **Scope / deferred work** Limit this day to a single logical document's supported global policy history, basic explicit supersession and uncertainty for conflicting or unsupported cases. Defer regional override unless separately reviewed with explicit business precedence, advanced authority ranking, cross-document conflict and more complex retroactive corrections. Persistence is D10 (choice pending), retrieval/answer generation D11, and independent evaluator D12. No database, API, LLM, embeddings or vector store in D09.
- **Evidence and sign-off** Record the exact resolver files, tested cases and actual commands/results in [PROGRESS.md](PROGRESS.md). Independently inspect the implementation and trace each condition for the two boundary contexts. Complete the teach-back and jot down my own learning in [LEARNING_LOG.md](LEARNING_LOG.md). Report the actual slices of B09–B11/B16 and S11/S16/S18 verified; capture any limitations and open decisions. Keep the Week 2 gate pending until D14.
- **If blocked** Complete the global date and observation-cutoff path first, with explicit unknown for unsupported scope and unresolved conflicts. Keep D09 active if any essential reviewed case or owner understanding is missing. Fix focused defects through the approval workflow and rerun checks.
- **Done when** The approved Q1–Q5 and selected Q9/Q10 checks, boundary and negative controls pass (or unsupported scope explicitly returns unknown), the full suite passes, old history remains accessible, and I can explain why the same purchase date may select a different revision at a different knowledge cutoff. I review and sign off D09 before selecting D10.
- **Sign-off (20 December 2026)** All 26 resolver cases and 66 full-suite cases pass. Manas reported completing the independent checks, code inspection, additional query and teach-back, and authorized sign-off and publication. See the [D09 sign-off](PROGRESS.md#d09-sign-off--20-december-2026). D10 is next when Manas selects it and the Week 2 gate remains pending D14.

## Week 1 registry examples

Retained from the signed-off D03 ticket for later registry work (B04–B06, S02–S04).

1. Ingest R1 again with the same document ID, content, and relevant metadata. Expect the existing revision to be reused.
2. Ingest changed R2 under the same document ID. Expect a new revision with R1 still readable and unchanged.
3. Ingest identical content under two different document IDs. Expect both documents to keep their separate identities.
4. **Rename example (S04)** Rename a file while keeping its known logical document ID, content, and revision-defining metadata. Expect the existing revision to be reused and the full revision history to remain readable.

## Week 2 acceptance gate

- Q1/Q2 boundary, observation cutoff, missing context and appropriate abstention are verified. Runtime never reads evaluator gold.
- At least one deliberate harmful failure and benign control are demonstrated. Before/after states are reproducible.
- Relevant scope: B09–B17 (narrow cases), B20; C02/C04/C06/C12/C13; F01–F04/F07/F09/F15; S11/S13/S14/S16/S18/S42/S46/S51. Only claim the portions actually tested.
- In-memory fallback is allowed if clearly documented. No model API, generic judge, embeddings, vector DB, external adapters or full optimization.
- Check the gate on D14. If essentials are incomplete, record the precise blocker and catch up before dependent work.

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

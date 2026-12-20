# Active milestone — change this page as you progress

**Week:** 2 — Correctness (15–21 December 2026)
**Target:** correct temporal/scope-aware reference pipeline, frozen knowledge and independently evaluated examples.
**Current ticket:** Day 8 — [D08: Policy timeline by hand](plans/WEEK_02.md#d08--day-8-policy-timeline-by-hand-15-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026), [D06 — DONE](PROGRESS.md#d06-sign-off--19-december-2026), [D07 — DONE](PROGRESS.md#d07-sign-off--20-december-2026), and [D08 — DONE](PROGRESS.md#d08-sign-off--20-december-2026)

## Today's ticket

- **Goal** Understand the difference between policy effective time (the purchase date determines applicability), observation time (when a revision became known), question execution time and explicit source scope/authority.
- **Deliverable** An owner-approved NovaCart truth table with purchase date, knowledge cutoff, region/scope, expected fact and expected revision or unknown/unresolved outcome, plus written rules for missing context and explicit supersession. Agree on a proposed pure eligibility resolver contract and planned boundary tests for D09.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 8](RAGOps_28_Day_Codex_Ownership_Guide.md#day-8--work-out-the-policy-timeline-by-hand), [NovaCart knowledge and tutorial checks](plans/SHARED_EXAMPLE.md#tutorial-checks--learn-these-then-create-independent-cases-yourself), accepted [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference), [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability) and [D01 refund and missing-date decisions](DECISIONS.md#d01--product-decisions-for-the-four-week-novacart-pilot). Review B09–B17, C02/C04 and S11/S13/S14/S16/S18 in the [master problem statement](RAGOps_Autopilot_2.0_Master_Problem_Statement.md), especially [bitemporal correctness](RAGOps_Autopilot_2.0_Master_Problem_Statement.md#41-bitemporal-correctness) and [scope/conflicts](RAGOps_Autopilot_2.0_Master_Problem_Statement.md#42-conflict-scope-permissions-and-absence). The [D07 sign-off](PROGRESS.md#d07-sign-off--20-december-2026) confirms the Week 1 gate is MET, and the merged baseline is recorded in the [latest checkpoint](PROGRESS.md#latest-development-checkpoint).
- **You do first (5–15 minutes)** Cover the expected column in the NovaCart table. Predict Q1, Q2, Q3, Q5 and Q9 by hand using separate purchase dates and knowledge cutoffs. Write one row for each with the explicit scope and your reason for choosing a revision or asking for clarification. In a scratch Python file, try `date.fromisoformat` with `2026-11-09` and `2026-11-10`, predict the comparison result for the earlier date < the later date, then try the malformed date `2026-02-30`. Record the actual result/exception. Use the project's Windows interpreter or [shared setup and checks](DEVELOPMENT.md#shared-setup-and-checks) on Linux.
- **Ask Codex** After I share my handwritten visible cases, review them read-only. Distinguish the relevant purchase/effective date, known-at cutoff, execution date, source authorization and regional scope. Explain why an explicitly superseding revision applies only to its declared cohort when known, while R1 remains available for eligible historical queries. Identify ambiguous or conflicting cases and propose a minimal pure resolver interface with explicit eligible, unknown and unresolved outcomes and before/on/after-boundary tests. Use [DocumentRevision](../ragops/models.py) and [RevisionRegistry](../ragops/registry.py) as the existing foundation. Keep the contract a proposal until I approve it. No application implementation, automatic precedence, owner-label changes, new dependencies or database work today. Resolver implementation belongs to D09 and persistence to D10.
- **Planned manual acceptance checks (compare after my predictions)**
  - With global scope and the fixture cutoff of November 12, Q1 (November 9 purchase) uses R1 and Q2 (November 10 purchase) uses R2. Q3 (November 11 purchase, known October 31) uses R1 as known then. Q4 with the later cutoff uses R2. The correct refund windows are 30 and 14 days respectively for R1 and R2.
  - For Q5, missing purchase date requires clarification/unknown and no assumed refund window. For Q9, F1 may be observed by November 25 but the December 1 purchase still uses R2 because F1 starts January 1, 2027. Unsupported/unknown scope or unresolved equal-authority conflicts remain unknown/unresolved. An optional regional override requires explicitly reviewed precedence.
  - The scratch comparison should give `True`; the malformed date should raise `ValueError`. Explain the inclusive start/exclusive end contract, unknown effective start, open end and why the cutoff uses `observed_at`. Keep R1 and R2 immutable and never infer precedence from observation order.
  - Review the truth table and proposed D09 tests with Codex; correct ambiguities myself. Create two separate private owner checks, keep them outside the implementing agent's context and never feed expected labels into runtime. These are manual design checks; the latest recorded application baseline is 40 passing tests, and D08 does not require new application tests.
- **Evidence and sign-off** Record the reviewed visible truth table, owner date exercise, accepted rules and any unresolved design questions in the D08 sign-off in [PROGRESS.md](PROGRESS.md) when the requirements are met. Record the proposed resolver input/output and planned tests for D09 and confirmation that two private checks were created, without disclosing them. I write my own reflection in [LEARNING_LOG.md](LEARNING_LOG.md). Keep the visible development cases separate from runtime and retain the original planned dates.
- **If blocked** Finish the manually checked global date/cutoff table and written rules for missing context and supersession first. Return UNKNOWN for unsupported scope; defer optional regional override and advanced conflict handling unless precedence is explicitly agreed. Keep the current ticket active if the essential truth table or understanding is incomplete.
- **Done when** I approve the truth table, explain the R1/R2 boundary and as-known-then behavior independently, handle missing dates and unresolved scope without invented defaults, create two private checks and review the proposed resolver contract/boundary cases. I sign off D08 before selecting D09.
- **Sign-off (20 December 2026)** Manas completed the owner exercise and corrected the future-effective and historical-cutoff reasoning during review. He confirmed the date exercise, creation of two private checks and approval of the corrected truth table, proposed resolver contract and tests. He explained why equal-authority overlapping rules without declared precedence are `UNRESOLVED` and why the October 31 evaluation selects R1 while R2 is still unknown. The independent date demonstration printed `True` and reported `ValueError` for `2026-02-30`. The existing full application suite reported `40 passed in 0.27s` (exit 0). See [D08 sign-off](PROGRESS.md#d08-sign-off--20-december-2026) for the truth table, proposed D09 contract and limitations. The resolver is pending implementation; the Week 2 gate is pending D14. D09 is next when Manas selects the milestone.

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

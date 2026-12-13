# Week 2 — Correctness

**Planned dates:** 15–21 December 2026 · 7 sessions, roughly 2 hours each.

**Weekly goal:** Correct temporal/scope-aware reference pipeline, frozen knowledge and independently evaluated examples.

**Relevant scope:** B09–B17 (narrow cases), B20; C02/C04/C06/C12/C13; F01–F04/F07/F09/F15; S11/S13/S14/S16/S18/S42/S46/S51.

**Out of scope:** No model API, generic judge, embeddings, vector DB, external adapters or full optimization.

## Week gate (check on the last day)

Q1/Q2 boundary, observation cutoff, missing context, appropriate abstention; runtime never reads gold. At least one deliberate harmful failure and benign control. Reproducible before/after states. In-memory fallback allowed if clearly documented.

Check the previous week's gate before starting dependent work. Keep actual progress in docs/PROGRESS.md; the plan itself is not a completion record.

## Daily tickets

At the start: set the current ticket in docs/ACTIVE_MILESTONE.md. Read the detailed ownership guide's matching day if you need explanation or docs. Use the short Codex request below inside the plan-first workflow in AGENTS.md. On coding days, approve plan/test/implementation separately. At the end: independently check proof, then update PROGRESS and your own LEARNING_LOG. Stop if blocked; do not skip essential checks.

### D08 — Day 8: Policy timeline by hand (15 Dec 2026)

- **Learn:** Separate order/effective time, observation cutoff and execution time.

- **Read / spec context:** B09–B17, C02/C04; S11/S13/S14/S16/S18.

- **You do first:** Cover the answer column in shared Q1–Q10. Predict Q1,Q2,Q3,Q5,Q9; try date.fromisoformat on two dates and one malformed string.

- **Ask Codex:** Review my hand-written truth table, explain conflicts and declared supersession, propose pure resolver contract and tests. No edits.

- **Done only when:** Owner-approved truth table with dates and scope, no defaulting missing context to today. Write two different private owner checks.

- **If stuck / time runs out:** Keep global rules first and abstain on unsupported scope. Optional explicit regional override only with reviewed precedence.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D09 — Day 9: Eligibility resolver (16 Dec 2026)

- **Learn:** Return allowed source revisions or explicit unknown.

- **Read / spec context:** B09–B11/B16; S11/S16/S18.

- **You do first:** Write boundary example before Codex: Nov 10 known Nov 12 => R2; same order date known Oct 31 => R1. Predict missing/conflicting context.

- **Ask Codex:** Plan and implement pure date/scope/supersession resolver after tests; test before/on/after date, observation cutoff, future, missing and unresolved. No latest-upload heuristic.

- **Done only when:** Q1–Q5 plus selected Q9/Q10 checks or clearly unknown for unmodeled scope. I can trace each condition. Run focused and full tests.

- **If stuck / time runs out:** Finish global + dates/known cutoff before scope complexity; unresolved must not produce invented authority.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D10 — Day 10: Persist records (SQLite) (17 Dec 2026)

- **Learn:** Learn tables, constraints, parameterized SQL and transactions.

- **Read / spec context:** B04–B06/B20.

- **You do first:** Try sqlite3 in a scratch script: create, insert with ? binding, select, then close/reopen a temp DB. Sketch revision table with stable ID.

- **Ask Codex:** Compare simple persistence options; smaller SQLite implementation preserving API, old history and dedup, temp DB tests and constraints. No ORM/services.

- **Done only when:** Reopen DB and retrieve R1/R2; repeated ingestion remains idempotent; tests isolated, database files ignored. Record decision.

- **If stuck / time runs out:** If DB threatens core logic, explicitly keep in-memory and frozen copied manifests; label restart persistence deferred.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D11 — Day 11: Reference retrieval (18 Dec 2026)

- **Learn:** Learn eligible evidence first, transparent ranking second.

- **Read / spec context:** C02/C06/C12/C13.

- **You do first:** Count token overlap for 'refund window' vs refund and warranty text. Predict why ineligible R1 can't win for Q2. Try Q8 and Q1.

- **Ask Codex:** Propose eligibility-first lexical matching with explained score/tie-break, citation and deterministic answer or abstain from actual sources only.

- **Done only when:** Q2 gets valid R2, Q1 gets R1, Q8 abstains; expired stronger match cannot win. Inspect source IDs and code path.

- **If stuck / time runs out:** Use simple lexical overlap, not BM25 claims or an LLM. If support ambiguous, abstain.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D12 — Day 12: Independent evaluator (19 Dec 2026)

- **Learn:** Compare actual result with manually trusted expected outcome.

- **Read / spec context:** F01–F04/F07/F09/F15; S18/S42/S46.

- **You do first:** Make new owner cases separately from runtime. Give evaluator a wrong current answer with stale citation and predict FAIL; valid history may pass.

- **Ask Codex:** Plan deterministic evaluator for fact, citation validity and abstention; report PASS/FAIL/UNKNOWN/INFRA_ERROR/NOT_RUN. Never read gold in runtime or edit labels.

- **Done only when:** One real passing and failing control; wrong valid-looking old citation fails; unknown not pass. Run independent cases personally.

- **If stuck / time runs out:** Keep reason codes simple and explicit. If private cases cannot stay private, call them independent checks, not blind holdout.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D13 — Day 13: Compare before/after (20 Dec 2026)

- **Learn:** Understand legitimate rule change vs harmful regression.

- **Read / spec context:** B20/F04/J02/J04/J18.

- **You do first:** Sketch K0 R1 only, known Oct 31, Nov 11 order -> 30; K1 R1/R2, known Nov 12 -> 14. Then K1 actual 30 -> harmful. Warranty unchanged.

- **Ask Codex:** Freeze manifests with version IDs, query contexts, expected data/evaluator identity. Compare each run to its correct oracle; separate legitimate change, harmful fail and unknown.

- **Done only when:** Reproduce both states; healthy change not falsely flagged; stale-output control fails. Preserve history and record actual outputs.

- **If stuck / time runs out:** Use explicit in-memory immutable snapshots if SQLite not ready; don't claim persistence.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D14 — Day 14: Week 2 review (21 Dec 2026)

- **Learn:** Verify the reference path and gold separation.

- **Read / spec context:** S11/S16/S18/S42/S46/S51.

- **You do first:** Independently trace Q2 from query to eligibility, ranking, answer, evaluation. Run one different owner case. Explain difference between ranking and eligibility failure.

- **Ask Codex:** Read-only audit dates, scope, supersession, evidence, gold separation and legitimate changes. Give actual reproductions and quiz me.

- **Done only when:** Pass Week 2 gate or fix essentials, record limitations and actual observed failures/controls.

- **If stuck / time runs out:** Do not build impact selection on placeholder retrieval or evaluator. Return to the smallest missing prerequisite.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

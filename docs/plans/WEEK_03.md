# Week 3 — Impact and evidence

**Planned dates:** 22–28 December 2026 · 7 sessions, roughly 2 hours each.

**Weekly goal:** Trace, section diff, observed-lineage selection, a bounded additional signal and auditable benchmark; controlled fault.

**Relevant scope:** A05/A06 (simulated), C19, B07, D01–D04/D08–D13/D18, F26–F28, G02, J18; S02/S28/S30/S31/S32/S42/S51.

**Out of scope:** No graph DB, embedding service, LLM judge, production monitoring, real faults or claimed production savings.

## Week gate (check on the last day)

Known section change -> selected test IDs/reasons; full vs at least one selector comparison with actual counts, deferred cases NOT_RUN, one isolated reproducible fault/healthy control. No gold leakage.

Check the previous week's gate before starting dependent work. Keep actual progress in docs/PROGRESS.md; the plan itself is not a completion record.

## Daily tickets

At the start: set the current ticket in docs/ACTIVE_MILESTONE.md. Read the detailed ownership guide's matching day if you need explanation or docs. Use the short Codex request below inside the plan-first workflow in AGENTS.md. On coding days, approve plan/test/implementation separately. At the end: independently check proof, then update PROGRESS and your own LEARNING_LOG. Stop if blocked; do not skip essential checks.

### D15 — Day 15: Record structured traces (22 Dec 2026)

- **Learn:** Learn observations needed to debug one request.

- **Read / spec context:** A05/A06 simulated, C19, G02, J18.

- **You do first:** Handwrite Q2 trace: IDs, dates, snapshot, eligible/rejected candidates, chosen evidence, answer status. Find where actual code creates them.

- **Ask Codex:** Add smallest local trace after plan/test review; successful and abstained/failing case. Missing stage unknown, no gold or private data.

- **Done only when:** Actual readable trace with run/query/snapshot/config IDs, eligibility and chosen citation; missing stage not fabricated.

- **If stuck / time runs out:** Capture core IDs and evidence first; no external telemetry or invented latency.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D16 — Day 16: Compare document sections (23 Dec 2026)

- **Learn:** Find changed, added, removed and unchanged logical keys.

- **Read / spec context:** B07/D01/D02; S02.

- **You do first:** Compare R1 refund:30/warranty:12 with R2 refund:14/warranty:12. Predict changed and unchanged; try added/removed section.

- **Ask Codex:** Implement stable explicit section keys + hashes, mapping unknown if unsupported. Keep old/new revision IDs; test no-change control.

- **Done only when:** User-reviewed exact diff and no mutation of history; title-only change not automatically harmful.

- **If stuck / time runs out:** Do exact content/key comparison; don't assert semantic equivalence from hashes.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D17 — Day 17: Select by past lineage (24 Dec 2026)

- **Learn:** Use sets of actually observed query-source edges.

- **Read / spec context:** D01–D03/D08/D18.

- **You do first:** Use T1 refund, T2 warranty, T3 both, T4 none. Predict refund change -> T1/T3. Try set union in Python.

- **Ask Codex:** Propose small dictionary/set selector returning query IDs, observed reasons, universe/deferred IDs and missing trace coverage. No graph DB.

- **Done only when:** Actual selected IDs match hand-computed sets; inspect source trace; explain why T4 is not caught by lineage.

- **If stuck / time runs out:** If traces absent, mark coverage gap, do not label omitted cases safe.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D18 — Day 18: Add bounded hybrid signal (25 Dec 2026)

- **Learn:** Match new content to prior unanswered queries within a budget.

- **Read / spec context:** D04/D08–D13/D18.

- **You do first:** T4 asks gift cards; new G1 relevant. Hand-pick budget 3 with one audit slot, known severe priorities, deterministic tie-break, list deferred.

- **Ask Codex:** Use query text + changed content, never expected gold. Transparent overlap and lineage union, equal budgets, fixed audit seed and explicit reasons; missing required severe coverage cannot support release.

- **Done only when:** T4 can be proposed without past edge. Audit counted within budget, selected and deferred IDs recorded, NOT_RUN distinguished.

- **If stuck / time runs out:** Simple union/priorities + fixed audit if ranking too large. No optimization claim.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D19 — Day 19: Benchmark comparison (26 Dec 2026)

- **Learn:** Measure detection recall and test work honestly.

- **Read / spec context:** F26–F28/D10–D12; S28/S30.

- **You do first:** Invented practice: full finds 4 harmful cases; 6 tests including audit catch 3. Recall 3/4=75%; savings (10−6)/10=40%; zero denominator N/A.

- **Ask Codex:** Compare exhaustive vs available selectors on same fixture/snapshot/gold/config and same selective budgets. Log IDs, counts, misses, seeds, audits and unknowns. No fake metrics.

- **Done only when:** Compute one real result from actual IDs myself; severe omitted/fail cannot support release; disclose limitations.

- **If stuck / time runs out:** At least exhaustive vs one selector. Mark unavailable methods NOT_IMPLEMENTED; no dollar/production claims.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D20 — Day 20: Isolated fault fixture (27 Dec 2026)

- **Learn:** Learn to recreate a failure without damaging normal code.

- **Read / spec context:** S31/S32/S42; benign S51.

- **You do first:** In authorized K1 expect R2 refund; simulate actual index lacking it, preserving R1 history for historical queries. Predict actual safe abstention/failure and healthy control.

- **Ask Codex:** Create isolated local fixture missing index member or stale output with normal eligibility unchanged. Diagnosis must not see fault label/gold. Add benign control.

- **Done only when:** Independent evaluator catches harmful case; healthy normal path still passes. Reproduction and actual trace captured.

- **If stuck / time runs out:** One well-tested missing-member fixture is enough; defer second fault. Never insert a live bypass.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D21 — Day 21: Week 3 benchmark audit (28 Dec 2026)

- **Learn:** Review real results and limits.

- **Read / spec context:** D/F benchmark slice, S28/S30/S31/S32/S51.

- **You do first:** Recompute recall/misses/savings from listed IDs and rerun with seed. Inspect a lineage miss and one unnecessary selection.

- **Ask Codex:** Read-only audit budget equivalence, audits, NOT_RUN, traces, gold separation, severe misses and reproducibility; show actual outputs and critical gaps.

- **Done only when:** Pass Week 3 gate, or record narrow confirmed comparison; one isolated controlled fault; no fabricated wins.

- **If stuck / time runs out:** Use exhaustive check if selection unstable and disclose incomplete impact methods; hold next dependencies until evidence exists.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

# Active milestone — change this page as you progress

**Week:** 3 — Impact and evidence (22–28 December 2026)
**Target:** trace, section diff, observed-lineage selection, a bounded additional signal and auditable benchmark; controlled fault.
**Current ticket:** Day 19 — [D19: Benchmark comparison](plans/WEEK_03.md#d19--day-19-benchmark-comparison-26-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026), [D06 — DONE](PROGRESS.md#d06-sign-off--19-december-2026), [D07 — DONE](PROGRESS.md#d07-sign-off--20-december-2026), [D08 — DONE](PROGRESS.md#d08-sign-off--20-december-2026), [D09 — DONE](PROGRESS.md#d09-sign-off--20-december-2026), [D10 — DONE](PROGRESS.md#d10-sign-off--20-december-2026), [D11 — DONE](PROGRESS.md#d11-sign-off--21-december-2026), [D12 — DONE](PROGRESS.md#d12-sign-off--21-december-2026), [D13 — DONE](PROGRESS.md#d13-sign-off--22-december-2026), [D14 — DONE](PROGRESS.md#d14-sign-off--22-december-2026), [D15 — DONE](PROGRESS.md#d15-sign-off--25-december-2026), [D16 — DONE](PROGRESS.md#d16-sign-off--26-december-2026), [D17 — DONE](PROGRESS.md#d17-sign-off--26-december-2026), [D18 — DONE](PROGRESS.md#d18-sign-off--28-december-2026) and [D19 — DONE](PROGRESS.md#d19-sign-off--29-december-2026)

## Today's ticket

- **Goal** Measure how much test work each selector saves and which harmful regressions it misses on the same small NovaCart change.
- **Deliverable** A repeatable local benchmark with a terminal table or JSON report. Trace every count back to case IDs and reproduce it with one recorded command and seed.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 19](RAGOps_28_Day_Codex_Ownership_Guide.md#day-19--create-the-experiment-comparison-harness), [NovaCart cases](plans/SHARED_EXAMPLE.md#tutorial-checks--learn-these-then-create-independent-cases-yourself), [D18 reports](PROGRESS.md#d18-selector-reports) and the [Week 3 gate](plans/WEEK_03.md#week-gate-check-on-the-last-day). Follow [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference), [mandatory Q7](DECISIONS.md#d01--product-decisions-for-the-four-week-novacart-pilot) and the [benchmark protocol](RAGOps_Autopilot_2.0_Master_Problem_Statement.md#81-benchmark-protocol-and-experiment-record). Cover the local portions of D10–D12, F26–F28 and [S28/S30](RAGOps_Autopilot_2.0_Master_Problem_Statement.md#group-3--impact-analysis-and-test-selection). The lab budget is an experiment input. A permanent budget is still proposed.
- **You do first (5–15 minutes)** On paper, suppose exhaustive evaluation finds harmful cases A, B, C and D among ten checks. A selector runs six including one audit and detects A, B and C. List the miss and compute detection recall and work saved. Check your prediction against 3/4 = 75% recall, D missed and (10 − 6)/10 = 40% less test work. What if D is severe? What if the reference finds no harm? Keep these invented numbers out of the measured report.
- **Ask Codex (read-only plan first)** Inspect [hybrid.py](../ragops/hybrid.py), [comparison.py](../ragops/comparison.py), [evaluator.py](../ragops/evaluator.py), [snapshots.py](../ragops/snapshots.py), [selector tests](../tests/test_hybrid.py) and [paired cases](../tests/test_comparison.py). Propose files, functions, inputs, outputs, a shared fixture with real traces, negative tests, risks and dependencies. Explain how to keep evaluator answers out of selection. Wait for my plan approval. Run a focused failing acceptance test, show the behavioral failure and stop for my test review and explicit implementation approval.
- **Planned acceptance checks**
  - Freeze the event, eligible IDs, before/after snapshots, reviewed expectations, configuration, required checks, seed and budget before running. Use the visible paired cases with matching question IDs. Keep the T1–T4 teaching lab separate from Q7. Give selectors only allowed inputs, excluding gold, fault labels and exhaustive outcomes.
  - Evaluate every eligible pair independently for the reference. Compare seeded random, lineage, lexical and hybrid with identical selective limits, required priorities and audit rules. Run only each method’s selected checks for its results. Record required, ranked, audit, selected, executed, missed required and deferred IDs, reasons, gaps and unused slots. Deferred cases stay `NOT_RUN` even when the reference ran them.
  - List harmful reference IDs, those independently detected and those missed. Separate legitimate changes, unchanged passes and inconclusive results with their underlying unknowns or errors. For example, Q2 moving from 30 to 14 days with both reviewed citations correct is legitimate. Test a severe omission with an isolated reviewed control. Flag the miss even if every executed check passes. Missing mandatory Q7 evidence requires `HOLD` absent a hard failure. Failed Q7 requires `REJECT`.
  - Compute recall as harmful IDs detected / harmful reference IDs. Compute test-work savings as (full executions − selective executions) / full executions. Count each executed audit once inside the budget. Report repeats and incomplete attempts separately. Use `N/A` for zero denominators. Test an empty universe, a healthy run and a repeat with the same seed. Explain any method that performs worse.
  - **Planned checks (Windows, repository root)** Run the new focused benchmark test at its approved path, then `.\.venv\Scripts\python.exe -m pytest -q tests/test_hybrid.py tests/test_comparison.py tests/test_evaluator.py` and `.\.venv\Scripts\python.exe -m pytest -q`. See [shared setup and Linux checks](DEVELOPMENT.md#shared-setup-and-checks). Record commands, exit codes, counts, report and rerun evidence. [D18 sign-off checks](PROGRESS.md#d18-sign-off-checks) recorded 231 passing tests.
- **Scope / deferred work** Use plain Python and visible synthetic data. Keep private holdouts owner-only. Defer the isolated index fault to D20 and the weekly audit to D21. Limit claims to observed local test counts. No production savings, dollar estimates, UI or release actions.
- **Evidence and sign-off** I recompute one result from actual IDs and explain why a high recall can hide a severe miss. Ask two teach-back questions. Record actual evidence and limitations in [PROGRESS.md](PROGRESS.md). I own my [learning log](LEARNING_LOG.md) and authorize [day sign-off](../AGENTS.md#sign-off-the-day) separately.
- **If blocked** Compare exhaustive evaluation with at least one selector on the same fixture. Mark unavailable methods `NOT_IMPLEMENTED` and record missing inputs. Keep D19 open if counts cannot be traced to actual results.
- **Done when** I can reproduce the report with the same seed, verify one metric by hand, identify every omission and explain why missing severe evidence blocks release confidence. I review the checks and sign off D19.

## Week 1 registry examples

Retained from the signed-off D03 ticket for later registry work (B04–B06, S02–S04).

1. Ingest R1 again with the same document ID, content, and relevant metadata. Expect the existing revision to be reused.
2. Ingest changed R2 under the same document ID. Expect a new revision with R1 still readable and unchanged.
3. Ingest identical content under two different document IDs. Expect both documents to keep their separate identities.
4. **Rename example (S04)** Rename a file while keeping its known logical document ID, content, and revision-defining metadata. Expect the existing revision to be reused and the full revision history to remain readable.

## Week 3 acceptance gate

- **Verdict: PENDING.** Check the gate on D21. The [Week 2 gate](PROGRESS.md#week-2-gate-evidence) is MET.
- A known section change produces selected test IDs with explicit reasons.
- Compare full evaluation with at least one selector using actual counts; deferred cases remain NOT_RUN.
- Demonstrate one isolated reproducible fault and a healthy control. Keep gold out of runtime, selection and diagnosis.
- Relevant scope: A05/A06 (simulated), C19, B07, D01–D04/D08–D13/D18, F26–F28, G02, J18; S02/S28/S30/S31/S32/S42/S51. Only claim portions actually tested.
- No graph DB, embedding service, LLM judge, production monitoring, real faults or claimed production savings.
- If essentials are incomplete, record the precise blocker and catch up before dependent work.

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

# Active milestone — change this page as you progress

**Week:** 3 — Impact and evidence (22–28 December 2026)
**Target:** trace, section diff, observed-lineage selection, a bounded additional signal and auditable benchmark; controlled fault.
**Current ticket:** Day 18 — [D18: Add bounded hybrid signal](plans/WEEK_03.md#d18--day-18-add-bounded-hybrid-signal-25-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026), [D06 — DONE](PROGRESS.md#d06-sign-off--19-december-2026), [D07 — DONE](PROGRESS.md#d07-sign-off--20-december-2026), [D08 — DONE](PROGRESS.md#d08-sign-off--20-december-2026), [D09 — DONE](PROGRESS.md#d09-sign-off--20-december-2026), [D10 — DONE](PROGRESS.md#d10-sign-off--20-december-2026), [D11 — DONE](PROGRESS.md#d11-sign-off--21-december-2026), [D12 — DONE](PROGRESS.md#d12-sign-off--21-december-2026), [D13 — DONE](PROGRESS.md#d13-sign-off--22-december-2026), [D14 — DONE](PROGRESS.md#d14-sign-off--22-december-2026), [D15 — DONE](PROGRESS.md#d15-sign-off--25-december-2026), [D16 — DONE](PROGRESS.md#d16-sign-off--26-december-2026), [D17 — DONE](PROGRESS.md#d17-sign-off--26-december-2026) and [D18 — DONE](PROGRESS.md#d18-sign-off--28-december-2026)

## Today's ticket

- **Goal** Explain how a new policy can affect an old question that never retrieved it, and how to choose reruns when only a few checks fit.
- **Deliverable** A deterministic local selector that compares three methods under the same test limit: past lineage, shared words between questions and changed clauses, and the union of both. For each method show eligible IDs, candidates and reasons, selected IDs (including the audit), deferred IDs, coverage gaps and any required checks left out.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 18](RAGOps_28_Day_Codex_Ownership_Guide.md#day-18--add-a-second-signal-and-a-bounded-hybrid), the [four-query lab](plans/SHARED_EXAMPLE.md#four-query-toy-selection-lab-days-1719-only), [NovaCart policies](plans/SHARED_EXAMPLE.md#knowledge), [D16 comparison](PROGRESS.md#d16-sign-off--26-december-2026), [D17 selection evidence](PROGRESS.md#d17-selection-evidence) and [Week 3 gate](plans/WEEK_03.md#week-gate-check-on-the-last-day). Apply [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference), [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability) and the [mandatory Q7 decision](DECISIONS.md#d01--product-decisions-for-the-four-week-novacart-pilot). The budget of three is a lab input. The permanent budget decision is still proposed. See [master §5.2](RAGOps_Autopilot_2.0_Master_Problem_Statement.md#52-impact-selection) for features D04, D08–D13 and D18 and the narrow selection cases in S22, S28 and S29. D19 handles the exhaustive comparison for D12/S30.
- **You do first (5–15 minutes)** Use T1 refund, T2 warranty, T3 both and T4 “gift cards” with no past evidence. Compare R1 → R2 and add G1, “Unused gift-card refund 7 days”. Lowercase the words and split the hyphen. Will `cards` match `card`? Count the shared words, then predict what happens if T4 asks “gift-card refund”. With three slots, reserve T1 as a known severe case, choose one more candidate and draw one audit from the remaining IDs. Write down your tie-break, seed and deferred ID. Predict what happens if four required checks compete for three slots.
- **Ask Codex (read-only plan first)** Inspect [lineage.py](../ragops/lineage.py), [sections.py](../ragops/sections.py), [traces.py](../ragops/traces.py), [retrieval.py](../ragops/retrieval.py), [lineage tests](../tests/test_lineage.py) and [section tests](../tests/test_sections.py). Propose the smallest plain-Python design with files, functions, inputs, outputs, scoring rule, threshold, tie-break, priority order, audit sampling, negative tests, risks and dependencies. Explain how query text reaches the matcher given that a trace stores a digest. Wait for my plan approval. Write and run the focused failing acceptance test, show the behavioral failure, then stop for my test review and explicit implementation approval.
- **Planned acceptance checks**
  - Reproduce the D17 refund-only teaching result T1/T3. Use the supplied synthetic questions keyed by query ID and the actual new text of added or modified sections. Supply new G1 as a separate document with its own identity. D16 compares two revisions of one document. Keep the observed refund change and new G1 distinct.
  - Show T4 as a lexical and hybrid candidate for G1 before priority or audit sampling. Lineage alone has no previous G1 edge. Display the matching words, score, source and revision. Keep observed retrieval/citation reasons, inferred word matches, risk priorities and random audit reasons separate. A candidate can have multiple reasons and consumes one slot when selected.
  - Use the same eligible IDs, change set, predeclared severity metadata, total budget and audit policy across all three methods. Show the candidate lists before applying the limit, the final IDs, seed, tie-break and any unused slots. Sample without replacement from a stable ordering of remaining IDs. With budget three and enough cases, count one audit inside the three. Repeat with shuffled inputs and the same seed to verify identical selections and reasons.
  - Test a misleading shared word and a relevant paraphrase with no overlap. Show how a match can be unnecessary and a relevant case can be missed. Test duplicate reasons, absent query text, no change and a budget too small for required severe checks. Preserve D17 gaps and expose missing inputs. Keep selected and deferred IDs disjoint and account for every eligible ID. Deferred cases stay `NOT_RUN`. Selection alone supplies no execution verdict.
  - When required checks exceed the budget, show exactly which ones were missed and report insufficient coverage for simulated release. Keep mandatory Q7 independent of toy T4. A skipped Q7 requires `HOLD` absent a hard failure. Freeze priorities before evaluation. Keep evaluator gold, expected citations, outcomes and fault labels outside selection.
  - **Planned checks (Windows, repository root)** Run the focused selector test at its approved path, then `.\.venv\Scripts\python.exe -m pytest -q tests/test_lineage.py tests/test_sections.py tests/test_traces.py` and `.\.venv\Scripts\python.exe -m pytest -q`. See [shared setup and Linux commands](DEVELOPMENT.md#shared-setup-and-checks). Record actual commands, counts, exit codes and the three selector reports. The [D17 sign-off checks](PROGRESS.md#d17-sign-off-checks) recorded 221 passing tests.
- **Scope / deferred work** Use synthetic local fixtures, the standard library and explicit token overlap. Keep the D17 baseline reproducible. Defer exhaustive recall and savings measurements to D19, the isolated fault to D20 and the gate audit to D21. No embeddings, learned ranking, external services, schema changes or promotion.
- **Evidence and sign-off** I independently try a new wording, predict its score and verify the selected, audited and deferred IDs. Explain one false match and one miss. Ask two teach-back questions. Record actual results and limitations in [PROGRESS.md](PROGRESS.md). I own my [learning log](LEARNING_LOG.md) and authorize [day sign-off](../AGENTS.md#sign-off-the-day) separately.
- **If blocked** Use a simple union with predeclared priorities, stable ordering and a fixed-seed audit. Record any missing evidence or unavailable comparison. Keep the ticket open if T4 can enter only through the audit or if the budget cannot be reproduced.
- **Done when** I can show why the new G1 proposes T4, reproduce the three-slot selection and its reasons, identify every deferred case and explain why missing required evidence prevents release confidence. I review the tests and sign off D18.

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

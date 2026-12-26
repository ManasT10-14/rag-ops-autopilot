# Active milestone — change this page as you progress

**Week:** 3 — Impact and evidence (22–28 December 2026)
**Target:** trace, section diff, observed-lineage selection, a bounded additional signal and auditable benchmark; controlled fault.
**Current ticket:** Day 17 — [D17: Select by past lineage](plans/WEEK_03.md#d17--day-17-select-by-past-lineage-24-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026), [D06 — DONE](PROGRESS.md#d06-sign-off--19-december-2026), [D07 — DONE](PROGRESS.md#d07-sign-off--20-december-2026), [D08 — DONE](PROGRESS.md#d08-sign-off--20-december-2026), [D09 — DONE](PROGRESS.md#d09-sign-off--20-december-2026), [D10 — DONE](PROGRESS.md#d10-sign-off--20-december-2026), [D11 — DONE](PROGRESS.md#d11-sign-off--21-december-2026), [D12 — DONE](PROGRESS.md#d12-sign-off--21-december-2026), [D13 — DONE](PROGRESS.md#d13-sign-off--22-december-2026), [D14 — DONE](PROGRESS.md#d14-sign-off--22-december-2026), [D15 — DONE](PROGRESS.md#d15-sign-off--25-december-2026), [D16 — DONE](PROGRESS.md#d16-sign-off--26-december-2026) and [D17 — DONE](PROGRESS.md#d17-sign-off--26-december-2026)

## Today's ticket

- **Goal** Learn how to use earlier requests to find tests worth rerunning after a policy section changes. Explain which passages a query retrieved and which one it cited.
- **Deliverable** A small deterministic Python selector. Given all eligible query IDs, previous trace evidence, reviewed section mappings and a section comparison, return the full eligible set, selected IDs with reasons, deferred IDs and any gaps in trace coverage. A reason must point back to an observed event.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 17](RAGOps_28_Day_Codex_Ownership_Guide.md#day-17--use-dependency-sets-to-select-tests), the [four-query lab](plans/SHARED_EXAMPLE.md#four-query-toy-selection-lab-days-1719-only), [D15 runtime evidence](PROGRESS.md#d15-runtime-evidence), [D16 sign-off and comparison](PROGRESS.md#d16-sign-off--26-december-2026) and [Week 3 gate](plans/WEEK_03.md#week-gate-check-on-the-last-day). Apply [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference), [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability) and the [mandatory gift-card decision](DECISIONS.md#d01--product-decisions-for-the-four-week-novacart-pilot). Use the [master problem statement](RAGOps_Autopilot_2.0_Master_Problem_Statement.md) for D01/D02 (document and section links), D03 (citations), D08 (affected tests), D18 (reasons) and the selection portion of S02. The [Week 2 gate](PROGRESS.md#week-2-gate-evidence) is met. GitHub records the [Week 2 merge](https://github.com/ManasT10-14/rag-ops-autopilot/pull/2) despite the older pending note in PROGRESS.md.
- **You do first (5–15 minutes)** Draw the four teaching queries. T1 retrieved refund, T2 warranty, T3 both, T4 neither. Reverse the arrows into two Python sets of query IDs. Predict the selected and deferred IDs for a refund edit, then combine the two sets with `|` for a change to both clauses. What would a missing T4 trace tell you compared with an observed empty ranking?
- **Ask Codex (plan first)** Read [traces.py](../ragops/traces.py), [retrieval.py](../ragops/retrieval.py), [sections.py](../ragops/sections.py), [trace tests](../tests/test_traces.py) and [section tests](../tests/test_sections.py). Propose the smallest dictionary/set design and a focused test path. Explain inputs, outputs, functions, runtime cost, risks and one negative case. Show how to match old evidence to a reviewed key and how to handle absent observations. Wait for my explicit plan approval. Write and run the focused acceptance test first, explain the behavior failure and stop for my test review and implementation approval.
- **Planned acceptance checks**
  - For the reviewed toy edges, R1 → R2 changes only `refund` (30 → 14 days). Select T1 and T3 once each. Defer T2 and T4 as `NOT_RUN`. Warranty alone selects T2/T3. Both changes together select T1/T2/T3 once each. Retain each distinct reason for T3. With no change, select nobody and list all four deferred.
  - Inspect one real [D15 trace](PROGRESS.md#d15-runtime-evidence). Read retrieved evidence from `QueryTrace.ranking` and citations from `result.citation` when present. Q2 ranks both refund and warranty (scores 1 and 0) and cites only refund. Q8 abstains with two ranked candidates. Show the rule used for ranked candidates and explain any difference from the toy edges. Keep the T1–T4 exercise separate from the Q1–Q10 runtime cases.
  - For a modified or removed clause, follow its old document ID, revision ID and passage index to the reviewed D16 key. Keep the run/query and snapshot evidence behind each reason. A stable key survives a passage reorder. Check a different document with the same key, duplicate edges and an unknown section mapping. Prevent cross-document matches and flag unresolved mappings.
  - Preserve the complete query universe independently of the traces. Selected and deferred sets must be disjoint and cover it. Report missing traces or skipped stages separately from observed empty results. Omitted cases remain `NOT_RUN`. Show why a new G1 has no old dependency for T4 and why the mandatory Q7 check still applies independently. Keep expected answers, evaluator verdicts and injected fault labels out of selection.
  - **Planned checks (Windows, repository root)** Run the focused selector test at its approved path, then `.\.venv\Scripts\python.exe -m pytest -q tests/test_traces.py tests/test_sections.py` and `.\.venv\Scripts\python.exe -m pytest -q`. See [shared setup and Linux commands](DEVELOPMENT.md#shared-setup-and-checks). Record actual commands, counts, exit codes and the example output. The [D16 checks](PROGRESS.md#d16-sign-off-checks) recorded 211 passing tests.
- **Scope / deferred work** Use local synthetic evidence and ordinary Python dictionaries and sets. Preserve earlier traces, revision history and reviewed section keys. Leave matching new content, budgets and audits to D18, benchmark metrics to D19 and fault simulation to D20. No graph database, external services, release decisions or new dependencies.
- **Evidence and sign-off** Show the observed trace, section match and selected query with its reason. Explain how set union handles duplicates and how the cost depends on the number of observations and matching IDs. I independently check the sets, explain the T4 gap and answer two teach-back questions. I own my [learning log](LEARNING_LOG.md). Record actual results in [PROGRESS.md](PROGRESS.md) at [day sign-off](../AGENTS.md#sign-off-the-day).
- **If blocked** Start with a reviewed pair of revisions and the available trace evidence. List uncovered query IDs and the exact missing mapping or observation. Keep the ticket open if no selection reason can be traced to a real observation.
- **Done when** I can reproduce the selected and deferred sets, follow a selection reason back to its original passage, distinguish retrieval from citation and explain why an omitted query can still be affected. I review the test evidence and sign off D17.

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

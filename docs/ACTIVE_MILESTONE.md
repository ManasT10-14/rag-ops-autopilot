# Active milestone — change this page as you progress

**Week:** 3 — Impact and evidence (22–28 December 2026)
**Target:** trace, section diff, observed-lineage selection, a bounded additional signal and auditable benchmark; controlled fault.
**Current ticket:** Day 16 — [D16: Compare document sections](plans/WEEK_03.md#d16--day-16-compare-document-sections-23-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026), [D06 — DONE](PROGRESS.md#d06-sign-off--19-december-2026), [D07 — DONE](PROGRESS.md#d07-sign-off--20-december-2026), [D08 — DONE](PROGRESS.md#d08-sign-off--20-december-2026), [D09 — DONE](PROGRESS.md#d09-sign-off--20-december-2026), [D10 — DONE](PROGRESS.md#d10-sign-off--20-december-2026), [D11 — DONE](PROGRESS.md#d11-sign-off--21-december-2026), [D12 — DONE](PROGRESS.md#d12-sign-off--21-december-2026), [D13 — DONE](PROGRESS.md#d13-sign-off--22-december-2026), [D14 — DONE](PROGRESS.md#d14-sign-off--22-december-2026), [D15 — DONE](PROGRESS.md#d15-sign-off--25-december-2026) and [D16 — DONE](PROGRESS.md#d16-sign-off--26-december-2026)

## Today's ticket

- **Goal** Explain how the same logical section can have different evidence in two revisions, and how a whole document can change while one clause stays identical.
- **Deliverable** A deterministic local comparison of two immutable revisions of one document. Show the document ID, old and new revision IDs, explicit stable section keys, exact content hashes for each side present and a readable list of added, removed, modified and unchanged sections. Report unknown correspondence when the mapping is unsupported.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 16](RAGOps_28_Day_Codex_Ownership_Guide.md#day-16--detect-which-sections-changed), the [NovaCart revisions](plans/SHARED_EXAMPLE.md#knowledge), [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference), [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability) and [ADR-003](DECISIONS.md#adr-003--sqlite-persistence-with-a-portable-registry-contract). Read [D15 trace evidence](PROGRESS.md#d15-runtime-evidence) and the [Week 2 verdict](PROGRESS.md#week-2-gate-evidence). D15 was signed off on 25 December 2026. The [next action](PROGRESS.md#latest-development-checkpoint) selects D16. GitHub records the [Week 2 merge](https://github.com/ManasT10-14/rag-ops-autopilot/pull/2) on 23 December 2026 despite the older pending-approval note in PROGRESS.md. Use the [master problem statement](RAGOps_Autopilot_2.0_Master_Problem_Statement.md) for B07 (section changes), the document and section identities needed by D01/D02, and the diff portion of S02.
- **You do first (5–15 minutes)** Draw two dictionaries for refund-policy. Use R1 with refund 30 days and warranty 12 months, then R2 with refund 14 days and warranty 12 months. Predict the status and hash comparison for each key. Try adding a gift-card clause to a practice revision and removing the warranty in another. Keep the real G1 in its own document. What can you conclude if a heading changes and you have no reliable key mapping?
- **Ask Codex (plan first)** Inspect [models.py](../ragops/models.py), [registry.py](../ragops/registry.py), [retrieval.py](../ragops/retrieval.py), [traces.py](../ragops/traces.py) and the [model](../tests/test_models.py), [registry](../tests/test_registry.py) and [trace](../tests/test_traces.py) tests. Propose the smallest local comparison using reviewed fixture keys and the actual revision text. Explain the files, functions, inputs, output, negative case, risks and dependencies. A passage index locates evidence within one revision. Show how stable keys will survive reordered passages. Wait for my plan approval, then run a focused failing behavior test and show the failure. Stop for my test review and explicit implementation approval.
- **Planned acceptance checks**
  - R1 → R2 must show only `refund` modified (30 → 14 days) and `warranty` unchanged (12 months). Added and removed sets are empty. Show both revision IDs, the changed refund hashes and matching warranty hashes. I can locate both original clauses using their revision-specific evidence.
  - A reviewed new key appears once as added. A removed key appears once as removed with its old evidence still readable. Repeating the same revision produces only unchanged keys. Reordering explicitly keyed clauses preserves each key's classification when its exact text stays the same.
  - If section correspondence is missing or ambiguous, report it as unknown. Keep G1 separate from the refund document. A heading or formatting edit alone cannot establish a harmful regression. Explain what exact text the hash covers and how a title edit affects it.
  - Repeat the comparison and verify identical output and intact original text, IDs, observations and registry history. Show the actual old/new results and explain the cost of comparing keys and hashing text.
  - **Planned commands (Windows, repository root)** Run the new focused test at its approved path, then `.\.venv\Scripts\python.exe -m pytest -q tests/test_models.py tests/test_registry.py tests/test_traces.py` and `.\.venv\Scripts\python.exe -m pytest -q`. See [shared setup and Linux commands](DEVELOPMENT.md#shared-setup-and-checks). Record commands, counts and exit codes. The [D15 sign-off checks](PROGRESS.md#d15-sign-off-checks) establish the 199-test baseline.
- **Scope / deferred work** Use hand-written synthetic fixtures and the standard library. Preserve revision identity, storage contracts and trace behavior. No schema changes or new dependencies without approval. Leave test selection to D17 and later tickets. Defer PDF parsing, model summaries, semantic matching and release decisions. Keep evaluator gold and fault labels outside the comparison.
- **Evidence and sign-off** Show a real section comparison and the no-change control. I independently compare a pair with my prediction, inspect the old revision, and explain the difference between a heading rename and a clause edit. Ask two teach-back questions. Record actual evidence and limitations in [PROGRESS.md](PROGRESS.md). I write my [learning log](LEARNING_LOG.md) and authorize [day sign-off](../AGENTS.md#sign-off-the-day) separately.
- **If blocked** Limit comparison to exact text under reviewed keys. Mark unsupported mappings unknown and record the smallest missing example or failing check. A hash alone cannot establish meaning.
- **Done when** I can verify all four categories, a duplicate control and an unknown mapping against the fixtures, confirm the historical revisions are intact, review the test results and sign off D16.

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

# Active milestone — change this page as you progress

**Week:** 3 — Impact and evidence (22–28 December 2026)
**Target:** trace, section diff, observed-lineage selection, a bounded additional signal and auditable benchmark; controlled fault.
**Current ticket:** Day 15 — [D15: Record structured traces](plans/WEEK_03.md#d15--day-15-record-structured-traces-22-dec-2026)
**State:** DONE
**Completed tickets:** [D01 — DONE](PROGRESS.md#d01-sign-off--13-december-2026), [D02 — DONE](PROGRESS.md#d02-sign-off--13-december-2026), [D03 — DONE](PROGRESS.md#d03-sign-off--14-december-2026), [D04 — DONE](PROGRESS.md#d04-sign-off--19-december-2026), [D05 — DONE](PROGRESS.md#d05-sign-off--19-december-2026), [D06 — DONE](PROGRESS.md#d06-sign-off--19-december-2026), [D07 — DONE](PROGRESS.md#d07-sign-off--20-december-2026), [D08 — DONE](PROGRESS.md#d08-sign-off--20-december-2026), [D09 — DONE](PROGRESS.md#d09-sign-off--20-december-2026), [D10 — DONE](PROGRESS.md#d10-sign-off--20-december-2026), [D11 — DONE](PROGRESS.md#d11-sign-off--21-december-2026), [D12 — DONE](PROGRESS.md#d12-sign-off--21-december-2026), [D13 — DONE](PROGRESS.md#d13-sign-off--22-december-2026), [D14 — DONE](PROGRESS.md#d14-sign-off--22-december-2026) and [D15 — DONE](PROGRESS.md#d15-sign-off--25-december-2026)

## Today's ticket

- **Goal** Learn to read a structured trace of one reference request and identify where eligibility, ranking, evidence selection and the response are observed.
- **Deliverable** A small local trace record from the existing reference pipeline, readable as JSON or terminal output, for an answered request and an abstained or incomplete request. It connects actual request context, source revisions and selected evidence to run, query, frozen snapshot and configuration identities.
- **Read first** [AGENTS.md](../AGENTS.md), [Guide Day 15](RAGOps_28_Day_Codex_Ownership_Guide.md#day-15--record-a-trace-you-can-read), the [Week 3 plan and gate](plans/WEEK_03.md#week-gate-check-on-the-last-day), [D14 review and Week 2 gate evidence](PROGRESS.md#week-2-gate-evidence), [D11 retrieval](PROGRESS.md#d11-sign-off--21-december-2026) and [D13 frozen identities and comparisons](PROGRESS.md#actual-frozen-knowledge-and-run-identities). Week 2 gate is MET (22 December 2026): 150 focused and 190 full-suite tests passed at D14 sign-off, nine visible cases passed, deliberate harmful and benign controls were verified and all three snapshot identities and eight manifest/gold pairs were reproduced. See the [actual D14 sign-off and limits](PROGRESS.md#d14-sign-off--22-december-2026). The reviewed Week 2 merge to main requires separate approval. Consult the [NovaCart tutorial checks](plans/SHARED_EXAMPLE.md#tutorial-checks--learn-these-then-create-independent-cases-yourself), [D01 product decisions](DECISIONS.md#d01--product-decisions-for-the-four-week-novacart-pilot) and [ADR-001](DECISIONS.md#adr-001--start-with-a-deterministic-local-reference), [ADR-002](DECISIONS.md#adr-002--revision-identity-and-immutability) and [ADR-003](DECISIONS.md#adr-003--sqlite-persistence-with-a-portable-registry-contract). Focus on A05/A06 (simulated local instrumentation), C19 (answer provenance), G02 (retrieval-trace reconstruction) and J18 (reproducibility identities) in the [master problem statement](RAGOps_Autopilot_2.0_Master_Problem_Statement.md).
- **You do first (5–15 minutes)** Handwrite a five-step Q2 trace: query ID and local run/configuration IDs, purchase date 2026-11-10, known cutoff 2026-11-12, global scope and the R1/R2 refund-history snapshot K1; eligibility (predict R2 and why R1 is superseded); ranked passages and scores; chosen source/revision/passage; actual answer status. Run Q2 with the existing public interface and compare your prediction with the output. Follow at least one field to the code that creates it. Predict which fields are absent if the purchase date is missing (Q5): the exact clarification is observable, the later ranking and citation are absent. Also predict Q8's abstention for delivery fee. Keep your private cases and labels separate.
- **Ask Codex (plan first)** Inspect [resolver.py](../ragops/resolver.py), [retrieval.py](../ragops/retrieval.py), [snapshots.py](../ragops/snapshots.py), [comparison.py](../ragops/comparison.py), and the existing [resolver](../tests/test_resolver.py), [retrieval](../tests/test_retrieval.py) and [comparison](../tests/test_comparison.py) tests. The present resolver reports a per-document decision and the answerer reports ranked candidates and selected evidence; propose the smallest way to capture actually executed eligibility decisions and exclusions, stage observations and results, with runtime-safe request/snapshot/configuration IDs. Explain the proposed files, inputs/outputs, how existing callers and frozen history are preserved, tests and risks. Keep the ordinary query path independent of evaluator gold, expected responses and injected fault labels, including the trace identity and fields. Wait for my plan approval; write and run a focused failing acceptance test, wait for my test review and implementation approval, then implement the approved slice.
- **Planned acceptance checks**
  - Run real Q2 on K1. Expect the trace to identify the run, query, exact snapshot and configuration/version, input dates and scope, the eligible R2 revision and the observed R1 exclusion reason, ranked refund and warranty passages (scores 1 and 0 in the isolated refund history), and selected R2 refund passage 0, source and citation with ANSWERED status and actual clause Refund 14 days. IDs must refer to the actual run inputs and observed evidence. Only a stage that actually ran can establish its result.
  - Run Q5 (missing purchase date) and/or Q8 (unsupported delivery fee). Q5 must preserve the exact D01 clarification and no selected citation; eligibility/ranking stages that did not execute are explicitly unknown or absent. Q8 must preserve ABSTAIN and no fabricated answer or citation; capture the actual reason and any candidates produced. Test a missing stage explicitly, distinguish unobserved information from a genuinely observed empty list and retain a useful trace status when a request cannot complete.
  - Show that traced and ordinary retrieval have the same answer status, reason, answer, citation, candidate order and scores for equivalent inputs. No expected answer, gold, evaluator label or private input is passed into runtime trace capture. Keep snapshot identities and original observations intact and identify the actual reference/configuration version used. If source changes yield a new version digest, preserve the recorded old evidence and the manifest mismatch protection.
  - Produce an actual readable trace for each case. Link each key field to the function that observed it. Use actual synthetic IDs and evidence; timing is optional only when measured. Plan a focused trace test path, confirm existing retrieval/resolver/comparison tests still pass, then run the full suite. **Planned commands (Windows, repository root)** `.\.venv\Scripts\python.exe -m pytest -q tests/test_resolver.py tests/test_retrieval.py tests/test_comparison.py` and `.\.venv\Scripts\python.exe -m pytest -q`; run the new focused trace test at its agreed path. See [shared setup and Linux commands](DEVELOPMENT.md#shared-setup-and-checks). Record the actual commands, counts and exit codes. The published D14 baseline is 190 tests.
- **Scope / deferred work** Local, deterministic instrumentation only. Use the existing Python standard library and immutable snapshot/revision records. Retain narrow global duration-question support and the documented in-memory snapshot/manifest limit. No external telemetry, service, server, credentials, production monitoring, invented timing or token/cost metrics. Section diff, lineage selection, benchmark and controlled fault fixtures belong to D16–D20. No new dependencies or database schema changes without separate approval.
- **Evidence and sign-off** Show the real terminal or JSON trace, focused and full-suite results, and a simple explanation of how the request reaches its citation or abstention. I independently run a case, compare with my prediction, explain which evidence was observed and what remains unknown, and answer the teach-back questions. Record actual results and bounded feature scope in [PROGRESS.md](PROGRESS.md); I own my [learning log](LEARNING_LOG.md). Sign off the day separately under [AGENTS.md](../AGENTS.md#sign-off-the-day).
- **If blocked** Capture core observed eligibility and chosen evidence IDs with run/query/snapshot/configuration links first. Mark missing stages honestly and record the precise missing observation or failing check. Do not invent exclusions, timings or downstream results. Keep the ticket open if the required successful and incomplete/abstained traces cannot be verified.
- **Done when** I can follow a real request from its pinned inputs through eligibility, ranking and selected citation and read a second trace showing an honest abstention or missing stage. The existing reference behavior and gold separation are verified, tests pass, and I independently review and sign off D15.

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

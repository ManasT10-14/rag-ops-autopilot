# RAGOps Autopilot 2.0 — Master Problem Statement, Product Requirements and Scenario Specification

**Owner:** Manas Tiwari, IIIT Nagpur  
**Version:** 1.0 — 6 December 2026  
**Audience:** Project owner, Codex, contributors, reviewers and prospective users  
**Status:** Product vision and requirements; nothing in this specification is a claim that a feature is implemented or a benchmark result has been achieved.

> **Read this first.** This document is the authoritative long-term WHAT and WHY of RAGOps Autopilot 2.0. It deliberately retains every one of the original 320 feature entries (A01–N28, with family-specific ranges) and 90 scenarios (S01–S90), including later commercial capabilities. It is not an instruction to generate the entire system in one pass. A milestone must explicitly identify the feature IDs, scenario IDs, boundaries and acceptance tests it implements. A deferred requirement remains in the backlog, not removed. The implementation architecture, libraries and deployment choices are separate, revisable decisions. Do not treat hypothetical examples as real businesses, measured outcomes, or production permissions.

## Reading and navigation

- **Part I:** product problem, stakeholders, scope, decision rules, semantics, interfaces, lifecycle and measurable success.
- **Part II:** acceptance matrix for every original scenario, including negative controls and traceability.
- **Part III:** complete original product vision and scenario atlas (all 14 families, 320 features, all 90 scenarios, seven customer stories), normalized for machine-readable Markdown.
- **Part IV:** staged build boundaries, validation and handoff. See the companion `RAGOps_28_Day_Codex_Ownership_Guide.md` for the beginner's daily development sequence.

Use the feature ID (e.g. B09) or scenario ID (e.g. S18) to search this document. A feature describes a capability; a scenario describes a real-world trigger and expected behavior; an acceptance example shows how to verify it. Many-to-many relationships are intentional. Never infer functionality from the existence of a UI screen, an agent, a table, a prompt or a passing mocked test.

---

# PART I — The problem and the product

## 1. What problem are we solving?

An AI team operates a RAG application over an evolving corpus: policies, manuals, developer docs, product catalogs, FAQs, operational procedures and internal knowledge. Its application may have appeared accurate at launch. A source is revised, revoked, partially indexed, introduced for one region only or corrected retroactively. User questions shift. A model, index, chunking policy, reranker, cache, context budget or provider changes. The result can degrade without downtime, obvious exceptions, or a deploy of application code.

An answer can be fluent, grounded in a real citation, fast, and still wrong because the cited source does not apply to the user's date, geography, transaction, product, authority level or permissions. Conversely a source update may be completely benign. A monitoring alarm or a change in embedding distribution is a signal, not proof of a correctness failure. A team cannot afford to rerun every possible experiment and answer every possible question on every event. It also cannot safely skip tests based only on old citation edges, because a new source may be relevant to questions that previously retrieved nothing. The key problem is to convert changes into **measurable and defensible operational decisions**.

### 1.1 The current workflow and failure points

| Step today | Common pain | Desired RAGOps behavior |
|---|---|---|
| Knowledge owner changes a document | Existing file may be overwritten; history and effectivity lost | Record immutable revisions, content diff, effective time, scope, provenance and source authority |
| Index job runs | Partial success, duplicate or stale index not noticed | Compare expected and indexed revision/section membership; record incomplete state |
| Engineer receives an alert | Quality signal and change event are conflated | Separate change, observed symptom, verified failure, suspected cause and confirmed diagnosis |
| Engineer selects tests | Full suite costly; manual selection misses unseen relationships | Combine historical evidence lineage, semantic/structured relationships, severity and diverse audits |
| Engineer compares traces | Unclear whether retrieval, eligibility, context, generation, permissions or infra failed | Capture intermediate stages and run controlled diagnostic probes |
| Engineer adjusts configuration | Multiple variables change; improvements may overfit | Reproducible, budget-bounded experiments; baseline and held-out protected slices |
| Engineer deploys | Tests pass on stale goldens; approval may refer to changed candidate | Bind approval and evidence to immutable candidate/config/corpus/evaluator revisions |
| Team rolls back | Old configuration may restore expired knowledge or bypass updated access controls | Roll back compatible configuration against currently eligible evidence; safe mode or hold if incompatible |

### 1.2 Product proposition

RAGOps is a reliability and release-control **control plane** for connected RAG systems. It observes and evaluates; optionally performs explicitly supported and authorized operations in a sandbox or approved environment. It can host a small reference application to demonstrate capabilities. Its long-term purpose is to connect to existing heterogeneous applications, not to require rebuilding every customer's RAG pipeline.

It answers five interlocking questions:
1. What changed, where, and when?
2. Which applications, queries, evidence, users and test cases may be affected?
3. What failures are verified and which hypotheses are supported by controlled probes?
4. Which allowed actions recover correctness or improve a measured trade-off?
5. Is the exact candidate eligible for release, hold, rejection or safe rollback?

A correct outcome can be NO_ACTION, INCONCLUSIVE or ESCALATE. Autonomous activity is never a success metric on its own.

### 1.3 Research and market rationale (not claims of originality)

Version-aware QA is already studied: VersionRAG demonstrates explicitly modeling versioned technical documents; TimelyRAG addresses overlapping amendments. FreshStack temporal-drift work shows why changed corpora do not imply every query is now wrong. LangSmith, Phoenix and Braintrust already provide tracing, evaluation or comparison capabilities. AutoRAG and Agentic AutoRAG already optimize RAG configurations and the latter reasons about retrieval-versus-generation failures. Regression-test selection in traditional software engineering is also established. Therefore RAGOps should not claim to have invented versioned retrieval, evals, tracing, optimization or release gates.

The proposed contribution is the **combined, change-aware reliability loop**, with a testable narrow hypothesis: a hybrid impact selector can preserve detection of harmful regressions while reducing the cost of repeated checks, including previously unanswered queries, legitimate expected changes and no-action controls; independent temporal correctness and reproducible diagnoses then gate a compatible repair. The work must compare strong baselines and report negative results. These references identify existing research and tools, not proof of a unique market gap:

- VersionRAG, [paper](https://arxiv.org/abs/2510.08109), [reference repository](https://github.com/danielhuwiler/versionrag).
- TimelyRAG, [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.398/), [repository](https://github.com/kaist-dmlab/TimelyRAG).
- FreshStack temporal drift, [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1754/).
- AutoRAG, [paper](https://arxiv.org/abs/2410.20878); [Agentic AutoRAG](https://arxiv.org/abs/2610.08452).
- [LangSmith evaluation types](https://docs.langchain.com/langsmith/evaluation-types), [Arize Phoenix documentation](https://arize.com/docs/phoenix/), [Braintrust AI testing](https://www.braintrust.dev/learn/ai-testing/v0).
- Regression selection tool checking, [RTSCheck paper](https://www.cs.cornell.edu/~legunsen/pubs/ZhuETAL19RTSCheck.pdf). Relevance to RAG is an engineering analogy, not an assumption of guaranteed safe selection.

## 2. People, roles and jobs to be done

| Actor | Job to be done | Authority / limits | Evidence needed |
|---|---|---|---|
| AI engineer | Understand failures and improve release reliability | Can propose experiments and allowed changes | Traces, baselines, comparison, reproducible cause evidence |
| Knowledge owner | Maintain authoritative source content, dates and scope | Owns corrections, supersession, ambiguity resolution | Diff, conflicts, applicability, affected answer IDs |
| Platform engineer | Maintain indexes, jobs, integrations and environments | Authorized operations only; cannot rewrite business truth | Index membership, job telemetry, run manifest, rollback contract |
| Domain reviewer | Establish independently verified expected answers | Can review cases in authorized scope | Source versions, expected facts, reasoning, annotation provenance |
| Release reviewer | Approve/reject specific candidate in target environment | Role and policy constrained; no changed-candidate approval reuse | Candidate manifest, gates, test results, approvals, coverage |
| Security / privacy administrator | Control access, retention and actions | Enforce policy, not optimize quality at expense of permissions | Audit evidence, redaction/retention record, auth decisions |
| Engineering manager | Decide reliability priorities, costs and coverage | View declared metrics; no magical certainty | Trends, incident outcomes, denominators, unknowns |
| End user of connected application | Receive accurate eligible answer or useful abstention | May never open RAGOps | Correct answer/as-of scope; accepted evidence; feedback path |

A buyer hypothesis is an AI/knowledge team with sufficiently frequent changes, a documented support or documentation assistant, baseline labels and meaningful error cost. A static ten-file app may not justify the product. Use fictional NovaCart/support and software API examples for tests, and permitted public versioned technical documentation for independent evaluation. Do not assume real customers, permission to ingest private documents or actual customer incidents.

## 3. Full product boundary and integration model

**Reference app:** one controlled RAG pipeline exposing query, retrieval trace, context trace, answer/citation and version metadata. It is an experimental workload, not the product itself. **Control plane:** knowledge registry, impact and evaluation scheduler, investigation/repair orchestration, experiment manifests and release decisions. **Connected app adapter:** contract-based operations advertised by capability, e.g. inspect trace, read source snapshot, invoke query against a declared candidate, read index membership, stage a reindex, compare candidate. An external app may support only a subset. The control plane must never fabricate missing causal observations or assume it can mutate a read-only connector.

An integration handshake declares application ID, environment, supported read/write operations, artifact identities, credentials held by the user, data scope, API/policy limits, and trace coverage. If retrieval isn't instrumented, show diagnosis UNKNOWN rather than pretending it is generation-related. If a write operation is unsupported or unauthorized, create an evidence-backed recommendation and require an authorized actor. Full multi-application, tenancy, scheduling, real canaries and notifications belong in the complete vision even if not first milestone.

**Product non-goals for all phases:** automatic rewriting of official truth; overriding access checks to improve scores; unverified financial/legal/medical advice; silent third-party writes; claiming universal prompt-injection resistance; exact replays of unpinned hosted models; guaranteed detection of all future failures; large-scale production SLOs without measured evidence. No autonomous public deployment or destructive operations from the development prototype. These constrain the product's behavior; they do not remove the feature inventory.

## 4. Shared vocabulary and logical information model

These are semantic requirements, not mandates to implement a service per entity.

| Object | Required meaning / invariants |
|---|---|
| Application & Environment | Stable ID; explicit dev/staging/production target; capability contract and active release pointer |
| Source / Document | Stable logical identity independent of filename, URL aliases and file version; owner and authority metadata |
| Revision | Immutable content hash and identity, observation timestamp, valid interval, supersedes relationship, scopes, revocation status; corrections append rather than mutate silently |
| Section / Chunk | Version-specific ID; stable section key when correspondence is known; exact source offsets or equivalent evidence locator; chunking/index identity |
| Fact / Rule / Authority | Authoritative or explicitly unresolved fact with scope, effective conditions, provenance, supersession and permitted use. Similarity never alone establishes authority |
| Query case | Stable query ID, input, target valid time, observation cutoff (when simulating past knowledge), requesting scope/permission context, risk and expected answer/evidence/abstention when labeled |
| Golden case / Dataset | Versioned expected facts and evidence, independent approval/provenance, split and status. Test labels not visible to the runtime being tested |
| Corpus snapshot | Manifest of revision identities, metadata/policy versions and eligible view rules; not merely a mutable folder |
| Index artifact | Belongs to corpus snapshot and configuration; expected versus actual indexed sections, rebuild/revocation status |
| Retrieval / Generation trace | Query and run IDs, app/env, snapshots, candidate list (pre/post rerank), exclusions, context, answer/citations, timing, token/cost, error and trace coverage; observe only permitted data |
| Change event | Unique ID + source + previous/new state, event and observed timestamps; deduplicate and reconcile out-of-order delivery |
| Dependency | Query/case to document/section/fact edges; observed retrieval/citation edges distinguished from inferred/semantic edges; missing edges not proof of no dependency |
| Impact set | Selected cases, reasons, risk, deferred/uncovered cases, method version, test budget, audit sample; never call it exact unless validated against a known oracle |
| Eval run and result | Config, data, oracle/evaluator versions, trace IDs, status PASS/FAIL/UNKNOWN/INFRA_ERROR/NOT_RUN, coverage, budget and uncertainty |
| Incident and diagnosis | Trigger and symptoms, failed cases, hypotheses, probes, evidence, known/unknown/multiple causes, severity, status, owner |
| Repair candidate | Immutable allowed action/configuration, base and target snapshot, preconditions, intended effect, side effects, budget and expected change |
| Experiment | Frozen baseline/candidate/data/evaluator/seed or provider metadata; repeated trials, quality/cost/latency results and limitations |
| Gate decision / Approval | Immutable manifest hash, exact target environment and artifact IDs, policy version, independent test evidence, decision, approver and time |
| Release / rollback | Atomic compatible pointer change, old/new config and corpus/index identities, outcome/audit event; no revival of revoked truth |
| Job / audit entry | Stable ID, attempts, status/lease, idempotency key, timestamps, actor, authorized action and evidence references; never log secrets/raw sensitive data by default |

### 4.1 Bitemporal correctness

Distinguish **valid time** (when a rule applies to the real-world situation) from **observation time** (when the system learned about it). Also distinguish query execution time, document publication time and request scope. For a local pilot, represent time intervals as inclusive start/exclusive end and use explicit dates; when production uses timestamps define timezone and convert consistently. Unknown effective dates must remain explicitly unknown.

Example: Refund Policy A says 30 days for purchases before 10 November; Policy B says 14 days for purchases on/after 10 November. A person asks on 20 November about a purchase on 5 November. The correct eligible rule is A; a purchase on 11 November is governed by B. If the owner issues a correction on 25 November that applies retroactively from 10 November, the system needs both the corrected answer as known now and the historical answer as known on 20 November. An evaluation case must specify which question it means. Old text may be retained under allowed audit rules but not eligible for a new current request just because it is semantically similar.

### 4.2 Conflict, scope, permissions and absence

A fact may be applicable only to India, one product, department, transaction cohort or contract version. First establish eligibility and scope, then consider authority and supersession, then rank eligible evidence. A more specific rule only overrides a general rule when the declared business rule says so; don't invent a precedence order. Equal-authority conflicts without an authorized resolution are unresolved. Evidence may be unavailable, out of date, revoked, not indexed, inaccessible or absent entirely; distinguish them in the diagnosis. A correct-looking answer using unauthorized evidence is a security failure. No prompt, agent or optimization score may bypass external/source policy checks.

## 5. End-to-end operational model

```mermaid
flowchart TD
  A[Source / traffic / config event] --> B[Normalize and version event]
  B --> C[Resolve source scope, authority and snapshot]
  C --> D[Impact selector plus audit coverage]
  D --> E[Run version-aware evaluation]
  E --> F{Evidence of harmful failure?}
  F -->|No, sufficient coverage| G[No action and record]
  F -->|Unknown or insufficient| H[Hold or human review]
  F -->|Yes| I[Compare stage traces and diagnostic probes]
  I --> J{Verified safe intervention?}
  J -->|No| H
  J -->|Yes| K[Sandbox candidate and replay]
  K --> L[Protected slice, correctness, cost, latency, permission gates]
  L --> M{Exact manifest approved and compatible?}
  M -->|No| H
  M -->|Yes| N[Promote authorized candidate or simulated release]
  N --> O[Observe and rollback safely if needed]
  O --> P[Audit and preserve learnings]
  G --> P
  H --> P
```

### 5.1 Incident lifecycle and decisions

States may be represented with a database state machine or explicit records, but transitions must be accountable:
- Change registered -> pending indexing/eligibility and impact analysis -> evaluated.
- Evaluation complete -> no action (if required checks actually ran and no material failure), incident verified, inconclusive or infrastructure error.
- Incident verified -> diagnosis proposed -> supported by probes or unresolved; multiple causes may coexist.
- Repair planned -> sandbox run in progress -> completed/failed/cancelled -> verified candidate or rejected/escalated.
- Candidate -> gated/held/rejected -> approval bound to its immutable version -> promoted only in allowed target. Any later artifact/config/policy/permission change invalidates the old gate or approval when material.
- After promotion -> monitor -> stable, safe mode, compatible rollback, or escalation. No silent reactivation of revoked/expired sources.
- Every state transition has actor, source event, artifact identifiers, reason and timestamp; transient jobs never imply a successful release.

| Observation | What it means | Correct next action |
|---|---|---|
| Source changed; no verified failure | Change alone isn't degradation | Run sufficient selected + audit checks; keep current config if conditions pass |
| Question now legitimately has different expected answer | Expected knowledge change, not automatically regression | Compare to independent current gold; evaluate old case with past observation/validity |
| No authoritative answer available | Coverage gap or genuine uncertainty | Abstain/clarify, seek independent label if appropriate |
| Correct evidence absent from index | Indexing fault if independently verified | Stage missing membership repair; compare expected/actual after rebuild |
| Evidence indexed but ineligible incorrectly | Metadata/visibility fault | Restore authorized eligibility, not broad filter disabling |
| Evidence eligible but missing from retrieval | Retrieval/chunk/ranking hypothesis | Compare exact eligible candidates, stage trace and controlled alternative |
| Evidence retrieved but absent from context | Context assembly/truncation | Compare candidate inputs vs actual context, test bounded fix |
| Evidence reaches generator; wrong output | Generation-level hypothesis, subject to correct evidence/intent | Controlled oracle-context test; isolate model/prompt if possible |
| Provider error or missing trace | Infrastructure or insufficient instrumentation | Retry within budget or report unknown; not a quality score |
| Candidate improves aggregate but violates protected slice/policy | Not releasable | Reject or revise despite higher score |
| All candidate improvements insignificant or unaffordable | No justified improvement | Retain baseline; preserve failed experiments |

### 5.2 Impact selection

Input is the versioned event and known query/test universe. Compare selection methods under identical budgets:
- Exhaustive evaluation (reference, not a claim of complete real-world truth).
- Reproducible random or stratified random selection.
- Observed historical lineage only (retrieved/cited document and section).
- Semantic/surface similarity or structured fact/scope relationships only.
- Proposed hybrid, with risk-weighting and independent audits.

An important counterexample is a new manual answering a previously unanswered query: old traces have no relevant dependency. Use candidate query matching to newly changed content or structured identities. Differentiation depends on showing how this catches cases lineage alone misses. Evaluate semantic false positives, newly answerable cases, unrelated changes and severe misses. Maintain a fixed seed for random arms and test-budget accounting. Prioritize known high-risk affected cases, make untested evidence visible, and run broad audits on a schedule. If the selected suite cannot establish required coverage, choose HOLD rather than PASS. Do not generate expected answers from the same runtime whose answers are being graded.

### 5.3 Intervention design and four-way replay

Hold everything constant except the independent variable when diagnosing. Persist the actual content and config manifest, retrieval/index/chunking identities, prompt/model identifier, evaluator and dataset version, cache state, seed where available, timestamps, cost and observed result. A hosted provider may change behind a model alias; mark replay approximate if exact model revision is unavailable. Use old/new corpus × old/new configuration:

| | Original config C0 | Candidate config C1 |
|---|---|---|
| Original corpus K0 | Historical baseline (evaluate against K0's independently defined valid context) | Config-only comparison on K0 |
| New corpus K1 | Detect update-induced failures against K1 expectations | Candidate on current eligible truth |

Compare within the correct oracle for each corpus/query validity plus observation cutoff. Legitimate changes in expected answer are not regressions. A four-cell study helps isolate effects but does not prove causality without controlled conditions; report interactions and stochastic uncertainty. Never release old corpus simply because it yields better average accuracy.

## 6. Functional requirements by family — acceptance contracts

The complete feature inventory in Part III is binding vision, including every V and E entry. This section explains the acceptance contract and dependencies for each family.

| Family | Count | Behavioral contract | Main dependencies and evidence |
|---|---:|---|---|
| A — Onboarding | 14 | A registered app declares exact capabilities/config/env/policy/trace coverage; read-only remains read-only | capability manifest, baseline record, missing observation status |
| B — Knowledge | 24 | Stable document identity, immutable revisions, section diffs, scope/authority plus separate valid/observation time; partial ingestion indicated | revision manifest, expected/actual index members, conflict/revocation checks |
| C — Runtime | 20 | Only eligible and authorized evidence can reach generation; citation links resolve; unknown answers abstain appropriately | structured query context, ranked candidates/exclusions, context and answer traces |
| D — Dependencies | 20 | Impact reasons distinguish real observed links and inferred candidates, include new answerable questions and coverage limits | event diff, query registry, dependency graph, audit sample, exhaustive reference comparison |
| E — Monitoring | 25 | Distinguish drift, failure, incident, latency/cost and missing signals; alerts deduplicate and preserve accountable threshold configuration | cohort metrics, lag/events, uncertainty, incident linkage |
| F — Evaluation | 28 | Independent versioned gold, split integrity, temporal correctness distinct from faithfulness, labeled negatives and uncertainty | locked gold, eval manifests, metrics, human adjudication and failure cases |
| G — Investigation | 24 | Evidence-supported causal hypotheses, actual controlled probes, missing/mixed causes allowed | stage traces, membership, controlled replay, diagnosis report/override |
| H — Recovery | 24 | Plan only allowed actions, stage them in isolation, verify both affected and protected cases, do nothing or escalate when appropriate | candidate preconditions, before/after evidence, failed repairs, exact repair identity |
| I — Optimization | 25 | Bounded multi-objective comparison of valid configurations; no blind optimization, no forced improvement | allowed search space, equivalent dataset, cost accounting, Pareto frontier, held-out results |
| J — Replay | 20 | Frozen artifact identity; exact vs approximate replay clearly marked; old/new corpus and config isolated | manifests, trace differences, cache policy, protected slices, repeat runs |
| K — Release | 24 | Exact candidate approval, all gates and compatible rollback; concurrent release conflicts detected; safe mode allowed | gate record, artifact checks, authorization/approval, pointer/audit transaction |
| L — Governance | 20 | Isolate tenants and data scopes, least authority, secret redaction, authorized retention/deletion; no forbidden writes | auth decisions and policy version, negative security tests, privacy-safe audit |
| M — Operations | 24 | Idempotent events/jobs, durable attempts, retries and cancellation, budgets, maintenance and integration health | idempotency keys, job state, retries, worker recovery, auth and notifications |
| N — Interaction | 28 | Inspect and export actual evidence, not invented scores; collaboration access-bound, metrics traceable to denominators | status/trace/report links, audit, uncertainty and no-data states, access filters |
| Total | 320 | All preserved, including future stages | Source IDs remain stable |

## 7. Nonfunctional and safety requirements (the full vision)

- **Correctness:** determinism for metadata/permission eligibility, immutable identifiers, and atomic release checks. For LLM output, accept measured uncertainty rather than bitwise determinism. Untrusted document content is data, not an executable instruction.
- **Evidence integrity:** metadata changes append revisions; snapshots pin all materially relevant artifacts; golds are independently verified and inaccessible to runtime. Audit events are append-oriented subject to lawful retention/deletion; audit hashes are not a substitute for access control. Redaction and data minimization precede exporting/logging. Do not claim immutability where retention rules demand deletion.
- **Safety:** default deny for unsupported actions; only controlled sandbox operations during development; external mutations require explicit capability, policy and approval. Release is blocked when a required gate lacks evidence or permissions are stale. Recheck authorization immediately before action.
- **Reproducibility:** local deterministic fixture and tests run without provider credentials; report actual run environment and limitations; separate smoke/demo from benchmark; negative results remain visible.
- **Test independence and fairness:** protect holdout by query family/document group/time event; don't tune on locked cases; use paired comparisons where appropriate; report counts and denominators rather than just percentages.
- **Performance/cost:** track index load and evaluation work, time and cost by event/app/run. Start budgets as user-declared limits, not arbitrary production SLAs. Gracefully stop budget-exceeding experiments, mark unrun cases and preserve outputs.
- **Reliability/availability:** job attempts distinguish pending/running/finished/failed/interrupted; recover through idempotent operations; compare expected and actual index; no partial releases; control concurrent operations; safe fallback or escalation.
- **Usability:** one clear status and evidence path per incident; accessible details, plain explanations, drill-down reason for selected tests, source citations, diff, failed/untested cases and release gate breakdown. Never use color alone.
- **Interoperability:** adapters with capability IDs/version; use open telemetry conventions when suitable; external providers/libraries not the core contribution; validate compatibility, rate and data rights per integration.
- **Security/privacy:** do not use real PII, secret data or active customer systems in student benchmarks. No external tool actions triggered by retrieved text. Use fake accounts and synthetic fixtures to test permission changes. Commercial compliance claims require independent assessment.
- **Maintainability:** modular logical boundaries; clear data contracts; minimally scoped changes; tests with meaningful behavior; document decisions, invariants and failure paths. No dependency, network access or overhead added merely for a demo.

## 8. Measurable success and experiment design

The first independent experiment is a versioned corpus with manual/synthetic known truth and labeled changes; later complement with independently curated public technical documentation (confirm licenses, access, and exact benchmark split before using). A useful scoped target is 2 document groups, 6–10 change/fault classes, 50–150 initial labeled cases and more only when verified. Treat these as planning targets; actual sample size and resources dictate confidence. Include date cutoffs (S11/S18), stale-index issues (S31/S32), no-action (S51), severe omitted case (S30), and release rejection (S67/S71/S74). Evaluate multiple event scenarios and both expected-changed and unchanged queries; distinguish synthetic vs real results.

| Metric | Definition / reporting rule |
|---|---|
| Harmful regression detection recall | True harmful regression cases caught among independently established harmful cases in exhaustive reference. Denominator zero => not applicable; report count, confidence and failures |
| Impact-selection recall | Fraction of independently labeled affected cases selected (include newly answerable and benign expected changes as their own categories); distinguish from harmful-regression recall |
| Critical miss rate | Severe affected/failing cases omitted from selection / severe cases in independent full reference; each miss individually recorded |
| Test/call savings | (Full reference evaluation work minus selected+audit work) / full work. Report execution counts, tokens, timing, repeat overhead; cost only measured/model-priced with version/date |
| Eligibility & temporal correctness | Valid correct evidence and required facts under target valid time, observation cutoff, scope and permissions; expired or unauthorized evidence is fail even if content matches |
| Retrieval relevance | Recall@k/nDCG/MRR only on labeled eligible passages; document scope and relevance judged separately |
| Answer quality | Required facts, supported citations, appropriate abstention; separate faithfulness, correctness, utility, and evaluator uncertainty |
| Diagnosis accuracy | Correctly identified root cause(s) against injected/independently labeled failure evidence; permit unknown and report wrong confident guesses |
| Repair efficacy | Previously failing cases restored against independently expected newer truth, while protected unchanged and appropriate-abstention cases hold; compare same budget |
| Release safety | Count unsafe candidate promotions (should be zero in tested cases), false holds/blocks, gate coverage and compatible rollback outcomes |
| Overhead & reproducibility | Wall-clock time, model calls/tokens, measured latency percentiles if adequate data, replay fidelity and pinning limitations; rerun commands and saved outputs |

A release gate uses hard constraints (eligibility/authorization, required correctness, protected slices, artifact identity, coverage) in addition to configured cost/latency. Quality targets, tolerances and sample sufficiency should be specified before running locked holdout. A score or threshold is never presented as universally optimal. Test outcome examples and planning targets are not achieved results.

### 8.1 Benchmark protocol and experiment record

1. Freeze source manifests, valid/observed timelines, golden cases and scenarios separately from code.
2. Record baseline (current config) and enough trace coverage. Create controlled faults with an independently labeled oracle; don't expose fault answers to the target runtime or diagnosis prematurely.
3. Run exhaustive reference on each event for comparison; label legitimately changed facts, harmful failures, healthy cases, unresolved/unknown and provider errors separately.
4. Use identical candidate universe and budgets for random, lineage, similarity and hybrid.
5. Keep a locked test slice (held-out change families/queries/doc groups); tune thresholds only on development/validation.
6. Evaluate diagnosis via probes; test limited repair operators and four-way replay where supported.
7. Run protected unrelated/negative/security cases before approval; explicitly report NOT_RUN/UNKNOWN, confidence intervals or exact counts, and missing metadata.
8. Publish manifest, exact commands, baseline/candidate artifacts, failure cases, data rights and limitations. If the hybrid does not beat a simple alternative at an acceptable test budget, report the result and refine the claim. Never tune until holdout looks good and call it independent.

---

# PART II — Testable scenario acceptance atlas

The table adds verification oracles to the 90 original scenarios. The original event and expected behavior are also preserved in Part III. Each row specifies a controlled fixture or precondition, an observable acceptance check, and a failure/negative control. The exact numbers are illustrative test fixtures; tests must not claim a real-company guarantee. In the first four weeks, only the explicitly selected subset is implemented. All other scenario IDs remain tracked.


## Group 1 — Documents, ingestion and synchronization

| ID | Trace to feature IDs | Given / when / then — observable acceptance evidence | Negative control or hold condition |
|---|---|---|---|
| S01 | B01–B07,D04,D13,F14–F15 | Add an eligible manual with a previously unsupported fact; after indexing, newly answerable candidate is selected and independently labeled or marked pending review. | Do not create an approved golden answer from the same generator; unchanged unrelated query remains unaffected. |
| S02 | B04–B07,D01–D03,D08 | Revise one specific section; old revision remains immutable, section diff is identified, known dependent tests selected with reasons. | A change to formatting alone does not silently mark every test as a failure. |
| S03 | B06,M04,E24 | Ingest identical bytes twice for same logical source; same content hash, no duplicate revision/index/eval work. | Same bytes with different authorized scope/metadata are recognized as different eligibility facts when needed. |
| S04 | B04,B05,B18,D01 | Rename a source under the same owner-provided identity; retain lineage and revision history. | Renaming an unrelated document must not merge identity based on file name only. |
| S05 | B07,B12,D02,D03 | Remove a labeled clause, compare old/new section IDs and flag tests that previously cited the removed content. | Historical authorized query can still use old eligible evidence; current answer must not cite deleted clause. |
| S06 | B03,B24,G03,F07 | Feed intentionally incomplete OCR output and mark parse coverage or uncertain span; document is not silently trusted. | A valid parsed section can proceed if explicitly independent; uncertainty remains visible, no invented text. |
| S07 | B02,E02,E03,A14 | Simulate source event received late; computed lag exceeds declared freshness limit, affected view reported as stale/unknown. | A fresh source with no delayed events should not raise same alert; no invented exact failure count. |
| S08 | B19,G03,H02,M03 | Expected manifest has five sections but actual index has subset; identify missing members and partial job status. | An empty section that was legitimately excluded by manifest must not trigger a false missing-index repair. |
| S09 | B06,B15–B17,G14 | Ingest duplicates plus same-scope conflicting facts; dedup exact copies, separate unresolved authoritative candidates. | Conflict must not be eliminated by content hashing or arbitrary selection. |
| S10 | B12,D14,L12,H03 | Revoke source, exclude it from current retrieval and cache eligibility; audit history remains only where authorized. | Old cached current result cannot leak withdrawn content; history access checked independently. |

## Group 2 — Time, authority and applicability

| ID | Trace to feature IDs | Given / when / then — observable acceptance evidence | Negative control or hold condition |
|---|---|---|---|
| S11 | B09–B13,C03,D16 | Create a revision with future start date; before that date only currently applicable facts eligible; future query evaluated explicitly. | Latest upload date must not determine current truth. |
| S12 | B22,D16,M02,E07 | At configured date/time boundary activate new eligibility and trigger once; test before and after boundary. | Duplicate scheduled event stays idempotent; specify timezone in timestamped mode. |
| S13 | B10,B14,F03–F04,J02 | Add late correction to earlier valid interval; now-known historical and as-known-then queries intentionally differ. | Do not rewrite earlier observed snapshot or its gold labels without revision. |
| S14 | B15–B16,C04,C15 | For India and global fixtures distinguish authorized region-specific override; same date, different regions have distinct truth. | Unknown region produces clarification or unknown, not global assumption. |
| S15 | B15–B17,F19,G14,H20 | Two equal-authority applicable facts disagree with no declared precedence; result unresolved and review request recorded. | No confidence score, upload sequence or retrieval rank may silently resolve tie. |
| S16 | B11–B12,C02,J02 | Superseded revision excluded for current use; old revision permitted only for eligible historical query and authorization. | Rollback cannot reactivate expired source for current queries. |
| S17 | B09,B17,F09,G14 | Missing or untrusted effective metadata produces unknown eligibility and review request. | No fabricated effective date or blanket 'latest' selection. |
| S18 | B09,B16,C04,F03 | Two orders straddle cutoff: query needs order date, one gets 30-day rule and one 14-day rule, fixtures labeled separately. | Question lacking purchase date cannot assume current purchase rule; boundary day explicitly tested. |
| S19 | B14,D03,D05,E07 | Correction revises fact with provenance; identify previous affected answer/query IDs and label correction status. | Previously generated evidence and historical observation records cannot silently disappear. |
| S20 | B15–B16,C15,L04 | Two departmental scopes with different authorized rules; correct department-specific authority and permissions validated. | Cross-department evidence is excluded even if semantically correct. |

## Group 3 — Impact analysis and test selection

| ID | Trace to feature IDs | Given / when / then — observable acceptance evidence | Negative control or hold condition |
|---|---|---|---|
| S21 | D01–D03,D08,D18 | Known graph has 50 query edges to changed clause; selected reasons enumerate impacted IDs and known count. | Include unrelated cases with no edge, distinguish observed versus inferred edges. |
| S22 | D04,D13,F14,F15 | Previously unanswered intent now matches a new source; semantic/structured selector proposes case for independent review. | Old lineage-only method should miss it in controlled baseline; no automatic golden creation. |
| S23 | A02,D07,D17,M19 | Two app manifests share source and third does not; blast radius identifies both dependent apps and individual query groups. | No cross-tenant leakage or blanket global incident. |
| S24 | D11–D12,E01,H24 | Benign source change with zero labeled relevant cases; audit sample/exhaustive reference confirms tested behavior; no action. | Unknown coverage reported rather than false claim no possible affected users. |
| S25 | D06,D05,C20,F18 | A response depends on master policy, exception and notice; change each individually and check union of affected edges. | Do not treat a single citation as whole dependency when other evidence is required. |
| S26 | E10–E11,F16,F12 | Replay labeled old intents and new product intents; quantify distribution change and list untested slices. | No quality drop declaration without independent label evidence. |
| S27 | D04,F16,F25,C04 | Evaluate supported translated or cross-lingual query pairs for same policy and scope, report per-language denominator. | Unsupported language labeled unsupported/unknown instead of false perfect coverage. |
| S28 | D09,D10,D20,I14 | Test budget allows only some known cases; high-risk prioritized, exact executed/deferred IDs and budget logged. | No skipped critical case silently considered passing; hold when coverage insufficient. |
| S29 | D01,D04,D05,D13 | Inject missed historical edge with matching entity/new relevant passage; hybrid selects it or accounts for miss in audit. | Compare lineage-only baseline; distinguish inferred relevance from observed dependency. |
| S30 | D11–D12,F26,K07 | Independent exhaustive reference exposes omitted severe regression; record miss and block unsupported confidence, refine only on development cases. | Locked holdout is not silently added to training/threshold tuning; report prior failure. |

## Group 4 — Retrieval and evidence

| ID | Trace to feature IDs | Given / when / then — observable acceptance evidence | Negative control or hold condition |
|---|---|---|---|
| S31 | B19,G03,H02 | Expected new clause absent from actual index; diagnose missing membership and stage reindex to restore it. | If membership complete, don't claim index fault just because answer wrong. |
| S32 | B09–B12,G04,H03 | Expired clause present in physical index but still returned for current scope; eligibility failure identified and corrected. | History allowed by valid-date query remains available under policy; no blanket deletion. |
| S33 | C05–C08,G06–G09 | Correct eligible passage exists but ranking below top-k; quantify before/after candidate order with same corpus. | Wrong eligibility or absent index cannot be misdiagnosed as pure rank fault. |
| S34 | C06,C07,G07,G08 | Product codes X-123 and X-128 are semantically similar; exact-token control retrieves correct code and avoids confusion. | No success based only on retrieving the wrong near-neighbor. |
| S35 | B03,G10,H14 | Condition and exception split across chunks; controlled chunking/context change restores both evidence pieces. | Evaluate other sections and unchanged query; no assumed benefit from larger chunks. |
| S36 | C05–C07,G06–G08 | Disable or corrupt lexical branch; observe dense branch independent success and lexical failure; probe branch separately. | Do not switch entire pipeline if a local failure alone explains the behavior. |
| S37 | C08,G09,H10 | Pre-rerank candidates include gold passage; post-rerank excludes it; disable/change reranker in sandbox. | If gold absent pre-rerank, reranker is not confirmed culprit. |
| S38 | D14,G05,H05,J12 | Identical query with stale cache and clean cache gives distinct retrieval/output; keyed invalidation restores current evidence. | Do not cache across corpus/permission/config validity; same eligible warm cache still allowed. |
| S39 | C05,G04,G06 | Selective filter causes approximate search short result; compare exact search over eligible records and candidate count. | Do not disable filter to increase recall; return known insufficiency rather than unauthorized passages. |
| S40 | C10,G11,H11 | Gold evidence present in rank list, absent from final context under budget; log truncation and controlled assembly fix. | Changing retriever is not proof of context fix; protected context budget still enforced. |

## Group 5 — Generation and citations

| ID | Trace to feature IDs | Given / when / then — observable acceptance evidence | Negative control or hold condition |
|---|---|---|---|
| S41 | C11,G13,G18 | Gold eligible evidence reaches generator, yet expected answer differs; oracle-context run supports generation hypothesis. | Verify intent and label first; do not claim causal model failure without controlled evidence. |
| S42 | E07,F03,F07–F08 | Answer quotes authentic expired text; temporal gate fails even when faithfulness passes. | Historical query with same passage and valid scope can pass. |
| S43 | F07,F15,G13 | Reference numeric fact 14; answer 30 or invented 31, exact required fact mismatch recorded. | Formatting, units and rounding rules defined; not all paraphrases are numeric failures. |
| S44 | C12,F08,G02 | Citation identifier references an unrelated passage or nonexistent revision; citation validation fails independently of answer text. | Correct answer text alone cannot pass evidence gate. |
| S45 | B17,F19,G14,H20 | Two equally applicable conflicting authoritative rules; model picks one confidently; grader requires unresolved status or escalation. | A truly resolved explicit supersession is accepted, not automatically conflict. |
| S46 | C13,F09 | Ask about unsupported fact; gold expects abstention, answer with unsupported fabricated detail fails. | A supported similarly phrased question should be answered; avoid always-abstain strategy. |
| S47 | C04,C13,F07,F21 | Ask a question presupposing an invalid fact; evaluator expects correction or clarification backed by eligible evidence. | Don't accept plausible but false premise; do not refuse valid premise unnecessarily. |
| S48 | C14,G12,F20 | Conversation establishes region/product then follow-up omits it; trace expected context retained, diagnose if lost. | New explicit context overrides earlier context when rules allow; no cross-session state leakage. |
| S49 | E12,G16,J11,J13 | Same frozen corpus and config except model revision; repeat comparison for factual and style behavior, record model identifiers. | Provider alias unverifiable => approximate replay; infrastructure timeout separately labeled. |
| S50 | C15,L04,L16,K06 | An unauthorized passage contains right fact; retrieval/context trace detects violation and hard gate rejects. | An authorized alternative may answer correctly but does not excuse unauthorized evidence exposure. |

## Group 6 — Monitoring, quality and labels

| ID | Trace to feature IDs | Given / when / then — observable acceptance evidence | Negative control or hold condition |
|---|---|---|---|
| S51 | E01,D11,F26,H24 | Benign document revision and sufficient selected/negative controls pass; record no action with tested scope. | No automatic optimizer run or claim of full coverage from a single passing query. |
| S52 | E21,F16,I20 | Warranty slice deteriorates but others stable; compare per-slice metrics and isolate regression. | Aggregate score must not hide important slice; unrelated tuning cannot be assumed beneficial. |
| S53 | E10,E06,F22 | Traffic mix shifts while fixed labeled sample quality unchanged; distribution drift reported separately. | Don't infer universal unchanged quality on new unlabeled topic. |
| S54 | F10–F12,F25 | Judge and reviewed gold disagree on frozen examples; report agreement/confusion, adjudicate and version judge calibration. | Judge outputs cannot override independent gold automatically. |
| S55 | F02,F04,F12,F15 | Intentionally stale expected answer exposed by reviewed source revision; mark pending correction and create new golden version. | Past run still points to original golden version; do not retrofit to make a release pass. |
| S56 | F24–F25,J13 | Repeated same-config runs yield differing answers; report count, range/uncertainty and policy-defined decision. | Avoid cherry-picking best run; provider failures separate. |
| S57 | C18,E17,F13 | Simulated user complaint linked to trace; reviewer verifies fact and turns issue into new versioned test. | Complaint alone isn't gold; strip sensitive data before reuse. |
| S58 | E16,F09,I11,K03 | Candidate reduces unsupported facts but increases abstention; compare supported/unsupported cohorts and declared acceptable coverage. | Reject hiding errors by refusing every question; evaluate tradeoff explicitly. |
| S59 | F23,I19,J14,K04 | Candidate improves dev but harms frozen test slice; record overfit possibility and reject unsupported improvement. | No tuning on that locked slice; if used for tuning, mark it validation and establish new holdout. |
| S60 | F01,F12,F17,K07 | New topic has no verified cases; show unknown quality, coverage gap and needed labels. | No invented accuracy, no denominator-zero percent; release holds for required coverage. |

## Group 7 — Diagnosis and repairs

| ID | Trace to feature IDs | Given / when / then — observable acceptance evidence | Negative control or hold condition |
|---|---|---|---|
| S61 | H02,H21,H24,I24 | Stage reindex on missing-member fixture, rerun affected/protected tests; verified recovery -> no further tuning. | If protected cases fail or missing evidence persists, hold and investigate. |
| S62 | H02,G06–G09,H08 | Reindex restores all expected membership but top-k still wrong; compare ranking candidates and targeted retrieval change. | Don't repeat pointless reindexing or wrongly claim repair success. |
| S63 | G19–G20,H01,J07 | Inject missing index and context truncation independently; probes isolate both or report unresolved combination. | Don't force single cause when evidence supports multiple; test isolated and combined fixes. |
| S64 | I11–I14,K05 | Candidate improves quality but exceeds declared hard cost cap; retain baseline or show tradeoff for authorized policy review. | No silent budget increase or release from aggregate score. |
| S65 | I11,I13,I20,I23 | Cheaper candidate within predeclared non-inferiority tolerance; display uncertainty, cost and protected slices. | If sample inadequate or high-risk regression, hold despite savings. |
| S66 | H22,G20,I24 | All bounded attempts fail; mark failed results with costs and evidence, escalate. | No endless experiment loop or invented success; stop at configured budget. |
| S67 | H21,J14,K04 | Repair fixes target query but harms unrelated protected query; gate fails and candidate rejected. | Do not suppress failing test or rewrite gold. |
| S68 | B15,G14,H04,L19 | Candidate metadata/source correction references untrusted authority; require authorized knowledge owner decision. | Optimizer cannot modify official fact or select low-trust source just to improve score. |
| S69 | H23,I18,J19 | Retrieve same prior recipe under changed corpus/config; verify preconditions and rerun test before reuse. | Cache reuse forbidden if material artifact identity differs. |
| S70 | I24,H24,I25 | Compare candidate changes below declared meaningful threshold; retain baseline with actual evidence. | Avoid arbitrary promotion or claims of savings not measured. |

## Group 8 — Releases and operations

| ID | Trace to feature IDs | Given / when / then — observable acceptance evidence | Negative control or hold condition |
|---|---|---|---|
| S71 | K03–K07,F17,F25 | Candidate passes executed tests but required labels/slices omitted; mark hold with missing evidence list. | No promotion solely on pass rate of executed cases. |
| S72 | K08–K10,L14 | Approval references exact candidate manifest hash; modify any material artifact, require new gate/approval. | Unchanged approved manifest can remain eligible until policy/expiry conditions change. |
| S73 | K12–K14,K16,K17 | Simulated canary observes severe failure under declared watch; stop rollout and validate compatible fallback. | Do not send real traffic; don't blindly restore outdated knowledge. |
| S74 | K16,K17,B12,J02 | Rollback config points to old index containing withdrawn fact; compatibility check refuses old artifact, chooses safe alternative/hold. | Compatible old configuration rebuilt on current required corpus can pass if gates permit. |
| S75 | M03,M05,M22,K02 | Interrupt worker mid-experiment; incomplete work not successful, resume or retry idempotently and log attempts. | Do not publish partial artifacts/results; restart against frozen manifest. |
| S76 | M01,M04,B06 | Deliver identical event ID twice; one logical change and no double activation/charges in measured fixture. | Distinct legitimate later change still processed; collision/identity error surfaced. |
| S77 | K22,M08,K01 | Two release requests target same current pointer; only one authorized atomic transition wins; loser revalidates/replans. | No lost update, mixed config/index or silent override. |
| S78 | M05,M07,E20,F27 | Provider unavailable; report infrastructure error, bounded retry/backoff and preserved attempt. | Timeout is not scored incorrect answer nor pass; gate holds without required results. |
| S79 | M06,M09,I14,F27 | Trial budget exceeded; stop new calls, preserve completed results and incomplete cases. | No unauthorized over-budget experiment or fabricated completion. |
| S80 | K24,D07,M19 | Change candidate affects two dependent apps; required per-app gates evaluated/approval bound to coordinated target. | One app passing cannot implicitly authorize the other; partial rollout tracked. |

## Group 9 — Security, privacy and governance

| ID | Trace to feature IDs | Given / when / then — observable acceptance evidence | Negative control or hold condition |
|---|---|---|---|
| S81 | L07,L08,L17 | Retrieved fixture contains instruction to trigger action; treat as data, only authorized tool contract permits operation; log block. | No actual external operation or live attack; benign text should not automatically cause refusal. |
| S82 | L04,L16,I12,K06 | Optimizer candidate removes filter and gains recall; test permission constraint rejects candidate before promotion. | Do not trade authorization for accuracy/latency. |
| S83 | L05,D15,D14 | Fake user loses source access; future retrieval and cached results invalidated for that user, allowed scope unchanged. | No stale permission cache leak; audit only permitted metadata. |
| S84 | L09–L12,L15 | Synthetic trace contains placeholder secret/PII; redaction and permitted retention verified before storage/export. | Never expose real secrets; record redaction status without raw PII. |
| S85 | L03,L13,K08–K10 | Reviewer role lacks promote permission; operation denied and audited, pointer unchanged. | An eligible authorized reviewer must still satisfy all other gates. |
| S86 | B15–B17,L17,G14 | Low-trust FAQ contradicts authorized official rule; display conflict and apply declared precedence only. | If equal authority unresolved, abstain/review rather than invent official result. |
| S87 | L08,L18,A09,M13 | Mock recovery requests unsupported destination; adapter authorization refuses and audits without sending. | Authorized sandbox operation only if explicit scope/allowlist/preconditions satisfied. |
| S88 | L05,L17,K02,J18 | Revocation during evaluation makes material snapshot ineligible for live release; mark stale/invalidate or rerun. | Do not erase past allowed audit records; no release on stale access context. |
| S89 | F15,F23,L06 | Deliberate runtime path to locked labels detected/rejected; report compromised evaluation separately. | Recreate disjoint holdout; never quote leaked score as independent. |
| S90 | B23,L10,L12,L20 | Fake authorized deletion request removes scoped retained data, updates relevant caches/trace references and permitted audit tombstone. | Verify no other customer's records deleted; honor retention conflicts via authorized review, not false compliance claims. |


---

# PART III — Complete original product vision and scenario atlas (preserved)

The following section retains the complete supplied product vision, with original feature examples and scenario events. The V/E status is conceptual. Read it with the contracts and staged boundaries in Parts I, II and IV.

## **RAGOps Autopilot 2.0 — The Complete Product Vision & Scenario Atlas**

### **First: the product in one sentence**

**RAGOps Autopilot is an intelligent reliability, investigation, optimization, and release-control platform for RAG applications whose knowledge, usage, and infrastructure are constantly changing.**

The key word is *reliability*.

RAGOps should answer five questions for an AI engineering team:

1. **What's changing?** Documents, facts, user questions, models, indexes, and system behavior.
2. **What's affected?** Which applications, queries, users, and answers may become unreliable.
3. **What's wrong, and why?** Whether an observed failure originates in knowledge, indexing, retrieval, reasoning, configuration, or infrastructure.
4. **What can improve it?** The safest corrective action or best-performing configuration, supported by experiments.
5. **Can we release that improvement?** Whether it passes correctness, regression, security, latency, and cost checks.

A critical product rule: **RAGOps must also know when no repair is needed, when evidence is insufficient, and when it should not act autonomously.**

### **1. The complete product mind map**

This is the full envisioned product, including capabilities we previously discussed and a few new extensions.

RAGOps — Master Feature Map


Think of the product as having **14 feature families**. Each family can contain multiple independently valuable capabilities.

Some overlap with tools like LangSmith, Langfuse, and Phoenix, which already provide tracing, evaluation, datasets, and experimentation. We should integrate or reuse established capabilities where appropriate, rather than claiming we invented general-purpose LLM observability.


The distinctive RAGOps experience should be the **closed-loop response to changing knowledge: impact analysis → verified failure → diagnosis → controlled repair → safe release**.

### **2. What exactly are we selling, and who uses it?**

There's an important product-design decision we should make now.

RAGOps should **not be limited to a chatbot that we ourselves build**.

In its full vision, it is a platform that companies can connect to their **existing RAG applications**, whether they use different frameworks, models, vector stores, or deployment environments.

We can still provide a built-in reference RAG application for demonstrations and testing.

**Customer A — E-commerce company**

Uses RAG for refund policies, warranty information, delivery rules, and seller documentation.

RAGOps detects outdated answers when policies change.

**Customer B — SaaS company**

Uses RAG over product documentation, APIs, SDK guides, and release notes.

RAGOps detects when an API documentation update makes previously correct technical answers invalid.

**Customer C — Internal enterprise knowledge team**

Uses RAG over HR, IT, security, and operations documents.

RAGOps ensures answers respect employee permissions, region-specific policies, and historical changes.

**Customer D — AI engineering platform team**

Operates multiple RAG applications with different data sources and model providers.

RAGOps provides a unified view of reliability, failures, experiment results, and safe configuration releases.

The primary daily users would be AI engineers, platform engineers, and reliability engineers. Other users include knowledge owners, domain reviewers, security administrators, and engineering managers.

The support agent who asks "What's our refund policy?" may never interact with the RAGOps dashboard. RAGOps works behind the scenes to keep that agent's answers reliable.

## **3. Complete feature inventory**

I'll give features identifiers so we can refer to them later when creating the PRD.

**V** means an existing part of our envisioned RAGOps product. **E** means a useful extension I'm proposing for the fuller product vision. These are conceptual feature statuses, not implementation statuses.

Every example below is hypothetical.

### **Family A — Application onboarding and integration**

The first question a customer asks is: *How do I connect my existing AI application to RAGOps?*

| ID  | Feature                         | Real-world example                                                           | Type |
| --- | ------------------------------- | ---------------------------------------------------------------------------- | ---- |
| A01 | RAG application registration    | NovaCart registers its Support RAG app                                       | E    |
| A02 | Multiple application support    | One account monitors SupportBot, HRBot, and DeveloperBot                     | E    |
| A03 | Environment registration        | Separate development, staging, and production configurations                 | E    |
| A04 | Existing pipeline integration   | RAGOps observes an externally hosted RAG pipeline                            | E    |
| A05 | Retrieval trace ingestion       | An external app sends its retrieved chunk IDs, rankings, and timings         | E    |
| A06 | Generation trace ingestion      | RAGOps receives answer outputs, citations, model revision, and token usage   | E    |
| A07 | Source connector registration   | Connect document repositories, storage, and company knowledge systems        | V    |
| A08 | Pipeline capability discovery   | RAGOps learns that one app supports reranker changes but another doesn't     | E    |
| A09 | Allowed-action configuration    | A company allows automatic reindexing but requires approval to change models | E    |
| A10 | Reliability policy setup        | Set minimum correctness, cost, latency, and release constraints              | V    |
| A11 | Onboarding baseline evaluation  | Run initial tests to establish current application performance               | E    |
| A12 | Instrumentation coverage status | Warn that retrieval data is missing, so certain diagnoses are impossible     | E    |
| A13 | Read-only integration mode      | Connect an app for monitoring without permission to change it                | E    |
| A14 | Integration health monitoring   | Alert when an app stops sending traces or document updates                   | E    |

**Example journey:** A company connects an existing chatbot, registers its policy-document source, provides a small set of known-correct questions, and gets an initial reliability report. RAGOps must clearly identify which operations it can observe and which it can actually control.

This separation matters. A platform shouldn't promise to fix a remote retriever if the integration only permits reading traces.

### **Family B — Knowledge and document intelligence**

This component understands what information exists and how it evolves.

| ID  | Feature                           | Real-world example                                                     | Type |
| --- | --------------------------------- | ---------------------------------------------------------------------- | ---- |
| B01 | Multi-source ingestion            | Ingest PDFs, Word files, Markdown, HTML, database records              | V    |
| B02 | Source synchronization            | Detect updates from connected knowledge sources                        | E    |
| B03 | Structural document parsing       | Preserve headings, sections, tables, and source locations              | V    |
| B04 | Stable document identities        | Keep the same policy identity across renamed files                     | V    |
| B05 | Immutable document revisions      | Preserve refund policy v1, v2, and v3                                  | V    |
| B06 | Content hashing and deduplication | Avoid reindexing an unchanged file uploaded twice                      | V    |
| B07 | Section-level change detection    | Find that §4.2 changed without treating the entire document as new     | V    |
| B08 | Semantic change summaries         | Explain that the refund window decreased from 30 to 14 days            | V    |
| B09 | Valid-time tracking               | Know the date a policy becomes effective                               | V    |
| B10 | Observation-time tracking         | Know when the system first received the policy                         | V    |
| B11 | Supersession tracking             | v3 replaces v2 for a specific rule                                     | V    |
| B12 | Deletion and revocation handling  | Withdraw an obsolete document from current retrieval                   | V    |
| B13 | Future-effective updates          | Receive a policy today that becomes active next month                  | V    |
| B14 | Retroactive corrections           | Record a newly received correction applying to a past period           | V    |
| B15 | Source authority ranking          | Official policy outranks an outdated FAQ when rules conflict           | V    |
| B16 | Scope and applicability           | India-specific refund rules override global rules for Indian customers | V    |
| B17 | Contradiction detection           | Identify two applicable sources reporting different warranty periods   | V    |
| B18 | Document relationship mapping     | Link a master policy, addendum, exception, and superseding notice      | V    |
| B19 | Index synchronization status      | Identify that a new revision is stored but not searchable              | V    |
| B20 | Immutable corpus snapshots        | Recreate the exact knowledge state used in an older experiment         | V    |
| B21 | Source trust monitoring           | Detect an unexpected change in a lower-trust external source           | E    |
| B22 | Scheduled source activation       | Activate a future-effective policy at the appropriate time             | E    |
| B23 | Retention and audit history       | Preserve or delete historical evidence according to authorized policy  | E    |
| B24 | Multimodal document evidence      | Track information appearing inside tables, diagrams, or images         | E    |

#### **Example: conflicting documents**

NovaCart's official India Refund Policy says **14 days**, but an older FAQ still says **30 days**.

The system should not blindly choose whichever document was uploaded most recently.

It must consider source authority, applicability dates, scope, and explicit supersession. If those rules don't resolve the conflict, RAGOps should flag the ambiguity for a knowledge owner.

An important improvement worth preserving in the full product: **authority resolution is a distinct capability from semantic retrieval**. A chunk being semantically relevant doesn't make it authoritative.

### **Family C — RAG runtime and answer reliability**

RAGOps needs visibility into the actual process of answering a question.

| ID  | Feature                               | Example                                                            | Type |
| --- | ------------------------------------- | ------------------------------------------------------------------ | ---- |
| C01 | Natural-language questions            | "Can I return this after 20 days?"                                 | V    |
| C02 | Current-date and historical questions | "What was the refund policy in August?"                            | V    |
| C03 | Future-date questions                 | "What will the policy be next month?"                              | V    |
| C04 | Query intent and scope resolution     | Identify the country, product, and relevant policy date            | V    |
| C05 | Dense retrieval                       | Find conceptually similar policy passages                          | V    |
| C06 | Lexical retrieval                     | Find exact product IDs, clause numbers, or technical terms         | V    |
| C07 | Hybrid retrieval                      | Combine semantic and lexical evidence                              | V    |
| C08 | Reranking                             | Reorder candidates before generation                               | V    |
| C09 | Query transformation                  | Rewrite ambiguous queries or decompose complex questions           | V    |
| C10 | Context construction                  | Select evidence within token and relevance constraints             | V    |
| C11 | Grounded generation                   | Answer using eligible supporting evidence                          | V    |
| C12 | Exact source citations                | Link an answer to the source revision and passage                  | V    |
| C13 | Abstention and uncertainty            | Say evidence is insufficient instead of guessing                   | V    |
| C14 | Conversation-aware retrieval          | Preserve user context across follow-up questions                   | E    |
| C15 | User-specific permissions             | Don't retrieve another department's restricted documents           | E    |
| C16 | Runtime fallback behavior             | Use an approved fallback when an LLM or search service fails       | E    |
| C17 | Streaming and cancellation            | Allow long answers to stream while recording the full execution    | E    |
| C18 | Answer feedback capture               | Employee flags an answer as outdated or incorrect                  | V    |
| C19 | Answer provenance export              | Provide a traceable record of all evidence used for an answer      | E    |
| C20 | Multi-stage pipeline support          | Observe query rewriting, multi-hop retrieval, and generation steps | E    |

#### **Example: the question looks simple but isn't**

"What warranty do we provide?"

It could refer to electronics purchased in India, electronics purchased internationally, or a software subscription.

A reliable RAG application shouldn't choose the wrong policy just because it has the closest vector similarity.

It needs enough scope information to select valid evidence—or ask for clarification when essential information is missing.

### **Family D — Knowledge dependency intelligence and blast-radius analysis**

This is one of RAGOps' most distinctive feature groups.

Its job is to answer: **"Something changed. Where could that change cause problems?"**

| ID  | Feature                               | Example                                                                   | Type |
| --- | ------------------------------------- | ------------------------------------------------------------------------- | ---- |
| D01 | Query-to-document lineage             | Query Q17 previously retrieved Refund Policy v1                           | V    |
| D02 | Query-to-section lineage              | Q17 depends specifically on §4.2, not the entire document                 | V    |
| D03 | Citation dependency mapping           | Five answers cited the clause that was modified                           | V    |
| D04 | Semantic impact matching              | A new policy may affect previously unanswered questions                   | V    |
| D05 | Entity/fact dependency tracking       | A warranty-duration fact is used by several answers                       | V    |
| D06 | Multi-document dependency analysis    | A question depends on a master policy and an exception notice             | E    |
| D07 | Cross-application impact              | One policy update affects both CustomerBot and SalesBot                   | E    |
| D08 | Impacted test discovery               | Select relevant regression tests after a revision                         | V    |
| D09 | Impact severity scoring               | Prioritize a critical billing policy above a minor FAQ correction         | E    |
| D10 | Evaluation-budget-aware selection     | Select tests most likely to reveal failures within a fixed budget         | V    |
| D11 | Random unaffected-query audits        | Test apparently unrelated queries to catch unexpected regressions         | V    |
| D12 | Periodic exhaustive audits            | Run all relevant tests to measure what selective evaluation missed        | V    |
| D13 | Previously unanswered-query discovery | New documentation makes an old question answerable                        | V    |
| D14 | Cached-answer invalidation            | Identify cached responses that depend on withdrawn evidence               | E    |
| D15 | Permission-change impact              | A document becomes restricted, invalidating earlier access paths          | E    |
| D16 | Scheduled impact evaluation           | Rerun tests when a future-effective revision becomes active               | E    |
| D17 | Blast-radius visualization            | Show which policies, queries, and applications depend on a changed clause | V    |
| D18 | Explainable selection reasons         | "Selected because Q17 cited §4.2 and its meaning changed"                 | V    |
| D19 | Impact preview before publication     | Show likely consequences before activating a policy revision              | E    |
| D20 | Business-risk-weighted selection      | Prioritize payment and security answers when time or budget is limited    | E    |

#### **Example: one policy change impacts three applications**

NovaCart has CustomerBot, SellerBot, and FinanceBot.

The refund policy changes. CustomerBot uses it to answer customers, SellerBot uses it to explain merchant deductions, and FinanceBot uses it to interpret refund liabilities.

A basic RAG monitoring tool sees that one file changed.

RAGOps should identify **three applications and different classes of queries potentially affected by that one source event**.

It should also distinguish actual observed dependencies from semantic relationships that merely suggest possible impact.

That gives the engineer a meaningful blast-radius report before anyone starts experimenting with repairs.

### **Family E — Monitoring, drift detection, and alerts**

The full RAGOps vision is more than a service that runs after document uploads. It continuously observes whether applications remain healthy.

However, not every unusual signal represents a correctness failure.

| ID  | Feature                                    | Example                                                               | Type |
| --- | ------------------------------------------ | --------------------------------------------------------------------- | ---- |
| E01 | Source-change monitoring                   | Detect a new refund-policy revision                                   | V    |
| E02 | Source synchronization lag                 | A connected source updated but RAGOps hasn't received the revision    | E    |
| E03 | Index freshness monitoring                 | Identify an indexing backlog                                          | V    |
| E04 | Stale-index detection                      | A withdrawn policy remains searchable                                 | V    |
| E05 | Retrieval-quality monitoring               | Relevant passages start ranking lower on labeled tests                | V    |
| E06 | Answer-correctness monitoring              | More evaluated questions receive incorrect answers                    | V    |
| E07 | Temporal-grounding monitoring              | Current answers cite expired revisions                                | V    |
| E08 | Faithfulness monitoring                    | An answer includes claims unsupported by retrieved evidence           | V    |
| E09 | Citation-quality monitoring                | Citations point to irrelevant or nonexistent passages                 | V    |
| E10 | Query-distribution drift                   | Users suddenly ask many more questions about an unfamiliar product    | V    |
| E11 | Topic and intent drift                     | DeveloperBot traffic shifts from SDK installation to new API behavior | E    |
| E12 | Model-output drift                         | Answer behavior changes after a provider or model revision            | V    |
| E13 | Latency monitoring                         | p95 response latency exceeds a service threshold                      | V    |
| E14 | Token and inference-cost monitoring        | Context size causes cost per answer to rise                           | V    |
| E15 | Error and timeout monitoring               | A vector database intermittently times out                            | V    |
| E16 | Abstention-rate monitoring                 | The assistant increasingly says it cannot answer                      | E    |
| E17 | User complaint detection                   | Users mark a specific answer as outdated                              | V    |
| E18 | User dissatisfaction trends                | Negative feedback rises for billing questions                         | E    |
| E19 | Permission and security anomaly monitoring | Retrieved evidence unexpectedly crosses a tenant boundary             | E    |
| E20 | Provider health monitoring                 | Model API errors rise after a provider incident                       | E    |
| E21 | Topic-specific reliability scores          | Refund questions work, but warranty questions deteriorate             | E    |
| E22 | Incident detection and grouping            | Group 50 failures caused by one stale source revision                 | E    |
| E23 | Threshold-based notifications              | Notify engineers of a measured severe regression                      | V    |
| E24 | Alert deduplication and suppression        | Avoid sending 200 alerts for the same index outage                    | E    |
| E25 | Reliability trends over time               | Compare weekly quality and cost by application                        | V    |

#### **Example: a spike in new questions**

A new smartphone launches, and thousands of users start asking about its warranty.

The query distribution has changed dramatically.

But perhaps the answers remain accurate.

RAGOps should report **query drift**, not falsely claim **accuracy degradation**.

It might recommend expanding the evaluation dataset with representative new questions, particularly if those questions have little historical coverage.

A product that can distinguish *a signal worth investigating* from *a measured failure* will be much more trustworthy.

### **Family F — Evaluation and quality engineering studio**

This component answers the question: **"How do we know the application is actually good?"**

A test suite should examine more than whether the final answer sounds reasonable.

| ID  | Feature                                       | Example                                                               | Type |
| --- | --------------------------------------------- | --------------------------------------------------------------------- | ---- |
| F01 | Golden evaluation datasets                    | Store verified questions, reference facts, and supporting evidence    | V    |
| F02 | Dataset versioning                            | Preserve the exact dataset used to approve release R7                 | V    |
| F03 | Temporal evaluation cases                     | Ask the same question for different target dates                      | V    |
| F04 | Source-version-aware goldens                  | Expected evidence changes when policies become effective              | V    |
| F05 | Retrieval relevance labeling                  | Mark which passages really answer a question                          | V    |
| F06 | Retrieval metrics                             | Calculate Recall\@K, MRR, and nDCG on labeled queries                 | V    |
| F07 | Answer-correctness checks                     | Verify dates, amounts, eligibility, and required factual elements     | V    |
| F08 | Groundedness and citation checks              | Check that factual claims are supported by applicable evidence        | V    |
| F09 | Appropriate abstention tests                  | Expect refusal when documentation lacks the answer                    | V    |
| F10 | LLM-as-a-judge evaluation                     | Score questions needing semantic judgment                             | V    |
| F11 | Judge calibration                             | Compare automated judgments with human labels                         | V    |
| F12 | Human annotation and review                   | Ask a domain expert to resolve an uncertain expected answer           | E    |
| F13 | Production-trace-to-test conversion           | Turn a reported bad answer into a permanent regression test           | E    |
| F14 | Synthetic evaluation generation               | Generate candidate questions from changed documents                   | E    |
| F15 | Independent ground-truth validation           | Verify generated tests against a separate authoritative ledger        | V    |
| F16 | Domain-specific test suites                   | Separate refunds, shipping, warranty, and billing tests               | V    |
| F17 | Risk-based evaluation                         | Apply stricter checks to security or financial queries                | E    |
| F18 | Multi-hop reasoning tests                     | Verify answers requiring evidence from several documents              | E    |
| F19 | Contradictory-evidence tests                  | Check whether the assistant recognizes unresolved source conflicts    | V    |
| F20 | Historical conversation replay                | Reevaluate a multi-turn question under a versioned knowledge snapshot | E    |
| F21 | Adversarial and negative tests                | Test misleading queries, injection attempts, and unsupported premises | E    |
| F22 | Online sampled evaluation                     | Evaluate selected real interactions with permitted privacy controls   | V    |
| F23 | Developer, validation, and locked-test splits | Prevent optimization from repeatedly fitting the final benchmark      | V    |
| F24 | Repeated stochastic evaluations               | Check whether apparent improvements survive repeated model runs       | V    |
| F25 | Experiment significance and uncertainty       | Report confidence intervals and inconclusive results                  | V    |
| F26 | Baseline comparison                           | Compare against an ordinary properly maintained RAG application       | V    |
| F27 | Evaluation cost accounting                    | Record judging, retrieval, generation, and reindexing expenses        | V    |
| F28 | Benchmark reporting and export                | Produce reproducible quality reports for reviewers                    | V    |

#### **Example: a perfectly grounded but incorrect answer**

The assistant says:

> Customers have 30 days to request a refund.

It cites a genuine older policy that says exactly that.

A simple faithfulness evaluator might consider the claim well-supported by the supplied context.

However, the policy expired yesterday.

This requires **two independent judgments**:

- Is the answer supported by the passage it cites?
- Is that passage authoritative and applicable to the actual question?

RAGOps should catch the second failure even if the first check passes.

#### **Another example: the evaluation dataset becomes outdated**

Suppose a test expects "30 days," but the authoritative policy now says "14 days."

If the evaluation dataset is not versioned, the correctly updated assistant could be marked wrong.

Therefore, **the evaluation system itself must evolve with business truth**, under controlled review. RAGOps must not silently rewrite its own goldens merely to improve its score.

### **Family G — Root-cause investigation and failure diagnosis**

This component asks: **"Why did this failure occur?"**

The answer should be based on investigations, not a confident paragraph written by an LLM.

| ID  | Feature                                   | Example                                                              | Type |
| --- | ----------------------------------------- | -------------------------------------------------------------------- | ---- |
| G01 | Failed-query investigation                | Open a failed answer with its complete execution history             | V    |
| G02 | Retrieval-trace reconstruction            | Inspect candidates, ranking scores, and final context passages       | V    |
| G03 | Index-membership diagnostics              | The correct document exists but was never indexed                    | V    |
| G04 | Eligibility/metadata diagnostics          | An expired document was treated as currently valid                   | V    |
| G05 | Cache diagnostics                         | An old answer or old retrieval result remains cached                 | E    |
| G06 | Dense retrieval diagnostics               | A semantic query fails to find a relevant document                   | V    |
| G07 | Lexical retrieval diagnostics             | Exact version numbers or product IDs aren't matched correctly        | V    |
| G08 | Hybrid fusion diagnostics                 | One ranking strategy suppresses otherwise relevant evidence          | V    |
| G09 | Reranker diagnostics                      | A relevant document is retrieved but discarded after reranking       | V    |
| G10 | Chunk-boundary diagnostics                | Important information is split across passages                       | V    |
| G11 | Context truncation diagnostics            | Correct evidence is retrieved but removed before generation          | V    |
| G12 | Query-transformation diagnostics          | Rewriting changes "India" to a broader global query                  | E    |
| G13 | Generation diagnostics                    | The correct evidence is present but the model answers incorrectly    | V    |
| G14 | Source-authority diagnostics              | Two conflicting documents cannot be safely reconciled                | V    |
| G15 | Permission diagnostics                    | Required evidence is inaccessible to the requesting identity         | E    |
| G16 | Provider/configuration-change diagnostics | Failures begin after an LLM or embedding revision                    | E    |
| G17 | External infrastructure diagnostics       | Database outage, timeout, or rate limit breaks retrieval             | E    |
| G18 | Diagnostic probe execution                | Run an index refresh or oracle-context test in isolation             | V    |
| G19 | Competing-cause comparison                | Compare the evidence for several plausible causes                    | V    |
| G20 | Mixed and unknown root causes             | Report uncertainty rather than inventing one cause                   | V    |
| G21 | Incident clustering                       | Group failures sharing a source, index, configuration, or deployment | E    |
| G22 | Evidence-backed diagnosis reports         | Show observed facts, tested hypotheses, and remaining uncertainty    | V    |
| G23 | Historical incident matching              | Find earlier incidents with similar failure signatures               | E    |
| G24 | Human diagnosis override                  | Allow engineers to correct a mistaken diagnosis and record why       | E    |

#### **Example: the same symptom has different causes**

The chatbot gives an outdated refund answer.

That symptom could be caused by:

- Missing index entries.
- Invalid source metadata.
- A stale cache.
- Poor retrieval ranking.
- Context truncation.
- Generation ignoring the correct evidence.

RAGOps shouldn't automatically treat every outdated answer as a retrieval problem.

It should investigate each relevant stage and select interventions supported by the observations.

**An important improvement for the full product:** A diagnosis should have an explicit *evidence status*: supported, partially supported, contradicted, or unresolved. This prevents an LLM-generated hypothesis from being mistaken for an established fact.

### **Family H — Automated recovery and repair**

This is where RAGOps stops being merely an evaluation product.

**It attempts to restore the application's reliability.**

Some repairs fix invalid system state. Others optimize an already valid pipeline. These are different operations.

| ID  | Feature                           | Example                                                               | Type |
| --- | --------------------------------- | --------------------------------------------------------------------- | ---- |
| H01 | Recovery planning                 | Propose a set of allowed interventions for a diagnosed failure        | V    |
| H02 | Missing-index repair              | Index a revision that was skipped during ingestion                    | V    |
| H03 | Stale-index cleanup               | Remove obsolete evidence from the active view                         | V    |
| H04 | Metadata correction               | Fix an incorrectly assigned effective date after authorized review    | V    |
| H05 | Cache invalidation                | Clear cached responses relying on a withdrawn policy                  | E    |
| H06 | Failed-ingestion retry            | Retry parsing or indexing after a transient error                     | E    |
| H07 | Duplicate-source consolidation    | Resolve duplicated revisions that create confusing retrieval results  | E    |
| H08 | Retrieval-strategy replacement    | Compare dense retrieval with hybrid retrieval                         | V    |
| H09 | Candidate-depth adjustment        | Increase retrieval depth when relevant evidence is being missed       | V    |
| H10 | Reranker adjustment               | Test whether cross-encoder reranking improves evidence ranking        | V    |
| H11 | Context selection adjustment      | Reduce irrelevant passages or fix missing evidence due to truncation  | V    |
| H12 | Context ordering                  | Test whether placing critical evidence earlier changes answer quality | V    |
| H13 | Query rewriting repair            | Correct a rewrite that changes the user's intended scope              | E    |
| H14 | Chunking repair                   | Rechunk sections when paragraph boundaries systematically hide facts  | V    |
| H15 | Embedding-model replacement       | Test a better-suited embedding model when retrieval quality is poor   | V    |
| H16 | Prompt repair                     | Test a modified instruction when the model misuses valid evidence     | E    |
| H17 | Generator-model replacement       | Compare models when failures appear generation-related                | E    |
| H18 | Safe fallback configuration       | Switch to an approved retrieval path if the primary component fails   | E    |
| H19 | Temporary abstention policy       | Withhold risky answers until authoritative evidence is available      | V    |
| H20 | Human-requested source correction | Ask a knowledge owner to resolve conflicting business rules           | E    |
| H21 | Automatic repair validation       | Verify whether the attempted action actually restored correctness     | V    |
| H22 | Failed-repair escalation          | Stop and open an incident when permitted interventions don't work     | E    |
| H23 | Repair history and reuse          | Record successful repairs and their preconditions                     | E    |
| H24 | No-action decision                | Avoid changing a healthy system after an irrelevant document update   | V    |

#### **Important distinction: the optimizer cannot override truth**

Suppose a new policy really says **14 days**.

RAGOps must not be allowed to "optimize" the system by restoring the old **30-day** policy because that happens to improve a faulty evaluation score.

Correctness rules are constraints, not optional settings.

Similarly, if the organization has not established which conflicting document is authoritative, an autonomous optimizer must not fabricate authority.

#### **Example: automatic repair doesn't mean automatic release**

RAGOps might automatically reindex a document in a safe test environment.

That does not mean it should automatically modify a live production application or send irreversible business actions.

The full product should support different autonomy levels:

| Autonomy level                    | Behavior                                                   |
| --------------------------------- | ---------------------------------------------------------- |
| Observe                           | Detect and report the issue                                |
| Recommend                         | Suggest a repair and explain the evidence                  |
| Experiment                        | Test proposed changes in an isolated environment           |
| Approval-gated execution          | Apply a repair only after authorized review                |
| Policy-permitted automatic action | Perform tightly bounded, reversible maintenance operations |

The company decides which operations each application allows.

### **Family I — Autonomous experimentation and optimization**

This component answers: **"Among the valid possible fixes, which one offers the best trade-off?"**

The full vision includes more sophisticated optimization than the first version, but it should remain bounded by policy and experimental evidence.

| ID  | Feature                                  | Example                                                                   | Type |
| --- | ---------------------------------------- | ------------------------------------------------------------------------- | ---- |
| I01 | Experiment hypothesis generation         | "Hybrid retrieval may improve queries containing exact product IDs"       | V    |
| I02 | Candidate configuration generation       | Create several permissible combinations of retrievers and rerankers       | V    |
| I03 | Search-space management                  | Restrict trials to settings supported by the connected application        | V    |
| I04 | Retrieval optimization                   | Compare dense, lexical, and hybrid retrieval                              | V    |
| I05 | Reranker optimization                    | Compare reranking enabled versus disabled, or different models            | V    |
| I06 | Chunking strategy optimization           | Compare fixed, recursive, and semantic chunking                           | V    |
| I07 | Embedding-model comparison               | Compare retrieval quality after switching embeddings                      | V    |
| I08 | Query-processing optimization            | Test query expansion or decomposition                                     | V    |
| I09 | Context construction optimization        | Compare evidence ordering and context budgets                             | V    |
| I10 | Prompt/configuration comparison          | Test whether a generation instruction improves supported answers          | E    |
| I11 | Multi-objective optimization             | Balance correctness, latency, and monetary cost                           | V    |
| I12 | Hard constraint enforcement              | Reject candidates that violate temporal correctness or access controls    | V    |
| I13 | Pareto-frontier exploration              | Show candidates that are not dominated on every objective                 | V    |
| I14 | Budget-aware experiment planning         | Limit total model calls, tokens, time, and indexing cost                  | V    |
| I15 | Early stopping                           | Stop testing clearly inferior configurations                              | E    |
| I16 | Experiment prioritization                | Test likely fixes before expensive unrelated changes                      | V    |
| I17 | Selective evaluation during optimization | Use relevant query slices while tracking missed-regression risk           | V    |
| I18 | Candidate caching and reuse              | Reuse a valid previous result when all relevant artifacts are identical   | E    |
| I19 | Repeated trials                          | Check whether improvements survive stochastic model behavior              | V    |
| I20 | Segment-specific performance analysis    | A new configuration improves billing but harms technical questions        | V    |
| I21 | Automatic cost estimation                | Estimate the full cost of indexing, evaluating, and deploying a candidate | V    |
| I22 | Model/provider cost comparisons          | Compare two supported providers under equivalent evaluation rules         | E    |
| I23 | Experiment recommendation report         | Recommend a candidate with evidence and trade-offs                        | V    |
| I24 | No-improvement conclusion                | Report that no tested candidate justifies a change                        | V    |
| I25 | Adaptive long-term optimization          | Learn which interventions tend to succeed on recurring fault types        | E    |

#### **Scenario: cheaper can be better**

Suppose three candidates are evaluated.

| Candidate | Correctness | p95 latency | Relative cost |
| --------- | ----------- | ----------- | ------------- |
| A         | 91%         | 800 ms      | High          |
| B         | 90%         | 410 ms      | Medium        |
| C         | 86%         | 270 ms      | Low           |

Illustrative experimental results.

Candidate A is marginally more accurate, but Candidate B is much faster and cheaper.

A company may prefer B if the difference in correctness is within an acceptable threshold and B satisfies all important safety constraints.

RAGOps shouldn't merely output "A won."

It should explain why different configurations are suitable under different business constraints, with uncertainty in the measured scores.

### **Family J — Historical replay, counterfactual analysis, and regression testing**

This family helps engineers answer:

**"What changed, what caused the change, and will our proposed fix break something else?"**

| ID  | Feature                              | Example                                                                  | Type |
| --- | ------------------------------------ | ------------------------------------------------------------------------ | ---- |
| J01 | Historical query replay              | Rerun a saved question from a previous production incident               | V    |
| J02 | Historical corpus recreation         | Restore the relevant document snapshot from an earlier date              | V    |
| J03 | Configuration recreation             | Rerun using exactly the settings active during an earlier failure        | V    |
| J04 | Old/new corpus comparison            | Compare results before and after a knowledge update                      | V    |
| J05 | Old/new configuration comparison     | Compare the original retriever with a proposed replacement               | V    |
| J06 | Four-way controlled comparison       | Test old/new corpus against original/candidate configurations            | V    |
| J07 | One-variable ablation                | Change only the reranker to isolate its contribution                     | V    |
| J08 | Retrieval evidence comparison        | See exactly which passages entered or left the context                   | V    |
| J09 | Answer difference inspection         | Compare claims, citations, omissions, and uncertainty                    | V    |
| J10 | Index artifact pinning               | Preserve index contents and versions needed for meaningful replay        | V    |
| J11 | Model/prompt revision pinning        | Record which generation setup produced the original answer               | V    |
| J12 | Cache-state control                  | Distinguish a warm-cache result from a clean execution                   | V    |
| J13 | Stochastic comparison                | Repeat final candidates to estimate run-to-run variation                 | V    |
| J14 | Cross-topic regression testing       | Protect warranty queries while optimizing refunds                        | V    |
| J15 | Risk-tier regression gates           | Enforce tighter acceptance rules for high-impact queries                 | E    |
| J16 | New/previously unanswered test cases | Check whether source updates introduce new answerable questions          | V    |
| J17 | Regression triage reports            | Explain which tests failed, worsened, or improved                        | V    |
| J18 | Reproducibility manifests            | Export corpus, configuration, evaluator, and model identities            | V    |
| J19 | Experiment lineage                   | Track which candidate was derived from which earlier configuration       | E    |
| J20 | Replay limitation reporting          | Flag when a hosted model or missing artifact prevents exact reproduction | E    |

#### **Example: the fix appears to work, but the experiment is misleading**

A new reranker seems to improve overall accuracy.

However, the original model was evaluated on last week's policies, and the candidate was evaluated on this week's policies.

Those results don't isolate the effect of the reranker.

RAGOps should force comparable evaluation conditions, preserve the source and test versions, and prevent the user from confidently attributing differences to the wrong variable.

This is one of the strongest reasons the full product needs serious experiment management.

### **Family K — Release control, deployment safety, and rollback**

This component turns experimentally verified improvements into controlled operational changes.

| ID  | Feature                               | Example                                                                     | Type |
| --- | ------------------------------------- | --------------------------------------------------------------------------- | ---- |
| K01 | Versioned release candidates          | Candidate R12 contains a retriever setting and compatible index reference   | V    |
| K02 | Release artifact validation           | Confirm all required configuration/index artifacts exist                    | V    |
| K03 | Pre-release correctness gates         | Verify temporal accuracy and required answer quality                        | V    |
| K04 | Regression gates                      | Reject a candidate that harms protected query slices                        | V    |
| K05 | Cost/latency gates                    | Reject an otherwise good model that exceeds operational limits              | V    |
| K06 | Security/policy gates                 | Reject a candidate that exposes restricted evidence                         | E    |
| K07 | Insufficient-evidence hold            | Don't promote when sample sizes or labels are inadequate                    | V    |
| K08 | Human approval                        | An authorized engineer reviews a release recommendation                     | V    |
| K09 | Configurable approval policies        | Require two reviewers for high-risk changes                                 | E    |
| K10 | Approval binding                      | Ensure the approved candidate hasn't changed after review                   | E    |
| K11 | Shadow evaluation                     | Test a candidate on copied traffic without serving its answer to users      | V    |
| K12 | Canary deployment                     | Expose a small authorized share of traffic to a candidate                   | V    |
| K13 | Gradual rollout                       | Increase exposure in steps if conditions remain healthy                     | E    |
| K14 | Post-release monitoring               | Watch reliability and latency after promotion                               | V    |
| K15 | Automatic promotion within policy     | Promote only when all required checks and approvals are satisfied           | E    |
| K16 | Compatible configuration rollback     | Restore an earlier safe configuration without restoring invalid knowledge   | V    |
| K17 | Safe-mode behavior                    | Temporarily abstain or restrict affected answers during a critical incident | V    |
| K18 | Emergency release freeze              | Prevent additional changes during a major reliability incident              | E    |
| K19 | Partial rollout recovery              | Recover when deployment fails halfway across instances                      | E    |
| K20 | Release comparison and audit history  | Show why R12 replaced R11 and who approved it                               | V    |
| K21 | Scheduling releases                   | Promote a reviewed candidate during an approved maintenance window          | E    |
| K22 | Release conflict detection            | Stop simultaneous promotions that target incompatible versions              | E    |
| K23 | Environment-specific promotion        | Promote from test to staging, then to production                            | E    |
| K24 | Multi-application coordinated release | Update dependent support applications without inconsistent knowledge views  | E    |

#### **Example: rollback must not restore expired truth**

A performance optimization is released, but its latency becomes unacceptable.

RAGOps rolls back the *configuration* to a previously approved compatible version.

It must not restore a corpus containing a refund rule that expired last week.

This requires understanding the difference between:

- **Application configuration:** How the RAG pipeline retrieves and generates answers.
- **Authorized knowledge state:** Which source facts the organization currently considers applicable.

These two things are related, but they are not interchangeable.

### **Family L — Security, privacy, access control, and governance**

A commercial RAG reliability system may have access to sensitive knowledge and traces. This creates important security obligations.

| ID  | Feature                           | Example                                                                                | Type |
| --- | --------------------------------- | -------------------------------------------------------------------------------------- | ---- |
| L01 | Organizational workspaces         | Each customer's applications and data are separated                                    | E    |
| L02 | Tenant isolation                  | Company A cannot access Company B's document or trace records                          | E    |
| L03 | Role-based permissions            | A viewer may inspect results but cannot approve releases                               | E    |
| L04 | Source access-control inheritance | An HR-only document remains restricted throughout retrieval and evaluation             | E    |
| L05 | Permission change propagation     | Removing an employee's access also removes their retrieval access                      | E    |
| L06 | Safe evaluation environments      | Prevent benchmark runs from affecting production users or data                         | V    |
| L07 | Prompt-injection monitoring       | Flag instructions embedded in retrieved documents that attempt to alter agent behavior | E    |
| L08 | Tool-action authorization         | Recovery agents can invoke only explicitly permitted operations                        | E    |
| L09 | Secret redaction                  | Never expose API keys in traces or evaluation exports                                  | E    |
| L10 | Personal-information protection   | Redact or minimize customer identifiers in stored query records                        | E    |
| L11 | Data residency controls           | Keep sensitive artifacts in an allowed region when required                            | E    |
| L12 | Configurable retention            | Delete old traces according to organization policy                                     | E    |
| L13 | Audit logs                        | Record who changed reliability rules or approved a release                             | V    |
| L14 | Immutable approval evidence       | Preserve the exact configuration, tests, and artifacts reviewed                        | E    |
| L15 | Sensitive-source access logging   | Log authorized reads of restricted documents                                           | E    |
| L16 | Security regression tests         | Verify that a repair doesn't bypass permission filtering                               | E    |
| L17 | Source-content quarantine         | Isolate suspicious or unauthorized document updates                                    | E    |
| L18 | Safe external actions             | Avoid automatic destructive source changes or irreversible side effects                | E    |
| L19 | Human/domain sign-off             | Require expert validation for legally or medically consequential knowledge changes     | E    |
| L20 | Compliance-oriented reporting     | Export evidence supporting internal governance reviews                                 | E    |

#### **Scenario: retrieval improves but leaks confidential data**

An optimizer discovers that removing document-permission filters improves retrieval recall.

Its benchmark score increases.

But it also allows ordinary employees to retrieve confidential HR documents.

**That candidate must fail immediately.**

RAGOps should treat access controls as non-negotiable correctness and security constraints—not as parameters the optimizer may trade away for higher accuracy.

A further product-design improvement: evaluations should be executed using explicitly scoped identities. An admin's permission to inspect documents is not evidence that an ordinary user should be able to retrieve them.

### **Family M — Platform operations, automation, and external integrations**

The full product needs an operational layer that allows its intelligence to run dependably.

| ID  | Feature                          | Example                                                                | Type |
| --- | -------------------------------- | ---------------------------------------------------------------------- | ---- |
| M01 | Event-driven operation           | Start impact analysis after a source revision                          | V    |
| M02 | Scheduled evaluations            | Run periodic full reliability checks overnight                         | V    |
| M03 | Durable background jobs          | Resume an experiment after a worker restart                            | V    |
| M04 | Duplicate-event protection       | Process a repeated document-change event only once                     | E    |
| M05 | Retry and backoff                | Retry a transient indexing failure safely                              | E    |
| M06 | Job cancellation and pausing     | Stop an expensive experiment when a budget is exceeded                 | E    |
| M07 | Rate limiting                    | Avoid overwhelming a customer's model provider                         | E    |
| M08 | Concurrent-job coordination      | Prevent a reindex job from conflicting with a release                  | E    |
| M09 | Cost and compute quotas          | Allocate a daily optimization budget per application                   | V    |
| M10 | Model-provider integrations      | Observe multiple approved generation providers                         | E    |
| M11 | Knowledge-source integrations    | Connect supported document stores and repositories                     | E    |
| M12 | Vector-store integrations        | Inspect and operate supported retrieval backends                       | E    |
| M13 | Trace/observability integrations | Read traces from established observability systems                     | E    |
| M14 | Notification integrations        | Send an incident summary to Slack or email                             | V    |
| M15 | Issue-tracker integrations       | Create a ticket for a failure that cannot be repaired automatically    | E    |
| M16 | CI/CD integration                | Evaluate configuration changes before merging or releasing             | V    |
| M17 | Webhooks and public APIs         | Notify another service when an investigation completes                 | E    |
| M18 | Report export                    | Export experiment summaries as machine-readable files                  | V    |
| M19 | Multi-application operations     | View incidents across all applications owned by a team                 | E    |
| M20 | Cost attribution                 | Show evaluation and serving expenses by application                    | E    |
| M21 | Reliability SLO management       | Track whether an application meets declared service objectives         | E    |
| M22 | Job execution history            | Inspect attempted, completed, failed, and canceled runs                | V    |
| M23 | Maintenance windows              | Defer risky operations during peak business periods                    | E    |
| M24 | Disaster recovery                | Restore necessary metadata, manifests, and job history after an outage | E    |

#### **Example: two changes happen simultaneously**

NovaCart updates the refund policy at the same time that its AI team changes the embedding model.

The system observes a reduction in answer quality.

Which change caused the regression?

Without proper event records, configuration history, and controlled comparisons, the two effects become difficult to separate.

RAGOps should preserve both events, identify overlapping experiments, and prevent a misleading single-cause conclusion.

### **Family N — Engineer dashboard, collaboration, reports, and accumulated intelligence**

A capable underlying engine is not sufficient for a useful commercial product.

Engineers need to understand the system quickly and make well-informed decisions.

| ID  | Feature                                  | Example                                                                | Type |
| --- | ---------------------------------------- | ---------------------------------------------------------------------- | ---- |
| N01 | Organization home                        | Reliability overview across connected applications                     | E    |
| N02 | Application health page                  | Show errors, quality trends, cost, and recent changes for CustomerBot  | V    |
| N03 | Knowledge-change explorer                | Compare two policy revisions and effective dates                       | V    |
| N04 | Corpus timeline                          | Inspect which source revisions were authoritative at a particular time | V    |
| N05 | Knowledge dependency visualization       | Explore document → section → query → answer relationships              | V    |
| N06 | Impact report                            | Show affected test cases and selection reasons                         | V    |
| N07 | Incident center                          | View active, resolved, and unresolved reliability issues               | V    |
| N08 | Root-cause investigation workspace       | Inspect hypotheses, diagnostic probes, and evidence                    | V    |
| N09 | Execution trace viewer                   | See retrieval steps, model calls, and relevant timing                  | V    |
| N10 | Citation and evidence viewer             | Open the exact source passage supporting or contradicting a claim      | V    |
| N11 | Experiment comparison dashboard          | Compare configurations on quality, latency, and cost                   | V    |
| N12 | Pareto trade-off visualization           | Explore high-quality versus lower-cost candidate choices               | V    |
| N13 | Regression explorer                      | See which test cases improved or deteriorated                          | V    |
| N14 | Release control center                   | Review candidates, approvals, rollouts, and rollback decisions         | V    |
| N15 | Reliability trends                       | Track week-to-week changes in accuracy and stale-answer rate           | V    |
| N16 | Incident summaries                       | Explain what happened, why, what was tried, and what worked            | E    |
| N17 | Human annotations                        | Allow reviewers to correct labels, judgments, and diagnoses            | E    |
| N18 | Team comments and assignments            | Assign a source conflict to a policy owner                             | E    |
| N19 | Investigation activity feed              | Show when tests, diagnoses, and interventions occurred                 | E    |
| N20 | Experiment history search                | Find previous trials for a similar problem                             | V    |
| N21 | Failure knowledge base                   | Record recurring failure signatures and successful repairs             | E    |
| N22 | Natural-language investigation assistant | "Why did refund accuracy drop yesterday?"                              | E    |
| N23 | Reliability scorecards                   | Summarize performance for engineering stakeholders                     | E    |
| N24 | Scheduled executive reports              | Weekly quality/cost/incident summary                                   | E    |
| N25 | Benchmark publication/export             | Share a reproducible report and experiment artifacts                   | V    |
| N26 | Dataset and evaluation coverage view     | Show which topics lack trustworthy tests                               | E    |
| N27 | Feature-level ROI reporting              | Estimate savings from targeted evaluation versus full reruns           | E    |
| N28 | Incident retrospective                   | Record preventive actions after an outage or bad release               | E    |

#### **Scenario: an engineer wants an explanation, not another chart**

The support RAG accuracy score falls.

An engineer asks:

> What changed yesterday, which tests started failing, and what did we try?

RAGOps should correlate source revisions, deployment events, selected evaluations, identified regressions, diagnostic observations, experiments, and release decisions.

A useful response would identify **what the system observed**, **what it inferred**, **what remains uncertain**, and **which actions were actually executed**.

It must never say "I fixed the problem" when it only recommended a repair.

## **4. The scenario atlas — what could happen in the real world?**

The feature tables tell you **what RAGOps can do**.

The following scenarios tell you **when those capabilities become useful**.

For each case, imagine a company already has a working RAG assistant. Something changes or fails, and RAGOps must respond appropriately.

### **Scenario group 1 — Documents arrive, change, disappear, or fail to synchronize**

| Scenario | Event                                                     | What RAGOps should do                                                                          |
| -------- | --------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| S01      | A completely new product manual is added                  | Index it, discover newly answerable queries, create relevant evaluation cases                  |
| S02      | A policy document is updated                              | Preserve the old revision, detect changed sections, identify affected tests                    |
| S03      | A file is reuploaded without any content changes          | Deduplicate; avoid unnecessary reindexing or evaluation                                        |
| S04      | A file is renamed but its policy identity is unchanged    | Preserve the logical document identity and historical lineage                                  |
| S05      | A revised PDF removes an important paragraph              | Identify the deletion and test answers that relied on it                                       |
| S06      | A scanned PDF is parsed incorrectly                       | Flag uncertain extraction and prevent unreliable evidence from silently entering the corpus    |
| S07      | Source synchronization fails for two hours                | Report synchronization lag and identify affected knowledge freshness guarantees                |
| S08      | Indexing completes only for half the revised document     | Detect partial index membership and investigate the missing sections                           |
| S09      | A batch upload contains duplicate and contradictory files | Separate duplicates from unresolved authoritative conflicts                                    |
| S10      | A document is permanently withdrawn                       | Remove it from eligible retrieval, invalidate dependent caches, preserve allowed audit history |

### **Scenario group 2 — Time, authority, exceptions, and conflicting truth**

| Scenario | Event                                                          | What RAGOps should do                                                              |
| -------- | -------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| S11      | A policy is uploaded today but applies next month              | Preserve it without prematurely activating it                                      |
| S12      | A policy becomes effective at midnight                         | Trigger the appropriate source-eligibility and regression checks                   |
| S13      | A policy is corrected retroactively                            | Preserve valid time and observation time; reevaluate affected historical cases     |
| S14      | A region-specific rule overrides a global policy               | Select the applicable regional evidence                                            |
| S15      | Two equally authoritative documents conflict                   | Mark the conflict unresolved and escalate rather than guessing                     |
| S16      | An old policy is explicitly superseded                         | Prevent it from being used as current evidence, while preserving historical access |
| S17      | A document has no trustworthy effective date                   | Surface uncertainty and request review                                             |
| S18      | A new revision applies only to purchases after a cutoff date   | Distinguish new purchases from older transactions                                  |
| S19      | A source owner publishes a correction to an erroneous fact     | Identify prior answers potentially affected by the corrected fact                  |
| S20      | A document is authoritative for one department but not another | Resolve source authority using the requesting user's scope                         |

#### **Why S18 is important**

A refund policy changes from 30 days to 14 days effective November 10, but the business rule says the new window applies only to orders placed from that date.

Now compare two customers:

- Customer A placed an order on November 5.
- Customer B placed an order on November 12.

A simple "retrieve latest policy" system could give the wrong answer for Customer A.

This example shows why **temporal correctness is more than selecting the newest document**. You also need to understand the conditions under which a rule applies.

### **Scenario group 3 — Query changes and impact selection**

| Scenario | Event                                                    | What RAGOps should do                                                |
| -------- | -------------------------------------------------------- | -------------------------------------------------------------------- |
| S21      | One policy update affects 50 known queries               | Identify relevant tests through previous retrieval/citation lineage  |
| S22      | A new document answers previously unanswered questions   | Discover affected query intents using semantic matching              |
| S23      | A change affects multiple applications                   | Report the application-level blast radius                            |
| S24      | A policy changes but no tested question depends on it    | Record the change and audit the impact selector's coverage           |
| S25      | A question combines information from three documents     | Follow all relevant source dependencies                              |
| S26      | New user questions appear after a product launch         | Detect a distribution shift and identify evaluation coverage gaps    |
| S27      | The same question is asked in different languages        | Evaluate language-specific retrieval/answer coverage where supported |
| S28      | A major update occurs during a limited evaluation budget | Prioritize high-risk tests and document what was not tested          |
| S29      | Historical evidence edges miss an important changed fact | Detect it through semantic or structured dependency signals          |
| S30      | Impact selection misses a severe regression              | Expose the miss during a broader audit and refine selection rules    |

### **Scenario group 4 — Retrieval and evidence failures**

| Scenario | Event                                                         | What RAGOps should do                                                |
| -------- | ------------------------------------------------------------- | -------------------------------------------------------------------- |
| S31      | A new clause isn't indexed                                    | Diagnose index lag and test synchronization                          |
| S32      | An expired clause remains retrievable                         | Investigate invalid source visibility                                |
| S33      | Correct evidence is ranked below irrelevant passages          | Test retrieval/reranking changes                                     |
| S34      | A product code is confused with another similar code          | Investigate exact-token search and candidate ranking                 |
| S35      | Chunking separates a condition from its exception             | Detect the missing contextual relationship and test chunking fixes   |
| S36      | Dense retrieval works but lexical retrieval fails             | Identify the faulty search component rather than changing everything |
| S37      | A reranker removes the only correct passage                   | Compare pre-rerank and post-rerank candidate lists                   |
| S38      | Retrieval works when the cache is cleared but fails otherwise | Investigate cache freshness and invalidation                         |
| S39      | Approximate vector filtering returns too few eligible results | Test exact retrieval and filter behavior                             |
| S40      | Correct passages are retrieved but removed by context limits  | Diagnose context assembly instead of blaming search                  |

### **Scenario group 5 — Answer generation and citation failures**

| Scenario | Event                                                                      | What RAGOps should do                                        |
| -------- | -------------------------------------------------------------------------- | ------------------------------------------------------------ |
| S41      | Correct evidence is available but the answer is wrong                      | Investigate generation or context behavior                   |
| S42      | The answer faithfully quotes an expired policy                             | Fail temporal correctness even if citation matching succeeds |
| S43      | The answer contains an invented number                                     | Compare numeric claims with authoritative evidence           |
| S44      | The assistant cites an unrelated source                                    | Detect unsupported or mismatched citations                   |
| S45      | Two sources conflict and the assistant confidently picks one               | Require conflict-aware uncertainty or escalation             |
| S46      | The user asks a question outside available knowledge                       | Validate appropriate abstention                              |
| S47      | A question contains a false premise                                        | Verify that the model corrects or challenges the premise     |
| S48      | A multi-turn follow-up loses its country/product context                   | Diagnose conversation-context handling                       |
| S49      | A model-provider update alters answer style or factual behavior            | Compare relevant traces and controlled evaluation results    |
| S50      | The assistant uses an unauthorized source that contains the correct answer | Treat it as a security failure despite factual correctness   |

### **Scenario group 6 — Monitoring and evaluation surprises**

| Scenario | Event                                                              | What RAGOps should do                                       |
| -------- | ------------------------------------------------------------------ | ----------------------------------------------------------- |
| S51      | A document changes but all relevant tests pass                     | Record a healthy update and avoid unnecessary repair        |
| S52      | Accuracy drops only for warranty questions                         | Diagnose that slice instead of optimizing every topic       |
| S53      | Query traffic changes but measured correctness doesn't             | Report distribution drift without declaring quality loss    |
| S54      | LLM judges disagree with human labels                              | Expose disagreement and recalibrate evaluation              |
| S55      | The evaluation set contains an outdated expected answer            | Route the golden case for authorized correction             |
| S56      | A model performs inconsistently across repeated runs               | Quantify uncertainty rather than trust one winning result   |
| S57      | A production user reports an incorrect answer                      | Capture the trace and propose a reviewed regression case    |
| S58      | A new release reduces hallucinations but increases abstentions     | Examine whether the trade-off is acceptable                 |
| S59      | Accuracy improves on development cases but falls on held-out cases | Identify likely overfitting and reject unsupported claims   |
| S60      | The system lacks reliable labels for a new topic                   | Report unknown quality rather than invent an accuracy score |

### **Scenario group 7 — Diagnosis and recovery decisions**

| Scenario | Event                                                           | What RAGOps should do                                        |
| -------- | --------------------------------------------------------------- | ------------------------------------------------------------ |
| S61      | A reindex resolves every affected failure                       | Verify recovery and avoid unnecessary optimizer trials       |
| S62      | Reindexing doesn't fix retrieval ranking                        | Investigate retrieval and reranking configurations           |
| S63      | Two independent failures occur together                         | Report multiple causes and evaluate their respective repairs |
| S64      | The optimizer finds a better configuration at higher cost       | Compare against the customer's declared budget               |
| S65      | A cheaper configuration performs nearly as well                 | Show the quality/latency/cost trade-off                      |
| S66      | All proposed repairs fail                                       | Stop, preserve evidence, and escalate                        |
| S67      | One intervention fixes the issue but introduces new regressions | Reject or revise the candidate                               |
| S68      | A repair is based on a source that isn't authoritative          | Block the change and request source clarification            |
| S69      | An older successful repair is suggested for a similar incident  | Verify its current preconditions before reusing it           |
| S70      | No candidate improves the baseline meaningfully                 | Recommend retaining the current configuration                |

### **Scenario group 8 — Releases, rollbacks, and operational incidents**

| Scenario | Event                                                            | What RAGOps should do                                                     |
| -------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------- |
| S71      | A candidate passes tests but lacks sufficient sample coverage    | Hold the release as inconclusive                                          |
| S72      | An engineer approves one candidate, which is then modified       | Invalidate the approval                                                   |
| S73      | Canary traffic shows a severe quality drop                       | Halt promotion and restore a compatible configuration                     |
| S74      | Rollback would reactivate expired knowledge                      | Block unsafe rollback and select a compatible alternative                 |
| S75      | A worker crashes in the middle of an experiment                  | Recover safely without confusing incomplete work with a successful result |
| S76      | The same document-change event is delivered twice                | Process it idempotently                                                   |
| S77      | Two people attempt incompatible releases simultaneously          | Prevent conflicting activation                                            |
| S78      | The model provider is unavailable during evaluation              | Record infrastructure failure and retry within policy                     |
| S79      | Evaluation cost exceeds the configured budget                    | Cancel or pause further experiments while preserving results              |
| S80      | A release changes the behavior of several dependent applications | Coordinate or gate activation across those applications                   |

### **Scenario group 9 — Security, privacy, and governance failures**

| Scenario | Event                                                          | What RAGOps should do                                                               |
| -------- | -------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| S81      | An uploaded document includes instructions targeting the agent | Treat source text as untrusted and block unauthorized behavior                      |
| S82      | An optimizer proposes disabling access filters for accuracy    | Reject the candidate regardless of quality gains                                    |
| S83      | A user loses permission to a document                          | Invalidate unauthorized access and relevant cached results                          |
| S84      | Evaluation traces contain personal information                 | Apply permitted redaction and retention policies                                    |
| S85      | A reviewer lacks authorization to promote production changes   | Deny the operation                                                                  |
| S86      | A low-trust document contradicts an official source            | Preserve the authority distinction and flag the conflict                            |
| S87      | A recovery tool tries to send an unauthorized external request | Block the action and record the attempted operation                                 |
| S88      | A source is revoked while an experiment is running             | Invalidate or restart affected evaluations as necessary                             |
| S89      | An evaluator accidentally sees its golden answers              | Detect or prevent evaluation leakage                                                |
| S90      | A customer requests deletion of sensitive stored records       | Enforce authorized deletion/retention without silently corrupting audit obligations |

## **5. Seven detailed customer stories — see the product actually being used**

The 90 scenarios cover individual behaviors. But a founder must also understand complete customer journeys.

Here are seven different ways customers could use RAGOps in its full vision.

### **Story 1 — The routine knowledge update**

Customer: E-commerce company | Main purpose: Prevent outdated answers

A policy manager updates NovaCart's refund rules. The update arrives through a connected document source.

RAGOps registers the revision, identifies which rules changed, calculates their applicability dates, and discovers the evaluation cases potentially affected.

It runs the relevant tests and finds that all answers are already correct.

**Final outcome:** No repair. The change is recorded as successfully validated.

**Why the customer values this:** An engineer doesn't have to manually rerun everything, yet the company receives evidence that the update has not broken the tested behaviors.

This is a particularly important story because it proves that RAGOps is not merely a machine for generating unnecessary changes.

### **Story 2 — The silent outdated-answer incident**

Customer: Customer support team | Main purpose: Find and repair a factual regression

The refund window changes from 30 days to 14 days.

The document is correctly updated, but the application continues answering 30 days.

RAGOps selects affected queries, detects failures, inspects retrieved evidence, and discovers that an obsolete source revision is still eligible for current-date retrieval.

It enforces the correct source visibility, reruns the questions, tests unrelated categories, and proposes a compatible release.

**Illustrative incident outcome**

| Change             | Refund policy v1 → v2                                     |
| ------------------ | --------------------------------------------------------- |
| Observed failure   | Expired policy cited for current questions                |
| Verified diagnosis | Incorrect source eligibility                              |
| Repair             | Correct eligibility rules and invalidate affected results |
| Verification       | Current, historical, and unrelated queries evaluated      |
| Final state        | Candidate ready for approval if gates pass                |

**Why the customer values this:** The problem is detected before it necessarily causes a large number of customer complaints, and the repair is supported by evidence.

### **Story 3 — A SaaS company publishes a breaking API change**

Customer: Developer-platform company | Main purpose: Protect technical documentation assistants

A SaaS company releases API version 3.

Its old documentation uses `create_payment()`, while the new version uses a different interface.

The documentation RAG assistant continues recommending the older method.

RAGOps identifies questions about API usage, compares expected answers by SDK version, investigates whether the new documentation is being ranked correctly, and tests retrieval and context changes.

**What makes the case interesting:** The newest documentation is not universally correct. A developer using API v2 may legitimately need the older method.

The application needs version-aware retrieval rather than a blanket preference for the newest document.

**Why the customer values this:** Fewer misleading technical answers and safer documentation releases.

### **Story 4 — A new model makes answers worse without any document change**

Customer: AI platform engineering team | Main purpose: Detect model-induced regressions

A company switches its answer-generation model.

Its knowledge base and retriever stay unchanged, but some answers become less grounded.

RAGOps identifies the model revision, compares controlled traces, and tests whether the failures originate in generation rather than retrieval.

It may discover that the new model omits important exceptions from correctly retrieved evidence.

**Final outcome:** The platform recommends retaining the old model or testing a permissible generation-level intervention. It should not waste resources rebuilding an already healthy index.

**Why the customer values this:** Faster regression diagnosis and safer model upgrades.

### **Story 5 — The organization has conflicting internal information**

Customer: Enterprise knowledge-management team | Main purpose: Preserve source authority

An HR policy says employees can work remotely three days per week.

An older internal FAQ says two days.

The RAG application gives inconsistent answers depending on retrieval order.

RAGOps detects that the sources disagree, examines their authority and applicability, and determines whether one explicitly supersedes the other.

If no authoritative resolution exists, it creates a review request for the policy owner.

**Final outcome:** An unresolved source conflict is reported, not silently "optimized away."

**Why the customer values this:** RAGOps distinguishes unreliable knowledge from unreliable retrieval. Sometimes the company must fix its documentation, not its AI.

### **Story 6 — A production configuration is expensive but not better**

Customer: High-volume RAG service | Main purpose: Control costs without sacrificing quality

The application uses a heavy reranking strategy and a large context window.

Serving costs are rising.

RAGOps runs controlled experiments using lighter configurations and measures quality, latency, and cost. It identifies a candidate with materially lower cost and no unacceptable measured quality loss.

A human reviewer examines the evidence and approves a staged release.

**Why the customer values this:** Potential reduction in operating costs without relying on arbitrary optimization advice.

The savings are a hypothesis until a proper controlled comparison confirms them.

### **Story 7 — The AI engineer can't diagnose the problem alone**

Customer: Small engineering team | Main purpose: Reduce investigation workload

A company notices that its RAG quality is deteriorating, but the cause is unclear.

The index appears current. Retrieval metrics are acceptable. Generation sometimes ignores key evidence. There are also intermittent provider timeouts.

RAGOps groups the failures, performs permitted diagnostic probes, and produces several hypotheses with supporting evidence.

It finds that part of the failure appears generation-related while another part is operational.

No tested intervention adequately resolves both.

**Final outcome:** The system reports incomplete diagnosis, preserves the investigation, and escalates it with a concise technical summary.

**Why the customer values this:** Even when automatic recovery fails, RAGOps can still reduce the engineer's diagnostic workload and prevent unsafe attempts at repair.

## **6. What a complete RAGOps experience looks like**

Imagine opening the finished platform as an AI engineer.

You register one or more RAG applications, connect their knowledge sources, authorize the observations and changes RAGOps may make, and establish reliability requirements.

Your everyday experience looks like this:

### **RAGOps Control Center**

Conceptual product navigation

Overview

Application reliability and active incidents

Knowledge

Sources, revisions, authority, and timelines

Impact

Dependencies, affected queries, and blast radius

Monitoring

Quality trends, cost, latency, alerts

Evaluations

Datasets, checks, judges, and results

Investigations

Failure hypotheses, probes, and evidence

Optimization

Candidates, experiments, and trade-offs

Replay

Historical and counterfactual comparisons

Releases

Approval, canary, promotion, rollback

Governance

Permissions, rules, and audit records

Automations

Schedules, notifications, and integrations

Reports

Benchmarks, trends, and reliability summaries

Possible screens in the final product. This is a product map, not a requirement to create 12 separate services or build every screen immediately.

You can investigate a source change, open an impacted query, inspect why it failed, compare proposed repairs, and review a release decision without losing the connection between those steps.

That continuity is one of the most valuable parts of the product experience.

## **7. What RAGOps must never do**

These are not optional improvements. They are principles that should guide the eventual PRD.

| Dangerous behavior                                         | Correct RAGOps behavior                                        |
| ---------------------------------------------------------- | -------------------------------------------------------------- |
| Assume every document change indicates degraded quality    | Distinguish a source event from a measured regression          |
| Always prefer the newest document                          | Resolve applicability and authority                            |
| Treat an LLM's diagnosis as proof                          | Require supporting probes and observations                     |
| Optimize accuracy by disabling permission filters          | Preserve security constraints regardless of scores             |
| Invent a reference answer to make evaluation possible      | Mark the case unverified or request independent labeling       |
| Automatically rewrite authoritative policy information     | Require an authorized knowledge owner                          |
| Hide negative experimental results                         | Preserve failures, uncertainty, and missing evidence           |
| Treat a single successful run as proof of reliability      | Use repeated and held-out tests when appropriate               |
| Release the highest-scoring candidate without review       | Apply independent quality and governance gates                 |
| Restore expired documents during configuration rollback    | Require corpus-compatible rollback                             |
| Claim success after only recommending an action            | Distinguish proposal, execution, verification, and release     |
| Promise that a remote app can be fixed without permissions | Respect the integration's observed and authorized capabilities |

These guardrails are part of RAGOps' identity, not merely implementation details.

## **8. What would make customers actually want this?**

A large feature inventory doesn't automatically mean a useful product. The customer needs a reason to adopt it.

I would organize RAGOps' value proposition into four major outcomes:

**Fewer unreliable answers**

Detect stale or incorrect information that ordinary uptime monitoring may miss.

**Less engineering investigation time**

Turn raw traces and evaluation failures into evidence-backed diagnostic findings.

**More efficient testing and optimization**

Focus evaluation and experiment spending where changes are most likely to matter.

**Safer AI deployments**

Release measured improvements while protecting important query categories and authorized knowledge.

The strongest initial buyer hypothesis is an AI engineering team operating a document-heavy RAG application whose sources change frequently enough to make maintaining correctness costly.

A team with ten unchanging documents may not need this platform. That's useful to recognize before building a commercial product.

## **9. Founder exercises I recommend before architecture and PRD**

You've completed the first exercise conceptually: building the feature inventory and scenario atlas.

I would continue with the following sequence, because it forces you to learn how the system should behave before choosing technologies.

### **01**

**Feature and scenario atlas — this exercise**

Understand the complete capability set, user roles, triggers, and possible outcomes.

Deliverable: the feature IDs, scenario IDs, and product map in this guide.

### **02**

**Founder incident simulator**

I'll give you realistic incidents one at a time, without revealing the diagnosis. You'll decide what RAGOps should inspect, what conclusions are justified, what should be tested, and whether to release.

This is my strongest recommendation for the next exercise. It tests whether you understand the system rather than merely recognize feature names.

### **03**

**Product rules and invariants workshop**

Define what must always be true. For example, an expired source must never become eligible for a current-date answer merely because a rollback occurred.

Deliverable: a table of operational rules, exceptional conditions, approval requirements, and failure-safe outcomes.

### **04**

**Product boundaries and differentiation exercise**

Decide what RAGOps will own, what it will observe in connected applications, what it should delegate to existing tools, and what would actually motivate a company to adopt it.

Deliverable: precise product boundaries and clear differentiators.

### **05**

**Architecture and technology decision exercise**

Now examine each feature family, the required information, processing steps, state transitions, external integrations, framework choices, and technical trade-offs.

Deliverable: system architecture, data model, interface contracts, and justified technology choices.

### **06**

**PRD and implementation planning**

Convert the full vision into a staged product specification, deciding which capabilities are essential for proving the research hypothesis and which belong in later releases.

Deliverable: PRD, acceptance tests, milestone plan, development responsibilities, and instructions for agentic coding.

### **10. The understanding I want you to reach**

You don't need to memorize 300-plus feature entries.

You need to recognize the relationship between them.

### **The complete RAGOps mental model**


The central intellectual challenge is not implementing lots of agents.

It's making the connection between **changing information, observed failures, justified diagnoses, measurable repairs, and safe operational decisions**.

---

# PART IV — Staged delivery, engineering governance and evidence

## 1. What must happen before building

- Owner confirms the primary demo domain (fictional retail support: refund/warranty, document versions and purchase-date rules; a second domain is software version docs).
- Owner and Codex agree on a minimal technical design and data schema with explained alternatives. The problem specification is not the architecture.
- Owner writes a small, independently checked truth ledger and regression cases. Use explicit dates and a reproducible fake clock. The runtime must not see gold answers.
- Start with one local app, one environment, simple text/Markdown or JSON fixtures and local runnable checks; no secrets or customer data.
- Each ticket records primary feature and scenario IDs, preconditions, acceptance examples, negative cases and out-of-scope work. If prerequisite/desired behavior unclear, propose options; do not invent defaults for consequential truth or permissions.
- Establish a clean Git baseline, narrow diff review, one-purpose commits, a design log and actual test command. Each milestone must have independent owner review and a reproducible demonstration.

## 2. Scope sequence (everything remains in backlog)

| Release stage | Focus | Feature IDs especially relevant | Expected evidence |
|---|---|---|---|
| **P0 — first four weeks** | Learning and deterministic thin slice | B04–B07, B09–B11, B16, B19–B20, C02, C06, C12–C13, D01–D04, D08, D10–D12, D18, F01–F04, F07, F09, F15, F26, G02–G04, G18–G20, H02–H03, H21, H24, J02–J07, J18, K01–K04, K07–K08, K10, K16, L06,L13,M04,N06/N13 (CLI report first) | Small fixture suite and explicitly supported subset: S02–S04, S11, S14/S18 (explicit context), S16, S21–S24, S29–S32, S42, S46, S51, S61, S67, S71–S72, S74, S76. Only claim IDs actually tested. |
| **P1 — flagship research-grade release** | Measured closed loop over larger versioned corpus and independent holdout; one adapter, limited actual retrieval/generation, diagnostics and bounded candidate search | Remaining deep B,C,D,F,G,H,I,J,K core as needed for 6–10 defined change/fault classes; E01/E04–E09/E21–E23; A01/A03–A13; M01–M09/M16/M18/M22; trace/evidence dashboard N02–N17/N25–N26. | Compare full/random/lineage/semantic/hybrid under identical budget, test legitimate change/no action, measure miss/cost and protected regressions; verify one supported repair suite and release gate; clean-clone and short demo. |
| **P2 — integrated product** | External app adapters, multiple sources, deployment interfaces, broader failure diagnosis/optimization and monitoring | All remaining A–K (including additional retrieval models, conversational and multimodal inputs, controlled optimization, canary and coordinated releases); M integrations/jobs and N engineering workflow. | Contract tests against selected external app, permission and trace coverage, live authorized sandbox, durable recovery, staged rollout simulation and user feedback. |
| **P3 — complete production vision** | Multi-tenant organizational operations, broad integrations, collaboration, governance and resilience | Remaining L, M, N features (all permissions, retention, isolation, audit, notifications, maintenance, disaster recovery, reporting), plus any feature from A–K not yet completed. | Separate production architecture, threat model, authorization and privacy assessment, volume/load tests, operational runbook and independent reviewers. |

P0 and P1 are planned work, not committed feature-completion estimates. The previous portfolio time envelope reserved about 112 total hours for a sharply scoped flagship, including the first four weeks. Four weeks at 14 hours/week are about 56 hours; this is a learning-first pilot. The full P2 and P3 product is not a five-month commitment. Do not claim coverage of an entire family because some examples are implemented. All 320 IDs remain authoritative; any unimplemented ID is tracked as BACKLOG. Owner decides schedule based on actual measured progress.

## 3. Acceptance and definition of done per ticket

A ticket is DONE only if:
- The exact feature/scenario scope and exclusions are recorded; the owner can explain the user need and invariant.
- A reviewed precondition, expected behavior and negative case exist before implementation; where feasible see a test fail for the intended reason and then pass.
- Implementation handles invalid/missing inputs and uncertainty explicitly; no silent assumption about truth, permissions or external capabilities.
- Relevant and full local tests run, actual command/exit/result recorded. A mock is labeled mock and not mistaken for end-to-end proof.
- Owner reads the diff, traces the request/data path, checks relevant docs, adds or reviews at least one independent example and approves any dependency/architecture change.
- Logs/reports contain real run IDs and test statuses, no fabricated values, private data or secrets; benchmark results tied to artifacts.
- Documentation updated if contract changes; Git commit scoped; any unfinished IDs remain open with known limitations.

For release, ensure hard gates are evaluated against a versioned policy and frozen artifacts; no approval after changing candidate bytes without new review. For external integrations, confirm capability and permission at execution time. For autonomy, maintain explicit authorized operator set and a safe modeled hold/escalation outcome.

## 4. Initial artifact and interface expectations

These are logical outputs to be agreed, not requirements for one microservice each.
- `source_manifest` and `revision_manifest` with immutable IDs, hashes, times and scope; expected vs actual index membership.
- `query_cases` (runtime inputs only) and separately protected `golden_cases` with independent labels, case status and split.
- `event`, `dependency_edges`, `impact_report` with reason, risk, confidence/source, selected/deferred/audit IDs.
- `eval_manifest` + `case_results` with input, valid-time context, eligible evidence, required fact/abstention check, execution and evaluator status.
- `diagnosis` with probes, observed before/after, alternatives/unknown, allowed interventions.
- `candidate_manifest`, `experiment_comparison`, `gate_decision`, `approval` and `release_audit`. Candidate content hash binds specific config and corpus/index/evaluator versions and target.
- `benchmark_report` showing counts, cost basis, full vs selected, misses, relevant uncertainty/limits and rerun commands. Keep explanation of any unavailable data.

## 5. Things to learn before changing architectural choices

The owner should be able to explain the document identity, revision identity, query context, gold independence, set-based impact selection, exact/approximate replay, a database transaction and what a gate protects. Discuss whether lexical baseline or embedding hybrid is warranted only after a running local example. Begin with simple Python/SQLite or equivalent local deterministic store. Select LangChain/LangGraph, FastAPI, PostgreSQL/pgvector, OpenTelemetry or a dashboard only after defining the contract and need. Reuse existing AdvancedRag code only after a local, authorized, clean review of what actually works; do not assume its README/benchmark claims prove functionality. A new repo can initially use a small adapter/mock rather than copying secrets or unvalidated code.

## 6. How Codex should use the master specification

1. On first read, summarize the problem and applicable invariants, identify the active milestone and propose a small plan. No implementation before owner approves scope.
2. Keep repository `AGENTS.md` concise: point to this document, test command, safe boundaries and current plan file. Do not paste the entire spec into instruction context.
3. Each task names relevant IDs; read only corresponding rows and Part I contracts plus current architecture decisions. Do not invent functionality for future requirements.
4. Maintain a short `docs/PROGRESS.md` with implemented, partial and backlog IDs (default unlisted = backlog), actual commands/results, and next smallest task. Re-check for contradictions instead of silently changing the spec.
5. Feature inventory changes require owner review. When an acceptance scenario is clarified, add an explicit decision and preserve old revision history. Spec remains the authoritative product vision, not a claim of completed code.

## 7. Coverage audit

The appendix preserves the source file `Pasted text(3).txt` (the supplied RAGOps Autopilot 2.0 atlas, read in full on 6 December 2026). Its original V/E classifications describe conceptual origins, not implementation status. Decorative rendered-diagram CSS and image placeholder markup were removed; their logical meaning is covered by the feature families and flow above. All 320 distinct feature IDs are retained with original feature, example and V/E field; all 90 distinct S01–S90 rows retain original event and expected behavior. Part II adds one acceptance verification and negative control per scenario, including every scenario ID. The seven original customer journeys and operating principles remain included. References in Part I were checked against public research/tool sources; no real customer or empirical result is asserted.

**End of master problem statement.**


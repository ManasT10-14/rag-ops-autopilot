# Week 4 — Safe closed loop

**Planned dates:** 29 December 2026–4 January 2027 · 7 sessions, roughly 2 hours each.

**Weekly goal:** One local end-to-end incident: observed failure → diagnosis → isolated candidate → controlled replay → safe simulated gate.

**Relevant scope:** G02–G04/G18–G20/G22; H02/H03/H21/H24; J02–J07/J14/J18; K01–K04/K07/K08/K10/K16; S31/S32/S42/S61/S67/S71/S72/S74.

**Out of scope:** No live app changes, real release, unsafe rollback, production integrations or broad agent framework.

## Week gate (check on the last day)

Local thin-slice demo and negative control, observable evidence, independent reruns including protected cases, exact human approval binding, reproducible clean clone, honest limitations and own technical explanation.

Check the previous week's gate before starting dependent work. Keep actual progress in docs/PROGRESS.md; the plan itself is not a completion record.

## Daily tickets

At the start: set the current ticket in docs/ACTIVE_MILESTONE.md. Read the detailed ownership guide's matching day if you need explanation or docs. Use the short Codex request below inside the plan-first workflow in AGENTS.md. On coding days, approve plan/test/implementation separately. At the end: independently check proof, then update PROGRESS and your own LEARNING_LOG. Stop if blocked; do not skip essential checks.

### D22 — Day 22: Diagnose observed failure (29 Dec 2026)

- **Learn:** Separate symptom, hypothesis, evidence and unknown.

- **Read / spec context:** G02–G04/G18–G20/G22; S31/S32/S42.

- **You do first:** Inspect expected vs observed membership of R2 refund. Write symptom, cause hypothesis, evidence and counterevidence. Remove observation and predict UNKNOWN.

- **Ask Codex:** Plan evidence-based rules reporting supported cause(s), evidence refs, missing observations, CONFIRMED/SUSPECTED/UNKNOWN. No labels/gold access or guessed root cause.

- **Done only when:** Missing-member cause supported by observed data; healthy and ambiguous case checked; explain same symptom could have different causes.

- **If stuck / time runs out:** One confirmed cause plus honest unknown. No LLM diagnostic agent or automatic repair.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D23 — Day 23: Stage a repair candidate (30 Dec 2026)

- **Learn:** Change candidate state, never change truth or original baseline.

- **Read / spec context:** H02/H03/H21/H24; S61/S67.

- **You do first:** Draw baseline K1 index missing R2 refund vs separate candidate restored using authorized member; Q2=14 and Q6=12 months must be checked.

- **Ask Codex:** Plan one local reindex repair with preconditions, candidate manifest, immutable original, affected + protected reruns and failed/no-action control.

- **Done only when:** Observe actual candidate test results and intact baseline. Success is not release. Failed repair remains visible.

- **If stuck / time runs out:** One repair operator only; no live mutation, new external integration or edit to trusted policy.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D24 — Day 24: Replay controlled comparison (31 Dec 2026)

- **Learn:** Compare configuration changes at fixed knowledge, then four cells if possible.

- **Read / spec context:** J02–J07/J14/J18.

- **You do first:** Draw K0/K1 rows and C0/C1 columns. Predict version-appropriate refund, stable warranty, and which combos may be invalid.

- **Ask Codex:** Freeze corpus/config/query/eval IDs, rerun original vs candidate on fixed K1; four cells where meaningful, unsupported explicit. No unjustified causal claim.

- **Done only when:** Reproduce pair with same truth/context; K0/K1 use appropriate oracles. Report unknown/unsupported and replay limits.

- **If stuck / time runs out:** Paired controlled comparison minimum. Defer four-way if combinations not valid.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D25 — Day 25: Release safety gate (1 Jan 2027)

- **Learn:** Understand evidence/approval binding and compatible rollback.

- **Read / spec context:** K01–K04/K07/K08/K10/K16; S67/S71/S72/S74.

- **You do first:** Handwrite truth table: missing approval/check HOLD; hard protected failure REJECT; changed manifest HOLD for fresh approval; valid complete + matching approval ELIGIBLE. Incompatible revoked rollback REJECT.

- **Ask Codex:** Implement local decision only (pointer simulation optional if safe); bind approval to exact config/snapshot/eval/candidate identity and verify again. Test negatives; no real writes.

- **Done only when:** Independent gate checks and reason codes; no approved changed hash or unsafe rollback; HOLD for unrun required check; do not claim deployed.

- **If stuck / time runs out:** Keep a read-only decision if atomic update can't be guaranteed. No eligibility claim without evidence.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D26 — Day 26: Connect end-to-end demo (2 Jan 2027)

- **Learn:** Make the vertical slice run from one documented CLI.

- **Read / spec context:** Only verified earlier slices (trace feature coverage accurately).

- **You do first:** Write expected story: R1 → R2 → isolated missing member → selection → failure → diagnosis → candidate → affected/protected replay → gate. Predict blocked case.

- **Ask Codex:** Plan smallest orchestration linking existing modules; actual IDs, results and limitations. Implement documented CLI only after plan approval; no fake logs.

- **Done only when:** Personally run complete local demo and blocked case, show actual outputs and where code produces them. End-to-end test if implemented.

- **If stuck / time runs out:** Unfinished component must report NOT_IMPLEMENTED/HOLD; document missing step, not fake success.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D27 — Day 27: Clean clone and documentation (3 Jan 2027)

- **Learn:** Learn reproduction without hidden local state.

- **Read / spec context:** Week 4 verified slice; no new feature IDs.

- **You do first:** Inspect git status, reviewed commits, ignored secrets/DBs; clone locally to fresh unused sibling folder and follow verified README setup.

- **Ask Codex:** Read-only reviewer: identify claims beyond evidence, reproducibility/security failures and unnecessary complexity. Small fixes only; optional CI after local proof.

- **Done only when:** Clean local run of actual test/demo commands or precise blocker; README accurate, no real deployment or push.

- **If stuck / time runs out:** If setup unavailable offline, record exact failure and last verified local result; don't make reproducibility claim.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D28 — Day 28: Teach-back and next step (4 Jan 2027)

- **Learn:** Prove ownership and select one sensible follow-up.

- **Read / spec context:** Only actually implemented features; full master stays backlog.

- **You do first:** Close Codex. Draw the architecture, trace Q2 and held gate, add or propose one new test yourself, predict/run and inspect. Practice 3-min demo + explanation.

- **Ask Codex:** Interview me one question at a time; require file/function, data flow, trade-offs and actual evidence. Hints only. Recommend one next ticket based on gaps.

- **Done only when:** Week 4 gate or honest blocker and next smallest fix; learning self-score, own retrospective and evidence-backed demo.

- **If stuck / time runs out:** If essential concept not understood, take targeted catch-up. Don't jump to all advanced features.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

# Week 1 — Foundation

**Planned dates:** 8–14 December 2026 · 7 sessions, roughly 2 hours each.

**Weekly goal:** A working local package, safe setup and an immutable revision registry.

**Relevant scope:** B04–B06 (plus model preparation for B09–B10); S02–S04 narrow fixture coverage.

**Out of scope:** No API, LLM, database, advanced retrieval, dashboard or deployment.

## Week gate (check on the last day)

CLI and tests actually run; duplicate R1 keeps one record, distinct R2 adds one, old R1 readable, same bytes in distinct logical docs not merged. Explain identity vs hash. No unresolved history mutation.

Check the previous week's gate before starting dependent work. Keep actual progress in docs/PROGRESS.md; the plan itself is not a completion record.

## Daily tickets

At the start: set the current ticket in docs/ACTIVE_MILESTONE.md. Read the detailed ownership guide's matching day if you need explanation or docs. Use the short Codex request below inside the plan-first workflow in AGENTS.md. On coding days, approve plan/test/implementation separately. At the end: independently check proof, then update PROGRESS and your own LEARNING_LOG. Stop if blocked; do not skip essential checks.

### D01 — Day 1: Become the product owner (8 Dec 2026)

- **Learn:** No implementation. Understand the product boundary.

- **Read / spec context:** Master Parts I/IV; S02, S11, S18, S21, S29–S32, S42, S51, S61, S67, S71, S74.

- **You do first:** Draw source → RAG app → answer; RAGOps observes, proposes; human decides. Predict Q1/Q2 and missing context. Write the small pilot scope.

- **Ask Codex:** Explain the incident in simple terms, ask me three questions one at a time, challenge my scope and distinguish legitimate change from regression. No edits.

- **Done only when:** My own scope note, two correct predictions, one blocked case and a 60-second explanation. No code/tests expected.

- **If stuck / time runs out:** If unsure, ask a narrower product question; remain D01. Follow START_HERE's full worked day.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D02 — Day 2: Prepare workspace safely (9 Dec 2026)

- **Learn:** Use Git and a local Python environment.

- **Read / spec context:** Guide §5; no feature implementation.

- **You do first:** Open chosen folder; run Get-Location, git --version and py -3 --version (or python --version). Inspect any existing repo. Create .gitignore before .venv; only git init if truly new.

- **Ask Codex:** Read-only check of path, repo, interpreter and dependencies. Explain the exact safe setup commands; don't install or initialize until I approve.

- **Done only when:** Correct root, venv interpreter path and pytest version verified (no test success claim yet); .venv, secrets and local artifacts ignored. Preserve existing repo.

- **If stuck / time runs out:** If install fails, record command/error and use the setup day to diagnose; no global installs or system policy changes.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D03 — Day 3: Set Codex context (10 Dec 2026)

- **Learn:** Learn what a small spec and durable instructions do.

- **Read / spec context:** B04–B06; S02–S04; guide §6.

- **You do first:** Read AGENTS.md; review the proposed ADR-001. Write three acceptance examples: duplicate R1, changed R2, distinct docs with same bytes.

- **Ask Codex:** Review the starter docs and propose only a short README and Week 1 scope alignment. Do not write app code, rewrite the full master or mark features done.

- **Done only when:** Root instructions, current milestone and progress notes match my intent. I can explain why deterministic local first. Review initial docs and commit if setup ready.

- **If stuck / time runs out:** If unclear, read the small template and edit only the scope. Do not create placeholder code.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D04 — Day 4: First tiny program and test (11 Dec 2026)

- **Learn:** Learn package entry point, assertions and pytest.

- **Read / spec context:** Guide Day 4; minimal foundation (no product feature claimed).

- **You do first:** In scratch, write status() returning LOCAL PILOT; predict a correct and wrong assertion. Open the installed pytest getting-started resource linked in guide.

- **Ask Codex:** Plan a small package and test so python -m ragops prints local status. Test first where meaningful, then wait. No DB, network or release claim.

- **Done only when:** Run .\.venv\Scripts\python.exe -m ragops and -m pytest -q after implementation; observe a genuine test failure then correct pass. Explain entry point.

- **If stuck / time runs out:** If import/setup fails, fix interpreter/cwd and minimal package before adding anything. No false green claim.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D05 — Day 5: Design core data model (12 Dec 2026)

- **Learn:** Understand document identity, revision identity, hash, immutable storage.

- **Read / spec context:** B04–B06, B09–B10; S02–S04.

- **You do first:** Draw doc_id → [R1,R2]; hash '30 days' and '14 days' using hashlib in scratch. Sketch dates, scope, source and revision IDs. Explain same bytes vs same document.

- **Ask Codex:** Compare dict/dataclass/validation library; propose simplest explicit model and acceptance tests. Define semantic metadata used in revision identity; reject malformed inputs. No DB/retriever yet.

- **Done only when:** Reviewed model; valid records supported, invalid date rejected; distinct logical docs never merged solely by bytes. Explain immutable nested data.

- **If stuck / time runs out:** Choose smallest plain Python contract; defer advanced validation but never guess missing date/scope.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D06 — Day 6: Register revisions immutably (13 Dec 2026)

- **Learn:** Make ingestion idempotent and retain history.

- **Read / spec context:** B04–B06; S02–S04.

- **You do first:** Predict registry counts: R1 => 1; same R1 => 1; changed R2 => 2; other document with same bytes separate. Try to mutate a returned revision and check original remains unchanged.

- **Ask Codex:** Implement only in-memory registry after test review; cover duplicate, changed semantic metadata, distinct docs, rename with known logical ID, immutable old history.

- **Done only when:** Focused registry checks + full suite; personally read R1 after R2. Document exactly which feature portions were tested.

- **If stuck / time runs out:** Complete dedup and immutable history first. Defer extra rename cases explicitly; do not progress with mutable history.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

### D07 — Day 7: Week 1 review (14 Dec 2026)

- **Learn:** Verify foundation and ownership, no feature expansion.

- **Read / spec context:** B04–B06; S02–S04.

- **You do first:** Without Codex, run CLI/tests, inspect commit/diff, locate registry and make one new input prediction. Explain doc ID vs hash.

- **Ask Codex:** Read-only review; give confirmed defects, exact file/line, reproductions, test gaps and hypotheses separately. Quiz me; no edits.

- **Done only when:** Pass Week 1 gate or record precise blocker, fix narrow issues and repeat checks. Write actual results in PROGRESS and a reflection.

- **If stuck / time runs out:** If registry/test foundations missing, use next session to catch up. Do not start resolver on broken contracts.

- **End:** record actual status, result, one lesson and next smallest step (no invented evidence).

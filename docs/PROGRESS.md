# Progress — facts, not calendar promises

**Latest recorded push:** Manas pushed the initial project setup to `ManasT10-14/rag-ops-autopilot`. On 13 December 2026, local `main` and GitHub `main` were verified at commit `8738b83` (`Initial project setup`).
**Last signed-off ticket:** D02 — DONE.
**Last application test run:** `NOT_RUN`. D02 verified the pytest installation.
**Next action:** Start [D03 — Set Codex context](plans/WEEK_01.md#d03--day-3-set-codex-context-10-dec-2026) in the next session.

## Latest development checkpoint

- **Resume point:** [D03 — Set Codex context](ACTIVE_MILESTONE.md), `NOT_STARTED`, after D01 scope and D02 workspace sign-off. Start by writing the three revision registry acceptance examples in your own words. Then review the README and the Week 1 scope against them.
- **Implementation:** The checkpoint contains planning and environment setup. The CLI, registry, application tests and evaluations are pending.
- **Verification (13 December 2026):** A fresh Windows clone with the proposed setup files installed the locked environment and reported Python 3.15.3 and pytest 9.2.0. `python -m pytest -q` collected zero tests (exit `5`). A local Git rehearsal recovered an unfinished checkpoint and rejected a divergent fast-forward. Codespaces, Codex Cloud and hosted CI runs are pending.
- **Decisions and ownership:** [D01 product decisions](DECISIONS.md#d01--product-decisions-for-the-four-week-novacart-pilot) cover applicable refund answers, missing purchase dates and mandatory G1 gate evidence. ADR-001 remains proposed. The D03 identity and immutability teach-back and owner approval are pending. The [learning log](LEARNING_LOG.md) is for the owner's own entries.
- **Git:** Published baseline is `main` at `8738b83`. The designated development branch is `codex/ragops-dev`. Use the branch tip containing this handoff as its checkpoint SHA and confirm it against GitHub before switching devices.
- **Open setup work:** Verify Codespaces and Codex Cloud against the first published development checkpoint. See [setup and handoff procedures](DEVELOPMENT.md).

| Week | Planned dates | Actual state | Evidence / blockers |
|---|---|---|---|
| W01 | 8–14 Dec 2026 | IN_PROGRESS | D01 and D02 signed off. Week 1 gate pending. |
| W02 | 15–21 Dec 2026 | NOT_STARTED | — |
| W03 | 22–28 Dec 2026 | NOT_STARTED | — |
| W04 | 29 Dec 2026–4 Jan 2027 | NOT_STARTED | — |

## D01 sign-off — 13 December 2026

- **Status:** DONE. Manas wrote the four-week pilot scope and drew the policy source, RAG application, RAGOps, and human reviewer flow. Both were reviewed in chat. The three product decisions are recorded in [DECISIONS.md](DECISIONS.md).
- **Teach-back evidence:** Owner-reported score of 95/100. Manas independently predicted 30 days under R1 for November 9 and 14 days under R2 for November 10. He explained how to verify a missing index member and why skipping the mandatory G1 check keeps the candidate on `HOLD`.
- **Lesson:** Compare the expected policy snapshot with actual index membership to diagnose the missing passage. The release gate checks required evidence for the exact candidate independently of impact selection.
- **Application tests:** `NOT_RUN`. D01 was a product-scope and understanding check.
- **Next:** D02 workspace setup. Read-only preflight found Git 2.47.1.windows.1 and Python 3.11.4 in the starter workspace. Git found no repository, and the folder has no `.gitignore` or project virtual-environment interpreter.

## D02 sign-off — 13 December 2026

- **Status** DONE. Manas initialized Git and verified that `git rev-parse --show-toplevel` reports `C:\Users\offic\OneDrive\Desktop\rag-ops-autopilot`. Git reported version `2.47.1.windows.1`.
- **Ignore rules** Manas created `.gitignore` before `.venv`. `git check-ignore` confirmed rules for `.venv`, `.env`, secret files, Python caches, local databases and their sidecars, and generated local artifacts. `.env.example` and `docs/DECISIONS.md` remain eligible for tracking.
- **Python and pytest** Manas used `uv` 0.11.16 to create `.venv` and install pytest there. Running `.\.venv\Scripts\python.exe` reported its executable under the project’s `.venv` and Python `3.15.3`. Running `.\.venv\Scripts\python.exe -m pytest --version` reported `pytest 9.2.0`.
- **Teach-back** Manas correctly explained that `AM README.md` combines a staged addition with an unstaged edit. After the exercise, Git showed `?? README.md` and `!! .venv/`.
- **Application tests** `NOT_RUN`. The session verified workspace setup and preserved the Day 1 records. Week 1 acceptance remains pending.

## Daily entry (copy one each day, 5 minutes)

### D__ | Actual date: __
- Ticket status: NOT_STARTED / IN_PROGRESS / PARTIAL / BLOCKED / DONE
- What actually works:
- Relevant files or evidence (include exact spec portion if implemented):
- Commands run and actual result (or NOT_RUN + reason):
- What failed / remains:
- Commit ID (if reviewed and committed):
- Next smallest step / blocker:
- Week gate: pending / met / not met (only for review days)

When handing off, refresh the latest checkpoint above with the branch, last published base if useful, relevant code or files, actual test and evaluation results, bugs or unresolved questions, pending approval or teach-back, and the exact next action. Link to decisions and owner learning records. Identify the checkpoint commit by the published branch SHA after committing. Keep public notes focused on project facts.

## Status meanings

- DONE: the day's required output exists, I independently checked it, and I can explain it.
- PARTIAL: some behavior works, but a required check or understanding is missing.
- BLOCKED: a specific issue prevents progress; write the exact issue and next action.
- NOT_RUN: a test did not execute; it is not a pass.

The complete master backlog remains unchanged. A date passing is not evidence that a ticket is done. Never fill future entries with imagined results.

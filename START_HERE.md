# Start here — Manas's RAGOps development pack

You do not need to generate your own planning system before Day 1. It is ready. You own the answers; Codex helps with planning, implementation, testing and explanation.

## 1. Set up the documents (5–10 minutes)

- Extract the ZIP into an empty folder you choose. It contains a top-level ragops-autopilot folder.
- If you already have a project repository, **do not overwrite its files**. Compare/diff the starter files, keep your existing work and copy the new planning docs into their corresponding places.
- Open the ragops-autopilot folder in your code editor or Codex. On Day 1 you may also simply read the files in a Markdown viewer; no Python environment or Git setup is required yet.
- The full master and revised guide are included unchanged in docs/. You don't have to download them separately.
- AGENTS.md must be in the project root, alongside docs/, not buried in docs/. It tells Codex how to work with you.
- Day 2 is the proper workspace, Git and Python setup day. Do not initialize an existing repo, install unneeded libraries or edit application code today.

## 2. What each file is for

| File | Purpose | When to open |
|---|---|---|
| AGENTS.md | Permanent working instructions for Codex | At the start; change only if you agree |
| docs/ACTIVE_MILESTONE.md | Today's approved scope | Each day |
| docs/plans/WEEK_01.md ... WEEK_04.md | 4 weekly plans, 28 daily tickets, already written | Only your current week/day |
| docs/plans/SHARED_EXAMPLE.md | One fictional policy example | When a task needs example data |
| docs/DECISIONS.md | Important choices, not daily notes | When deciding something substantial |
| docs/PROGRESS.md | Real results, done/partial/blocker | End of every day |
| docs/LEARNING_LOG.md | Your own understanding | End of every day |
| docs/RAGOps_Autopilot_2.0_Master_Problem_Statement.md | Full long-term WHAT and WHY | Search relevant spec IDs only |
| docs/RAGOps_28_Day_Codex_Ownership_Guide.md | Detailed HOW and WHY, references, prompts | Current day's section if needed |

The week files are prefilled plans, not proof of completion. You only maintain the active milestone, progress and log; decisions occasionally. Do not make 28 extra planning files or fill in future results. All planned dates match 8 December 2026 – 4 January 2027 (2 hours per day). If you need extra sessions, keep the gates rather than rushing; no calendar change was made.

## 3. Your first task today (Day 1, 8 December)

Open docs/plans/WEEK_01.md and docs/plans/SHARED_EXAMPLE.md. Leave docs/ACTIVE_MILESTONE.md on D01. Read the Day 1 plan. No application code today: you're defining what it means to build the right thing.

### Worked example: one entire 2-hour Day 1 session

Everything below is an example of how to work, not a claim that you already did it.

**0–15 min — Understand the problem without AI.**

Draw four boxes on paper: Policy documents -> RAG app -> answer; RAGOps observes the change/app behavior -> human approver. RAGOps proposes a safe repair to the connected app; the business owns the policy. Use the toy example: old rule = 30 days; revised rule = 14 days for orders from Nov 10. Predict answers for an order on Nov 9 and Nov 10. For a missing date, what should happen? Write your own predictions first, then check the shared example.

**15–30 min — Tell Codex what you are trying to learn.**

In Codex, open the folder containing AGENTS.md and docs/. Paste this prompt (read-only):

~~~text
Read AGENTS.md, docs/ACTIVE_MILESTONE.md, Day 1 in
docs/plans/WEEK_01.md, docs/plans/SHARED_EXAMPLE.md,
and relevant sections of the master statement.
I am on Day 1 and want to own the project.
Do not write code, create files, install anything or change the scope.
Explain the product in simple terms using R1 and R2. Show
the actors, inputs, outputs, and one legitimate change vs a
regression. Ask me three product questions, one at a time;
wait for my answers and correct my misunderstandings with hints.
Then help me write a small 4-week pilot scope and identify
what stays backlog. Do not answer the questions for me first.
~~~

If you opened an existing repo, confirm the folder first. If the files aren't available to Codex, direct it to them; do not assume it read them.

**30–55 min — Answer its questions yourself.**

Possible questions (Codex might ask different ones):

1. Is 30 days always wrong after the update?
2. Who is allowed to change the actual policy? Is a repair the same as changing business truth?
3. What does RAGOps do when it cannot confirm that a fix is safe?

Try answering before looking below.

Example answer pattern: the older rule is correct for its historical cohort; a new rule is expected for the new cohort. The business owns the policy; RAGOps proposes changes to the application, not source truth. Missing evidence means do not promote a candidate. You may need to clarify an ambiguous user query instead of guessing.

**55–80 min — Decide what counts as a result.**

Write your own short scope note (in ACTIVE_MILESTONE.md under today's ticket, or on paper):

- Problem I want to solve:
- Who uses RAGOps and what do they receive:
- What I will build in four weeks:
- Example of a successful fix:
- Example of a blocked/held release:
- Not building yet:
- What I still do not understand:

If Codex recommends a real multi-agent system, vector database, dashboard and cloud deployment today, reject that expansion: the first month is a local deterministic reference with an independent evaluator and a bounded simulated repair.

**80–105 min — Review with Codex, then explain without it.**

~~~text
Here is my scope and reasoning: [paste YOUR note].
Critique it against the master statement and shared example.
Tell me if I confused the RAG app with RAGOps, temporal knowledge
with a software regression, or a staged repair with a live deployment.
No edits yet. Ask one scenario question and wait for my prediction.
~~~

When done, close the explanation and explain the project in 60 seconds. If you cannot explain it, ask a narrower question, then repeat your explanation in your own words. You don't need knowledge of every library today.

**105–120 min — Record the result.**

- Update PROGRESS.md: D01 only, status and actual evidence (your written scope; no tests expected today). Mark PARTIAL if you still don't understand a key boundary.
- Add five short lines to LEARNING_LOG.md yourself.
- Review the proposed ADR-001; accept only if you understand the choice, or leave PROPOSED with a question.
- If D01 is done, set the next action to D02 (workspace setup). Keep current scope until the next session. No application commit required today.

### Example scope note (format only, rewrite in your own words)

"RAGOps is a reliability tool for a RAG application. When a source policy changes, it records which revisions are valid, finds affected checks, identifies observable failures, stages a possible repair, and helps a human decide whether the exact candidate is safe. In this first month I will demonstrate that loop locally using synthetic data. I will not connect a live system, build a production UI, or claim complete product functionality."

## 4. How a CODING day looks later (mini-example for Day 4)

This is a teaching example, not an implementation command for today. Never run a command that assumes a file exists before you have created it.

- 15 min: learn what a function and test do. Try a tiny scratch function returning LOCAL PILOT and predict the assertion result.
- 15 min: update ACTIVE_MILESTONE.md with the D04 ticket. Ask Codex for a plan, no edits. Check that it proposes one small package entry point and smoke test.
- 15 min: approve only the test. Inspect expected status, run it and confirm intended failure (not merely an import error; agree on a minimal stub if needed).
- 25 min: approve the implementation. Ask why each important function/file is needed.
- 25 min: independently run the actual command and tests in the repo, after setup has been completed:

~~~powershell
.\.venv\Scripts\python.exe -m ragops
.\.venv\Scripts\python.exe -m pytest -q
git status --short
git diff
~~~

Open any new untracked files too; ordinary git diff does not show their contents. If tests fail, investigate one reason at a time. A passing status test is not proof of a live release.

- 15 min: run one owner check, explain the path from CLI to returned value, note real output in PROGRESS.md, fill LEARNING_LOG.md, review and commit only verified files after you learn Git. No auto-commit or push.

Use the same three prompts on most coding days:

~~~text
PLAN ONLY: Read AGENTS.md, today's active ticket, relevant week plan
and master rows. Inspect the current code. Explain the smallest
implementation, files, input/output, negative test, and risks. No edits.
~~~

~~~text
I approve this plan only. Write the focused test first when practical,
run it and show its result. Wait for me to review. Don't implement yet.
~~~

~~~text
I approve the reviewed test/plan. Implement the minimum behavior.
Run the focused and full available suite. Show actual commands/results,
files and why they changed. Give me one exercise and two teach-back
questions, no answers yet. Do not commit, push or expand scope.
~~~

For doc/learning days, there is no test-first code requirement. Write and independently check the planned deliverable instead.

## 5. Your stopping rule

If you get stuck for 15 minutes, write the exact command/problem and your best guess. Ask for a small explanation. If another 15 minutes pass, shrink the ticket or document the blocker. Save the final 25 minutes for review, evidence and your learning log. Do not let Codex finish all remaining tickets unattended. At each weekly gate, fix missing essentials before starting dependent features.

Now open **Week 1, Day 1**. You are ready to start.

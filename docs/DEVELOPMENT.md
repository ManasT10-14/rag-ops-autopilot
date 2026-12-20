# Development on laptop and phone

Use `main` for reviewed milestones and `ragops-dev` for the current development checkpoint. GitHub carries the code and project context between devices. Codespaces provides the editor and terminal on your phone. A Codex Cloud task has its own hosted checkout and can continue a mentoring conversation with follow-up turns. Both services run while the laptop is off. Use one environment at a time to change the active branch.

## Shared setup and checks

Run commands from the repository root. `.python-version` pins Python 3.15.3, the version already used on the laptop. `pyproject.toml` declares the existing pytest dependency and `uv.lock` pins its resolution. `uv` can obtain Python when the pinned version is missing. The existing Windows `uv` 0.11.16 can use the lock. Hosted setup uses `uv` 0.13.15 for its newer Python download catalog.

```sh
uv sync --locked
uv run --locked python --version
uv run --locked python -m pytest --version
```

On Windows, run these in the VS Code PowerShell terminal. For any new laptop without `uv`, install it with `winget install --id astral-sh.uv -e` and open a fresh terminal. Leave the working laptop `.venv` in place. For VS Code, select `.venv/Scripts/python.exe` on Windows or `.venv/bin/python` on Linux using **Python: Select Interpreter**.

| Operation | Command or current state |
| --- | --- |
| Application | `uv run --locked python -m ragops` for the [D04](plans/WEEK_01.md#d04--day-4-first-tiny-program-and-test-11-dec-2026) status CLI. |
| Unit tests | Linux `uv run --locked python -m pytest -q`. Windows `./.venv/Scripts/python.exe -m pytest -q` after sync. Add the actual path for a focused check. The D04 smoke test is available. Pytest exit `5` means zero tests collected. |
| Integration tests and evaluations | Pending. Run only the commands documented by the tickets that add them, and report `NOT_RUN` until they exist. |
| Fixtures and databases | [Shared NovaCart example](plans/SHARED_EXAMPLE.md) is human-readable fixture data. The app has no data initialization, database, vector store or service yet. As tickets add them, generate state from tracked synthetic inputs and documented commands. Use temporary test files and `artifacts/local/` for generated local state. |

The GitHub Actions job verifies locked setup and runs `pytest` when the planned `tests/` directory exists. A successful setup shows that Python and pytest work. Milestone acceptance still requires application evidence and owner sign-off.

## One reusable Codespace

1. After the development checkpoint is on GitHub, open the [Codespaces creation form](https://github.com/codespaces/new?repo=1495116433). Choose `ragops-dev`, `.devcontainer/devcontainer.json` if prompted, and the smallest available machine. Review the payer and available quota before creating it. [Creating a Codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository)
2. Wait for creation to finish. In the terminal run the three shared setup checks above and `git status --short --branch` plus `git rev-parse --short HEAD`. The dev container uses Ubuntu 24.04, installs `uv` and the locked Python environment, and sets VS Code's Python interpreter. The pilot needs no forwarded ports or background services.
3. Return to the same Codespace via [Your codespaces](https://github.com/codespaces). Stop it after your handoff with **Codespaces: Stop Current Codespace**. Stopping pauses compute usage. The saved Codespace still uses storage. Rebuild only when the dev container configuration changes. [Codespaces commands](https://docs.github.com/en/codespaces/reference/using-the-visual-studio-code-command-palette-in-codespaces) · [Usage and billing](https://docs.github.com/en/codespaces/troubleshooting/troubleshooting-included-usage)

## Reusable Codex Cloud environment

1. In ChatGPT on the web or the Codex desktop app, start a task and choose **Work in > Cloud > Select environment > Create environment**. You can also use **Settings > Codex Cloud > Environments > Create environment**. Connect GitHub if prompted and select `ManasT10-14/rag-ops-autopilot`. Name the environment `RAGOps Autopilot` and keep access private. [Codex Cloud environment setup](https://learn.chatgpt.com/docs/environments/cloud-environments#create-and-publish-an-environment)
2. Select **Get started**. In the setup conversation, ask Codex to use the published `ragops-dev` checkpoint, install `uv` 0.13.15 with the official Linux installer if needed, and run the shared setup checks. Ask it to save the install procedure and verify the Git SHA, Python and pytest versions. If the environment supports editing the **Install script**, use the following in the selected repository, or have Codex record these commands there:

   ```bash
   set -euo pipefail
   curl -fsSL https://astral.sh/uv/0.13.15/install.sh | sh
   export PATH="$HOME/.local/bin:$PATH"
   uv sync --locked
   uv run --no-sync python --version
   uv run --no-sync python -m pytest --version
   ```

3. Allow package manager domains for dependency installation. If restricted setup needs additional hosts, allow `astral.sh`, `releases.astral.sh`, `github.com`, and `release-assets.githubusercontent.com` for the installer, managed Python and repository fetch. PyPI uses `pypi.org` and `files.pythonhosted.org`. Add no application secrets, service startup or environment variables for the current pilot. If `uv` is missing from a task shell's PATH, run `export PATH="$HOME/.local/bin:$PATH"`. [Cloud network settings](https://learn.chatgpt.com/docs/environments/cloud-environments#configure-internet-access)
4. Review the setup report, save and **Publish**. On your phone open **Codex**, select the published environment, and say **“Resume RAGOps development.”** Ask for the branch, SHA, current ticket, next action and outstanding owner review. Choose `ragops-dev` if the UI offers a branch selector. Otherwise ask Codex to fetch and check it out using the procedure below. Continue the Cloud conversation for mentoring and test review. Use the Codespaces terminal for your own edits and hands-on checks. [Cloud tasks and saved state](https://learn.chatgpt.com/docs/environments/cloud-environments#reuse-and-update-saved-state)

## Synchronize and hand off

### Existing checkouts after the branch rename

The shared development branch is now `ragops-dev`. Continue using the same repository, Codespace and Codex Cloud environment. New Cloud tasks and Codespaces should select `ragops-dev` as their source branch.

If an existing laptop, Codespace or Cloud checkout is still on the former shared development branch, inspect it before migrating:

```sh
git status --short --branch
git branch -vv
git config --get-all remote.origin.fetch
```

Keep dirty or unpublished work intact. If the fetch configuration tracks all branches, leave it as it is. If it tracks only the retired development branch, update that single-branch selection with `git remote set-branches origin ragops-dev`. For other custom fetch mappings, review them with Manas before changing them. Then run:

```sh
git fetch origin
git rev-list --left-right --count HEAD...origin/ragops-dev
```

When the checkout is clean, the first count is `0` (all local commits are already in the published history), the current branch is the former shared development branch, and `ragops-dev` does not already exist locally, migrate it with:

```sh
git branch -m ragops-dev
git branch --set-upstream-to=origin/ragops-dev ragops-dev
git merge --ff-only origin/ragops-dev
git fetch --prune origin
git rev-parse HEAD
git ls-remote --exit-code origin refs/heads/ragops-dev
```

The two full SHAs must match. If `ragops-dev` already exists locally, check both branches before switching through the normal start procedure. If the checkout is dirty or has unpublished or divergent commits, preserve the work and review the exact state with Manas. A separate Cloud task branch or detached checkout keeps its own history and uses the normal start or handoff procedure. No environment rebuild is needed solely for the branch name change.

### Start or resume

1. Inspect the local checkout with `git status --short --branch`, `git branch -vv` and `git rev-parse --short HEAD`. Check that `origin` points to `ManasT10-14/rag-ops-autopilot`. Preserve dirty or unpublished work before switching or merging. If needed, ask Manas which work to keep and publish.
2. If resuming a checkout of the former development branch, follow the [migration above](#existing-checkouts-after-the-branch-rename) first. Run `git fetch origin`. If a checkout fetches only another live branch and lacks `origin/ragops-dev`, add the shared branch with `git remote set-branches --add origin ragops-dev` and fetch again. On a clean checkout, use `git switch ragops-dev` if the local branch exists. Otherwise use `git switch --track origin/ragops-dev` after its first publish. Compare `git rev-list --left-right --count HEAD...origin/ragops-dev`. If the local branch is only behind, run `git merge --ff-only origin/ragops-dev`. `0 0` means both tips already match. If the local branch is ahead or diverged, inspect its commits and inform Manas before publishing or reconciling them.
3. Use `uv sync --locked` on a new checkout or when setup is missing or dependency files change. Read [AGENTS.md](../AGENTS.md), [ACTIVE_MILESTONE.md](ACTIVE_MILESTONE.md), and the latest [checkpoint](PROGRESS.md#latest-development-checkpoint). Follow links for the active day's ticket, decisions and ownership work. Report the exact branch, commit, next action, and pending approval before making edits.

### Before leaving a device

1. Inspect `git status --short`, `git diff` and `git diff --cached`, including any unpublished commits or new files. Run the checks available for the ticket. In [PROGRESS.md](PROGRESS.md#latest-development-checkpoint), record the exact next action and actual evidence. Update the learning log only with Manas's own input. Follow the existing sign-off procedure for any ticket status change.
2. Review the proposed file list and diff with Manas. After authorization, stage only the reviewed files, make a checkpoint commit and push with `git push -u origin ragops-dev`. An incomplete checkpoint may live on the development branch. Keep `main` for completed, reviewed work. If Git rejects the push, fetch, compare the histories and resolve ambiguous conflicts with Manas.
3. Compare `git rev-parse HEAD` with `git ls-remote --exit-code origin refs/heads/ragops-dev`. The full SHAs must match. Report the branch, published SHA, test status and next action. The branch tip containing the handoff identifies that checkpoint on GitHub.

If Cloud creates a separate branch, review its diff and test results and target its PR at `ragops-dev`, with Manas's approval. Once the reviewed changes are integrated, fetch and confirm the development tip before resuming elsewhere. If Cloud cannot publish the changes, bring the reviewed changes across in Codespaces, run the checks and have Manas authorize a checkpoint there. A Cloud task's own saved files are useful for follow-ups. GitHub is what Codespaces and the laptop can fetch.

### Session commands

| Say to Codex | What happens |
| --- | --- |
| **Resume RAGOps development.** | Follow the start procedure and resume the exact outstanding learning or development activity. Apply the plan, test-first and implementation approval gates in `AGENTS.md`. |
| **Sign off the day.** (or a clear equivalent) | Follow [the day sign-off procedure in AGENTS.md](../AGENTS.md#sign-off-the-day). Verify the current ticket and Manas's review, record the actual sign-off when eligible, make its scoped commit, and publish it to `origin/ragops-dev`. This command authorizes both the commit and the safe push. Verify the published SHA and report the commit and test results. |
| **Prepare a development handoff.** | Follow the leaving procedure. Prepare notes and verification, request authorization when needed, and report the confirmed GitHub checkpoint after publishing. |
| **Switch back to local development.** | Use the published Cloud/Codespaces checkpoint on the laptop. Check local work, fetch and fast-forward, refresh the environment if needed, and report the branch, SHA and next action. If speaking from the phone, prepare the handoff and use the same instruction in Local Codex to resume. |
| **End today's RAGOps session.** | Run available checks, review the result and pending teach-back with Manas, record actual progress, and prepare an authorized handoff. A session ending leaves an unfinished ticket in its actual state. |

## Secrets and local state

The current pilot uses synthetic data and needs zero credentials beyond signing in to GitHub or ChatGPT. When an approved future ticket needs configuration, list required names with safe placeholders in `.env.example`. On Windows keep personal values in an ignored `.env` or the approved local secret store. In Codespaces use [GitHub Codespaces secrets](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces) scoped to this repo. In Codex Cloud use the [environment secret controls](https://learn.chatgpt.com/docs/environments/cloud-environments#configure-environment-variables-and-network-secrets) for the specific access needed. Never put values in Git, prompts, or handoff notes. Recreate `.venv`, databases, and generated indexes from the repo and ticket instructions as they become available.

## Pre-trip check

- Verify Windows setup and review the current ticket and actual test status.
- Compare the authorized checkpoint SHA with GitHub and keep it available on the phone.
- Open the same Codespace on the phone, check the SHA and Python/pytest versions, and verify you can edit and use the terminal.
- In a fresh Cloud task, say **“Resume RAGOps development”** and verify Codex identifies the same branch, SHA, active ticket, next action and owner approval.
- Confirm the laptop can fetch and resume a reviewed checkpoint you publish from the phone. Then stop the Codespace when idle.

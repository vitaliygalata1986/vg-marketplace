---
name: commit
description: Create local Git commits for explicitly authorized changes. Use when asked to commit and follow the repository's staging, verification, and commit message conventions.
---

# Create a Git Commit

1. Inspect applicable instructions, recent commit subjects, `git status --short`, and the staged and unstaged diffs. Identify the exact changes the user authorized. Preserve unrelated staged and unstaged changes.
2. Group requested changes into logical commits when the task calls for multiple commits. Stage intended paths or hunks only and inspect the exact staged diff before committing. If existing staged work would be included by accident, use a staging approach that preserves it or surface the conflict.
3. Follow the project's commit convention. If it has none, use a concise imperative subject with an appropriate Conventional Commits prefix such as `feat`, `fix` or `docs`. Add a body when it explains a consequential decision.
4. Run applicable existing checks and `git diff --cached --check`. Review staged configuration and generated artifacts for unintended data before committing. Respect project hooks. If a required check fails, report the blocker and preserve the work.
5. Commit, verify the resulting SHA and status, and report each local commit. A push requires its own authorization.

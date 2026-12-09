---
name: code-review
description: Review a commit, branch, pull request, or working changes for concrete defects and regressions in a web project. Use when asked for prioritized findings and verification of a specific diff.
---

# Code Review

## Resolve the review scope

Read the applicable project instructions, README, manifests, lockfiles and CI checks. Identify the actual stack and packages affected by the change.

- For a commit, resolve its SHA and compare with its parent, using the first parent for merges and the empty tree for a root commit.
- For a branch or pull request, identify the base and head SHAs and compare the merge base with the head. Read PR metadata through an available authorized integration when helpful.
- For working changes, compare the final files on disk with HEAD and include nonignored untracked files. In a new repository compare with the empty tree. Use the index only if the user requests a staged review.
- For an unspecified scope, prefer working changes. Otherwise use the current branch against its known integration base or review the latest commit if no branch diff is available. State the choice.

Read the changed hunks, both sides of renamed or deleted paths, and their callers. Distinguish defects introduced by the change from preexisting observations.

## Verify applicable behavior

Use the repository's existing lint, type, build or test commands where relevant. Check their scripts and prerequisites before execution. Run executable project tooling in a trusted or authorized isolated checkout of the reviewed snapshot. Record unavailable checks and keep reviewing source.

For a quick local whitespace and redacted credential heuristic scan, use [scripts/static_checks.py](scripts/static_checks.py) with Python 3.9+ and Git in a trusted or authorized isolated checkout. Run the copy from this skill's directory by absolute path. Select one mode:

- `python3 <script-path> --repo <checkout> --worktree`
- `python3 <script-path> --repo <checkout> --commit <ref>`
- `python3 <script-path> --repo <checkout> --base <base-ref> --head <head-ref>`

The helper reads the selected changes using Git. It returns 0 for a clean scan, 1 for findings and 2 for an incomplete check. Its secret scan covers recognizable patterns in added text and sensitive filenames. Use the project's dedicated tooling if the review calls for deeper security coverage.

Apply relevant sections of the [review checklist](references/review-checklist.md). Follow changed behavior across API, UI and persistence boundaries when they exist.

## Report findings

Lead with actionable findings, highest severity first. Use P0 for demonstrated catastrophic impact, P1 for severe security, integrity or critical-flow failures, P2 for material localized regressions and P3 for smaller concrete issues. Each finding needs an affected file and line, triggering condition, user or system consequence, evidence and a focused correction. Redact credentials and private data.

Include the reviewed scope and the status of checks actually attempted. Distinguish source inspection, automated test results and observed runtime behavior. If no actionable findings remain, say so and report any material verification gaps. Apply fixes or post review comments only if authorized.

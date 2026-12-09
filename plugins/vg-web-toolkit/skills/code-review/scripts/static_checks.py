#!/usr/bin/env python3
"""Check the selected Git diff for whitespace errors and possible secrets."""

import argparse
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


class ScopeError(Exception):
    """The requested review scope is unavailable."""


def git(root, *args, allowed=(0,)):
    """Capture Git output so diagnostics cannot leak patch contents."""
    result = subprocess.run(
        ["git", "--no-optional-locks", "--literal-pathspecs", "-C", str(root), *args],
        input=b"",
        capture_output=True,
        timeout=60,
        check=False,
    )
    if result.returncode not in allowed:
        raise ScopeError(f"Git {args[0]} failed with exit {result.returncode}. Check the repository and refs.")
    return result


def resolve(root, ref):
    return git(root, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").stdout.decode().strip()


def names(raw):
    return [os.fsdecode(value) for value in raw.split(b"\0") if value]


def diff_scope(root, args):
    if args.worktree:
        exists = git(root, "rev-parse", "--verify", "--quiet", "HEAD", allowed=(0, 1))
        base = exists.stdout.decode().strip() if exists.returncode == 0 else empty_tree(root)
        return [base], names(git(root, "ls-files", "--others", "--exclude-standard", "-z").stdout)

    head = resolve(root, args.commit or args.head)
    if args.commit:
        parents = git(root, "rev-list", "--parents", "-n", "1", head).stdout.decode().split()
        base = parents[1] if len(parents) > 1 else empty_tree(root)
    else:
        base = git(root, "merge-base", resolve(root, args.base), head).stdout.decode().strip()
    return [base, head], []


def empty_tree(root):
    return git(root, "hash-object", "-t", "tree", "--stdin").stdout.decode().strip()


PRIVATE_KEY = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----")
TOKEN = re.compile(r"\b(?:AKIA[0-9A-Z]{16}|ASIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,})\b")
ASSIGNMENT = re.compile(r"(?i)[\"']?\b(?:password|passwd|api[_-]?key|client[_-]?secret|jwt[_-]?secret|access[_-]?token|refresh[_-]?token|database_url)[\"']?\s*[:=]\s*[\"']([^\"'\r\n]{12,})[\"']")
ENV_SECRET = re.compile(r"(?i)^\s*(?:export\s+)?(?:JWT_SECRET|API_KEY|CLIENT_SECRET|DATABASE_URL|PASSWORD)\s*=\s*([^\s\"']{12,})\s*$")
CREDENTIAL_URL = re.compile(r"://[^/\s:@]+:([^@\s/]+)@")


def placeholder(value):
    """Recognize explicit placeholders, not entire example/test directories."""
    lower = value.lower()
    return (
        lower.startswith(("test-", "test_", "dummy-", "dummy_", "example-", "example_", "replace-", "replace_", "your-", "your_", "${", "<"))
        or lower in {"correct horse battery staple", "change-me", "changeme", "test_only_password"}
    )


def secret_kinds(line):
    """Return heuristic rule names only; never return captured values."""
    kinds = []
    if PRIVATE_KEY.search(line):
        kinds.append("private-key marker")
    if TOKEN.search(line):
        kinds.append("provider-token pattern")
    if any(not placeholder(m.group(1)) for pattern in (ASSIGNMENT, ENV_SECRET, CREDENTIAL_URL) for m in pattern.finditer(line)):
        kinds.append("possible hard-coded credential")
    return kinds


def added_lines(patch):
    """Yield new-side line numbers and text from a zero-context Git patch."""
    number = None
    for line in patch.decode("utf-8", errors="replace").splitlines():
        match = re.match(r"^@@ .*\+(\d+)(?:,\d+)? @@", line)
        if match:
            number = int(match.group(1))
        elif line.startswith("diff --git "):
            number = None
        elif number is not None and line.startswith("+"):
            yield number, line[1:]
            number += 1
        elif number is not None and line.startswith(" "):
            number += 1



DIFF_OPTIONS = ("--no-ext-diff", "--no-textconv", "--no-color", "--no-renames")


def untracked_lines(path):
    """Read source or the link target text, without opening a symlink target."""
    mode = path.lstat().st_mode
    if stat.S_ISLNK(mode):
        raw = os.fsencode(os.readlink(path))
    elif stat.S_ISREG(mode):
        raw = path.read_bytes()
    else:
        return []
    return [] if b"\0" in raw else enumerate(raw.decode("utf-8", errors="replace").splitlines(), 1)


def inspect(root, revisions, untracked):
    tracked = git(
        root, "diff", *DIFF_OPTIONS, "--name-only", "--diff-filter=AMT", "-z", *revisions, "--"
    )
    secrets = []
    whitespace = []
    untracked = set(untracked)
    for path in sorted(set(names(tracked.stdout)) | untracked):
        filename = Path(path).name
        env_file = filename == ".env" or filename.startswith(".env.") and filename != ".env.example"
        if env_file or filename.endswith((".p12", ".pfx", ".key", ".pem")):
            secrets.append(f"{path!r}: sensitive filename")
        if path in untracked:
            lines = untracked_lines(root / path)
        else:
            patch = git(root, "diff", *DIFF_OPTIONS, "--unified=0", *revisions, "--", path)
            lines = added_lines(patch.stdout)
        for number, line in lines:
            for kind in secret_kinds(line):
                secrets.append(f"{path!r}:{number}: {kind} [value redacted]")
            if path in untracked and (line.endswith((" ", "\t")) or re.match(r"^(?:<{7}|={7}|>{7})(?: |$)", line)):
                whitespace.append(f"{path!r}:{number}: trailing whitespace or conflict marker")

    result = git(root, "diff", *DIFF_OPTIONS, "--check", *revisions, "--", allowed=(0, 2))
    if result.returncode:
        count = sum(line.startswith(b"+") for line in result.stdout.splitlines())
        whitespace.insert(0, f"Tracked diff has whitespace errors or conflict markers ({count} source lines withheld).")
    return whitespace, secrets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="target checkout (default: working directory)")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--commit", help="single commit, using its first parent for merge commits")
    mode.add_argument("--base", help="branch or PR base; compare from the merge base")
    mode.add_argument("--worktree", action="store_true", help="working files compared with HEAD, including untracked files")
    parser.add_argument("--head", help="head ref for --base (default: HEAD)")
    args = parser.parse_args()
    if args.head and not args.base:
        parser.error("--head is only valid with --base")
    args.head = args.head or "HEAD"
    try:
        root_path = git(args.repo, "rev-parse", "--show-toplevel").stdout.rstrip(b"\r\n")
        root = Path(os.fsdecode(root_path))
        revisions, untracked = diff_scope(root, args)
        whitespace, secrets = inspect(root, revisions, untracked)
    except ScopeError as error:
        print(f"[BLOCKED] {error}")
        return 2
    except (OSError, subprocess.TimeoutExpired) as error:
        print(f"[BLOCKED] {type(error).__name__}")
        return 2

    target = revisions[1] if len(revisions) == 2 else "working tree"
    print(f"Scope: {revisions[0]} -> {target}")
    for label, findings in (("diff whitespace", whitespace), ("secret heuristics", secrets)):
        print(f"[{'FAIL' if findings else 'PASS'}] {label}")
        for finding in findings:
            print(f"  {finding}")
    return 1 if whitespace or secrets else 0


if __name__ == "__main__":
    sys.exit(main())

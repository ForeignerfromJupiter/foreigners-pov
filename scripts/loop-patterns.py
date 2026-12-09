#!/usr/bin/env python3
"""Foreigner's POV: edit-time pattern checks (PostToolUse on Edit, Write, MultiEdit).

Reads .foreigners-pov/patterns.md in the project (the main checkout's, when the edit is in a worktree).
Each line (fields split by " | " with spaces, so a regex may use | inside): `- <name> | paths: <glob>[,<glob>] | match: <regex> | fix: <one line> | Evidence: <where seen>`
A line fires when the edited file matches a glob and the text just written (not the whole file, so old code
doesn't block new work) matches the regex. It then prints the name, the line and the fix on stderr and exits 2,
so the agent sees it and fixes it at once. No patterns file, or nothing matched: prints nothing, exits 0.
Patterns come from findings that reviewers or CI raised on two pull requests (learn.md section 3).
"""
import fnmatch
import json
import os
import re
import subprocess
import sys


def path_matches(path, rel, glob):
    """A glob without a slash matches the file name anywhere; one with a slash matches the path from the
    repository root (in a worktree, that worktree's root). `**/` also matches no folder at all."""
    rel = rel.replace(os.sep, "/").lstrip("./") if not rel.startswith("../") else rel
    if "/" not in glob:
        return fnmatch.fnmatch(os.path.basename(path), glob)
    glob = glob.lstrip("/")
    variants = {glob, glob.replace("**/", ""), glob.replace("/**/", "/")}
    return any(fnmatch.fnmatch(rel, g) for g in variants)


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return 0
    tin = data.get("tool_input") or {}
    path = tin.get("file_path") or tin.get("notebook_path") or ""
    if not path or "/.foreigners-pov/" in path:
        return 0
    new = [tin.get("new_string") or "", tin.get("content") or ""]
    new += [e.get("new_string") or "" for e in tin.get("edits") or [] if isinstance(e, dict)]
    text = "\n".join(t for t in new if t)
    if not text:
        return 0
    folder = os.path.dirname(path) or "."
    while folder and not os.path.isdir(folder) and os.path.dirname(folder) != folder:
        folder = os.path.dirname(folder)
    try:
        top = subprocess.run(["git", "-C", folder, "worktree", "list", "--porcelain"], capture_output=True,
                             text=True, timeout=5).stdout.split("\n", 1)[0].replace("worktree ", "").strip()
    except Exception:
        top = ""
    roots = [r for r in (top, data.get("cwd") or "", os.environ.get("CLAUDE_PROJECT_DIR", "")) if r]
    spec = next((os.path.join(r, ".foreigners-pov", "patterns.md") for r in roots
                 if os.path.exists(os.path.join(r, ".foreigners-pov", "patterns.md"))), None)
    if not spec:
        return 0
    try:
        here = subprocess.run(["git", "-C", folder, "rev-parse", "--show-toplevel"], capture_output=True,
                              text=True, timeout=5).stdout.strip()
    except Exception:
        here = ""
    rel = os.path.relpath(path, here) if here and os.path.isabs(path) else path
    hits = []
    for line in open(spec, encoding="utf-8"):
        parts = [p.strip() for p in re.split(r"\s\|\s", line.strip().lstrip("-"))]
        fields = {p.split(":", 1)[0].strip().lower(): p.split(":", 1)[1].strip() for p in parts[1:] if ":" in p}
        if not parts or "paths" not in fields or "match" not in fields:
            continue
        globs = [g.strip() for g in fields["paths"].split(",") if g.strip()]
        if not any(path_matches(path, rel, g) for g in globs):
            continue
        try:
            rx = re.compile(fields["match"], re.M)
        except re.error:
            continue
        for n, l in enumerate(text.splitlines(), 1):
            if rx.search(l):
                hits.append(f"{parts[0]}: \"{l.strip()[:100]}\" in {os.path.basename(path)}. Fix: {fields.get('fix', 'see patterns.md')}")
                break
    if hits:
        print("Pattern check (from findings seen on two pull requests):\n" + "\n".join(hits), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

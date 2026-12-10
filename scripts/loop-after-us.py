#!/usr/bin/env python3
"""Foreigner's POV: what the person changed after Akatsuki handed work over, and what they are working on now.

  loop-after-us.py <project> [--all]

Reads `Handed: <branch> <sha>` lines in `.foreigners-pov/cycles/*.md` (pick.md writes one for each variant the person
picks). For each handoff not reported before (or every one with --all):
  - commits made on the branch after the handoff, with their files;
  - when the branch reached the default branch (merged, or squashed through a pull request that gh can see), how the
    merged version of each file Akatsuki touched differs from what Akatsuki handed over.
Each difference is a lesson for the role that owned the file (the sensei maps files to roles from the team notes).
Then, read-only, what the person is working on now: branches with commits in the last 7 days that Akatsuki didn't
hand over, so new missions avoid colliding with them and can build next to them.
Prints NOTHING when there is nothing new. Stdlib and git only; gh is optional.
"""
import glob
import json
import os
import re
import subprocess
import sys

HANDED = re.compile(r"^Handed:\s*(?P<branch>\S+)\s+(?P<sha>[0-9a-f]{7,40})", re.M)


def git(repo, *args):
    p = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, timeout=30)
    return p.stdout.strip() if p.returncode == 0 else None


def default_branch(repo):
    ref = git(repo, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    if ref:
        return ref
    for b in ("main", "master", "trunk"):
        if git(repo, "rev-parse", "--verify", "-q", b):
            return b
    return None


def fork_point(repo, sha, base):
    """Where the handed branch left the default branch: the newest first-parent commit of the default branch that is
    an ancestor of the handed commit. Works before and after the merge (merge-base alone returns the handed commit
    once it has been merged)."""
    if not base:
        return None
    for c in (git(repo, "rev-list", "--first-parent", "--max-count=2000", base) or "").split():
        if subprocess.run(["git", "-C", repo, "merge-base", "--is-ancestor", c, sha]).returncode == 0:
            return c
    return None


def merged_commit(repo, branch, tip, base):
    """The commit on the default branch that carries the branch's work, or None."""
    if tip and base and subprocess.run(["git", "-C", repo, "merge-base", "--is-ancestor", tip, base]).returncode == 0:
        return git(repo, "rev-parse", base)
    try:
        p = subprocess.run(["gh", "pr", "list", "--head", branch, "--state", "merged", "--json", "mergeCommit", "--limit", "1"],
                           cwd=repo, capture_output=True, text=True, timeout=20)
        data = json.loads(p.stdout or "[]") if p.returncode == 0 else []
        oid = (data[0].get("mergeCommit") or {}).get("oid") if data else None
        return oid if oid and git(repo, "cat-file", "-e", oid) is not None else None
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def main(argv):
    if len(argv) < 2:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    repo = os.path.abspath(argv[1])
    brain = os.path.join(repo, ".foreigners-pov")
    seen_path = os.path.join(brain, "after-us.done")
    seen = set() if "--all" in argv or not os.path.exists(seen_path) else set(open(seen_path).read().split())
    base = default_branch(repo)
    out, newly, handed_branches = [], [], set()
    for cyc in sorted(glob.glob(os.path.join(brain, "cycles", "*.md"))):
        for m in HANDED.finditer(open(cyc, encoding="utf-8").read()):
            branch, sha = m["branch"], m["sha"]
            handed_branches.add(branch)
            key = f"{branch}@{sha}"
            if key in seen or git(repo, "cat-file", "-e", sha) is None:
                continue
            tip = git(repo, "rev-parse", "--verify", "-q", branch)
            fork = fork_point(repo, sha, base)
            loop_files = [f for f in (git(repo, "diff", "--name-only", f"{fork}..{sha}") or "").split("\n") if f] if fork else []
            lines = []
            if tip and tip != sha and subprocess.run(["git", "-C", repo, "merge-base", "--is-ancestor", sha, tip]).returncode == 0:
                for c in (git(repo, "log", "--format=%h %an: %s", f"{sha}..{tip}") or "").split("\n"):
                    if c:
                        files = git(repo, "show", "--name-only", "--format=", c.split()[0]) or ""
                        lines.append(f"  - commit after handoff: {c} [{', '.join(files.split())[:160]}]")
            merged = merged_commit(repo, branch, tip, base)
            if merged and loop_files:
                stat = git(repo, "diff", "--stat=120", sha, merged, "--", *loop_files) or ""
                changed = [l.strip() for l in stat.split("\n") if "|" in l]
                if changed:
                    lines.append(f"  - merged ({merged[:7]}); files Akatsuki handed over that differ in what was merged:")
                    lines += [f"    {l}" for l in changed[:15]]
                else:
                    lines.append(f"  - merged ({merged[:7]}) as handed over: the person changed nothing in Akatsuki's files")
            elif not merged:
                lines.append("  - not merged yet" + ("" if tip else " (branch gone: closed or deleted without merging?)"))
                if tip:
                    continue  # report again once it merges
            out.append(f"{os.path.basename(cyc)[:-3]}: {branch} handed at {sha[:7]}")
            out += lines
            newly.append(key)
    # What the person is working on now (read-only).
    now = []
    refs = git(repo, "for-each-ref", "--sort=-committerdate", "--format=%(refname:short)|%(committerdate:relative)|%(committerdate:unix)|%(subject)", "refs/heads") or ""
    import time
    for r in refs.split("\n"):
        if not r:
            continue
        name, rel, unix, subj = (r.split("|", 3) + ["", "", "", ""])[:4]
        if name in handed_branches or name == base or not unix.isdigit() or time.time() - int(unix) > 7 * 86400:
            continue
        now.append(f"  - {name} ({rel}): {subj[:90]}")
    if now:
        out.append("The person's own branches with work in the last 7 days (avoid colliding; build next to them):")
        out += now[:8]
    if newly:
        os.makedirs(brain, exist_ok=True)
        with open(seen_path, "a") as fh:
            fh.write("\n".join(newly) + "\n")
    print("\n".join(out) if out else "NOTHING")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

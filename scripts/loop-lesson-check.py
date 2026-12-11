#!/usr/bin/env python3
"""Foreigner's POV loop: the quality gate for lessons and plugin changes before they leave a computer.

Usage:
  loop-lesson-check.py --staged <library dir>      check the lessons staged for commit in the library
  loop-lesson-check.py --install-hook <library dir>  make every commit in the library pass the check
  loop-lesson-check.py --pr <body file> <repo dir> <base ref>   check an improve pull request first

Prints PASS, or one FIX line per problem, and exits 1 when anything needs fixing.
Fix a problem by rewriting or dropping the entry, never by weakening it to pass, and never commit
with --no-verify. Reads only, except --install-hook, which writes the library's pre-commit hook.

Lessons (--staged) must be:
  - safe: no emails, links, file paths, commit ids, money, percentages, large raw numbers, code names,
    or any word listed in ~/.foreigners-pov/private-words.txt (one per line: product, company and
    colleague names; that file stays on the computer);
  - shaped: a miss says the situation, what Akatsuki did and what the person wanted; a rule carries
    its evidence ("Seen at <n> job", or the person's own rule) and when it applies; a craft, decision
    or handoff lesson carries its evidence count;
  - new: not a near copy of an entry already in that file (add a count to the old one instead);
  - one lesson each: at most about 700 characters (1200 for a case or miss written as a heading block).

Improve pull requests (--pr) must: name the miss, the cause, the change and the tests; add a test case
for the miss under evals/; show the branch beating the base on that case over at least 5 runs each;
and use a version no other open pull request uses.
"""
import json
import os
import re
import subprocess
import sys

STOP = set("""the a an and or of to in on for with from by at as is are was were be been it its this that
these those when then than into onto over under after before only not no every each one two
their there they them what which who how why also just more most less very same other such""".split())

LEAKS = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "an email address"),
    (re.compile(r"https?://|www\.", re.I), "a link"),
    (re.compile(r"(?<![\w/])(?:[\w.-]+/)+[\w.-]+\.(?:swift|kt|java|ts|tsx|js|jsx|py|rb|go|m|h|cs|php|vue|dart|json|ya?ml|gradle|xml|plist|sql)\b"), "a file path"),
    (re.compile(r"\b(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}\b"), "a commit id"),
    (re.compile(r"[$€£₹¥]\s?\d|\b\d[\d,.]*\s?(?:usd|eur|inr|dollars|rupees)\b", re.I), "money"),
    (re.compile(r"\b\d+(?:\.\d+)?\s?%"), "a percentage"),
    (re.compile(r"\b\d{1,3}(?:,\d{3})+\b|\b(?!(?:19|20)\d\d\b)\d{4,}\b"), "a large raw number"),
    (re.compile(r"\b[a-z]+[A-Z][A-Za-z0-9]*\b|\b\w+\(\)"), "a code name (describe the technique in words)"),
]
RESULT_KINDS = ("money", "a percentage", "a large raw number", "a code name (describe the technique in words)")
DATE = re.compile(r"\b(?:19|20)\d\d-\d\d(?:-\d\d)?\b")


def private_words():
    path = os.environ.get("FPOV_PRIVATE_WORDS") or os.path.expanduser("~/.foreigners-pov/private-words.txt")
    try:
        return [w.strip() for w in open(path, encoding="utf-8") if w.strip() and not w.startswith("#")]
    except OSError:
        return []


def words(text):
    return {w for w in re.findall(r"[a-z]{4,}", text.lower()) if w not in STOP}


def similar(a, b):
    wa, wb = words(a), words(b)
    if len(wa) < 6 or len(wb) < 6:
        return 0.0
    # Share of the smaller entry's words found in the other: a short restatement of a long entry counts.
    return len(wa & wb) / min(len(wa), len(wb))


def git(repo, *args, missing_ok=False):
    try:
        r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    except OSError as e:
        r = subprocess.CompletedProcess(args, 1, "", str(e))
    # A file new in this commit (or a library with no commits yet) has no earlier version: read it as empty.
    missing = ("exists on disk, but not in", "does not exist in", "invalid object name", "bad revision")
    if r.returncode != 0 and missing_ok and any(m in r.stderr for m in missing):
        return ""
    if r.returncode != 0:
        # Fail closed: an empty file list from a failed git call would otherwise read as "nothing wrong".
        err = (r.stderr.strip().splitlines() or ["no output"])[-1]
        sys.exit(f"FIX could not run git ({err}): nothing was checked, so nothing passed. Run the gate where git works.")
    return r.stdout


def entries_from_added(lines, cases):
    """Group added lines into entries: each bullet or table row is one. In decisions.md and misses.md
    (cases=True) a '## ' heading starts a block whose lines form one entry; elsewhere a heading is only
    a section title."""
    out, block = [], None
    for line in lines:
        s = line.strip()
        if not s or re.fullmatch(r"\|[\s|:-]+\|", s) or s.startswith("# ") or (s.startswith("## ") and not cases):
            block = None
            continue
        if s.startswith("## "):
            block = [s]
            out.append(block)
        elif s.startswith(("- ", "|")) and block is None:
            out.append([s])
        elif block is not None:
            block.append(s)
        else:
            out.append([s])
    return [" ".join(e) for e in out]


def shape_problems(name, text):
    low = text.lower()
    has_count = re.search(r"seen at \d+ jobs?|seen \d+ times|helped: ?\d", low)
    if name == "misses.md":
        # A line added inside an existing miss (a "Fixed in" note, a follow-up) is checked for safety only.
        if not (low.startswith("- situation:") or text.startswith("## ")):
            return []
        # `low` is lowercased, so every key is too; entries written before the rename say "The loop did:".
        need = [k for k in ("situation:", "the person wanted:") if k not in low]
        if "akatsuki did:" not in low and "the loop did:" not in low:
            need.insert(1, "Akatsuki did:")
        return [f"a miss needs {', '.join(need)}"] if need else []
    if name == "rules.md":
        probs = []
        persons = "person's rule" in low or "the person said" in low
        if not (has_count or persons):
            probs.append("a rule needs its evidence: 'Seen at <n> job(s)' or the person's own rule")
        if not persons and "applies when" not in low:
            probs.append("a rule needs 'Applies when: <condition>' so it doesn't misfire elsewhere")
        return probs
    if name in ("craft-code.md", "craft-design.md", "craft-marketing.md", "handoffs.md", "decisions.md") or name.startswith("roles/"):
        if text.startswith("## "):
            return [] if (("lesson:" in low or "cause:" in low) and has_count) else ["a decision case needs 'Lesson: ...' and 'Seen at <n> job'"]
        return [] if has_count else ["add the evidence count: 'Seen at <n> job. Helped: <n> Hurt: <n>'"]
    return []


def check_staged(lib):
    names = [n for n in git(lib, "diff", "--cached", "--name-only", "--diff-filter=AM").split() if n.endswith(".md")]
    deny = private_words()
    problems = []
    for name in names:
        if name.startswith(("runs/", "proposals/")) or name == "scoreboard.md":
            shape = False
        else:
            shape = True
        diff = git(lib, "diff", "--cached", "-U0", "--", name)
        added = [l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
        # An edited entry shows as removed and added; compare only with entries the change keeps.
        removed = {l[1:].strip() for l in diff.splitlines() if l.startswith("-") and not l.startswith("---")}
        old = git(lib, "show", f"HEAD:{name}", missing_ok=True).splitlines()
        old_entries = [l for l in old if l.strip() and l.strip() not in removed]
        for entry in entries_from_added(added, name in ("decisions.md", "misses.md")):
            label = f"{name}: \"{entry[:60]}\""
            scan = DATE.sub("", entry)
            for rx, what in LEAKS:
                # Run reports and the scoreboard carry results: costs, rates, run counts and platform names are their point.
                if not shape and what in RESULT_KINDS:
                    continue
                m = rx.search(scan)
                if m:
                    problems.append(f"FIX {label}: {what} ('{m.group(0)}'); generalize it")
            for w in deny:
                if re.search(rf"\b{re.escape(w)}\b", entry, re.I):
                    problems.append(f"FIX {label}: a private word from private-words.txt; use the role or the kind")
            if not shape:
                continue
            for p in shape_problems(name, entry):
                problems.append(f"FIX {label}: {p}")
            limit = 1200 if entry.startswith("## ") else 700
            if len(entry) > limit:
                problems.append(f"FIX {label}: too long ({len(entry)} characters, most {limit}); one lesson per entry, split or cut")
            for o in old_entries:
                if similar(entry, o) >= 0.6:
                    problems.append(f"FIX {label}: near copy of an existing entry (\"{o.strip()[:60]}\"); add a count to that one instead")
                    break
    return problems


def install_hook(lib):
    hooks = os.path.join(lib, ".git", "hooks")
    if not os.path.isdir(hooks):
        print(f"Not a git checkout: {lib}")
        sys.exit(2)
    script = os.path.realpath(__file__)
    path = os.path.join(hooks, "pre-commit")
    body = ("#!/bin/sh\n# Installed by Foreigner's POV: every lesson passes the quality gate before it is shared.\n"
            f'python3 "{script}" --staged "$(git rev-parse --show-toplevel)" || {{\n'
            '  echo "Lesson check failed: rewrite or drop the entries above. Never commit with --no-verify."; exit 1; }\n')
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(body)
    os.chmod(path, 0o755)
    print(f"Installed {path}")


def check_pr(body_file, repo, base):
    body = open(body_file, encoding="utf-8").read()
    low = body.lower()
    problems = [f"FIX the description needs a '{k}' part" for k in ("miss", "cause", "change", "tests") if f"**{k}" not in low and f"## {k}" not in low]
    files = git(repo, "diff", "--name-only", f"{base}...HEAD").split()
    if not any(f.startswith("evals/") for f in files):
        problems.append("FIX no test case for the miss: add one under evals/ that fails on the base and passes on the branch")
    branch = re.search(r"this branch:\s*(\d+)\s*of\s*(\d+)", low)
    basem = re.search(r"as is:\s*(\d+)\s*of\s*(\d+)", low)
    if not (branch and basem):
        problems.append("FIX tests must read 'this branch: <n> of <runs>' and '<base> as is: <n> of <runs>' for the new case")
    else:
        b, bn, a, an = (int(x) for x in (*branch.groups(), *basem.groups()))
        if bn < 5 or an < 5:
            problems.append("FIX at least 5 runs on each side; fewer is noise")
        elif b / bn <= a / an:
            problems.append(f"FIX the branch doesn't beat the base ({b} of {bn} against {a} of {an}): keep it as a proposal, don't open a pull request")
    try:
        head = json.loads(git(repo, "show", "HEAD:.claude-plugin/plugin.json"))["version"]
        old = json.loads(git(repo, "show", f"{base}:.claude-plugin/plugin.json"))["version"]
    except (ValueError, KeyError):
        head = old = None
    if head and head == old:
        problems.append("FIX bump the version suffix above the base's")
    if head:
        try:
            titles = subprocess.run(["gh", "pr", "list", "--state", "open", "--json", "title,headRefName", "--limit", "50"],
                                    cwd=repo, capture_output=True, text=True, timeout=30).stdout
            current = git(repo, "rev-parse", "--abbrev-ref", "HEAD").strip()
            for pr in json.loads(titles or "[]"):
                if pr.get("headRefName") != current and head in pr.get("title", ""):
                    problems.append(f"FIX version {head} is already used by the open pull request '{pr['title'][:60]}'; take the next free one")
        except Exception:
            pass
    return problems


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "--staged":
        problems = check_staged(a[1])
    elif len(a) == 2 and a[0] == "--install-hook":
        install_hook(a[1])
        return
    elif len(a) == 4 and a[0] == "--pr":
        problems = check_pr(a[1], a[2], a[3])
    else:
        print(__doc__)
        sys.exit(2)
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()

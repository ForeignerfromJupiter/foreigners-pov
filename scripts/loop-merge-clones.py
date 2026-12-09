#!/usr/bin/env python3
"""Foreigner's POV: shadow clones become one again.

Every agent the product manager starts is a seat (`builder-1`, `builder-2`, `evaluator-a`). When it returns, the
product manager saves its final message to `.foreigners-pov/returns/<cycle>/<seat>.md`. This script folds what each
clone learned and got wrong into its role's notes, `.foreigners-pov/agents/<role>.md`, which the next clone of that
role reads before it starts (team.md, "Starting the team").

  loop-merge-clones.py <project> merge [<cycle>]   fold every unmerged return (or one cycle's) into the notes
  loop-merge-clones.py <project> brief <role>      print the notes a new clone of <role> reads, at most 40 lines

A return's lessons are the lines under `What I learned:` and `Mistakes:` (a label on its own line or followed by text,
then `- ` items). The same lesson from two clones, or from two cycles, counts twice and moves from "Watch for" to
"Rules", ready for the product manager to add a `Check:` and promote (learn.md section 8). Near copies are counted,
not repeated. Notes stay at 40 lines: the oldest lessons seen once are dropped first, and the script says which.
Stdlib only. Prints what changed; prints NOTHING when there was nothing to merge.
"""
import datetime
import difflib
import os
import re
import sys

CAP = 40
LABELS = {"what i learned": "learned", "mistakes": "mistake"}
LINE = re.compile(r"^- (?P<text>.+?) \| seen (?P<n>\d+) \| last (?P<last>\d{4}-\d{2}-\d{2})(?P<rest>.*)$")


def role_of(seat):
    """builder-2 -> builder; explorer-a -> explorer; code-reviewer -> code-reviewer."""
    base = os.path.splitext(seat)[0].lower()
    return re.sub(r"-(\d+|[a-z])$", "", base)


def lessons(text):
    out, kind = [], None
    for raw in text.splitlines():
        line = raw.strip().strip("*").strip()
        bare = line[2:].strip().strip("*").strip() if line.startswith(("- ", "* ")) else line
        low = bare.lower().rstrip(":").strip("*").strip()
        head = next((k for k in LABELS if low.startswith(k)), None)
        if head:
            kind = LABELS[head]
            rest = bare.split(":", 1)[1].strip().strip("*").strip() if ":" in bare else ""
            if rest and rest.lower() not in ("none", "nothing", "-"):
                out.append((kind, rest))
            continue
        if kind and line.startswith(("- ", "* ")):
            item = line[2:].strip()
            if item and item.lower() not in ("none", "nothing"):
                out.append((kind, item))
        elif kind and line and not line.startswith(("- ", "* ")):
            kind = None if line.endswith(":") or len(line) < 3 else kind
            if kind and not raw.startswith((" ", "\t")):
                kind = None
    return out


def norm(t):
    return re.sub(r"[^a-z0-9 ]", "", t.lower()).strip()


def load(path):
    entries = []
    if os.path.exists(path):
        for l in open(path, encoding="utf-8"):
            if l.startswith("## Closed"):
                break  # closed notes (the sensei's) are history, not active lessons
            m = LINE.match(l.rstrip("\n"))
            if m:
                entries.append({"text": m["text"], "n": int(m["n"]), "last": m["last"], "rest": m["rest"]})
    return entries


def save(path, role, entries):
    rules = [e for e in entries if e["n"] >= 2]
    watch = [e for e in entries if e["n"] < 2]
    rules.sort(key=lambda e: (-e["n"], e["last"]), reverse=False)
    watch.sort(key=lambda e: e["last"], reverse=True)
    fmt = lambda e: f"- {e['text']} | seen {e['n']} | last {e['last']}{e['rest']}"
    body = [f"# {role}: notes every clone reads before it starts",
            "Written by scripts/loop-merge-clones.py. Rules seen twice wait for a `Check:` and promotion (learn.md section 8).",
            "", "## Rules (seen twice or more)"] + [fmt(e) for e in rules] + ["", "## Watch for (seen once)"] + [fmt(e) for e in watch]
    if os.path.exists(path):  # keep the sensei's closed list as it is
        text = open(path, encoding="utf-8").read()
        if "\n## Closed" in text:
            body += [""] + text[text.index("\n## Closed") + 1:].rstrip("\n").split("\n")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write("\n".join(body) + "\n")


def merge(project, cycle=None):
    base = os.path.join(project, ".foreigners-pov")
    root = os.path.join(base, "returns")
    if not os.path.isdir(root):
        return []
    done_path = os.path.join(base, "agents", ".merged")
    done = set(open(done_path, encoding="utf-8").read().split()) if os.path.exists(done_path) else set()
    today = datetime.date.today().isoformat()
    report, new_done, by_role, log = [], [], {}, []
    for c in sorted(os.listdir(root)):
        if cycle and c != cycle or not os.path.isdir(os.path.join(root, c)):
            continue
        for f in sorted(os.listdir(os.path.join(root, c))):
            key = f"{c}/{f}"
            if not f.endswith(".md") or key in done:
                continue
            new_done.append(key)
            found = lessons(open(os.path.join(root, c, f), encoding="utf-8").read())
            by_role.setdefault(role_of(f), []).extend((kind, t, f"{c}/{os.path.splitext(f)[0]}") for kind, t in found)
    for role, items in sorted(by_role.items()):
        path = os.path.join(base, "agents", f"{role}.md")
        entries = load(path)
        for kind, text, src in items:
            text = ("Mistake: " if kind == "mistake" and not text.lower().startswith("mistake") else "") + text.rstrip(".") + "."
            hit = next((e for e in entries if difflib.SequenceMatcher(None, norm(e["text"]), norm(text)).ratio() > 0.8), None)
            if hit:
                hit["n"] += 1
                hit["last"] = today
                log.append(f"{today} | {role} | seen {hit['n']} | {hit['text']} | {src}")
                if hit["n"] == 2:
                    report.append(f"{role}: now a rule candidate (seen twice): {hit['text']}")
            else:
                entries.append({"text": text, "n": 1, "last": today, "rest": f" | from {src}"})
                log.append(f"{today} | {role} | new | {text} | {src}")
                report.append(f"{role}: new: {text}")
        while len(entries) > CAP - 6:
            once = sorted((e for e in entries if e["n"] < 2), key=lambda e: e["last"])
            gone = once[0] if once else min(entries, key=lambda e: (e["n"], e["last"]))
            entries.remove(gone)
            log.append(f"{today} | {role} | dropped (cap) | {gone['text']} |")
            report.append(f"{role}: dropped to stay under {CAP} lines: {gone['text']}")
        save(path, role, entries)
    if log:  # one line per change, so any note can be traced to the return it came from
        os.makedirs(os.path.join(base, "agents"), exist_ok=True)
        with open(os.path.join(base, "agents", ".changes.log"), "a", encoding="utf-8") as fh:
            fh.write("\n".join(log) + "\n")
    if new_done:
        os.makedirs(os.path.dirname(done_path), exist_ok=True)
        with open(done_path, "a", encoding="utf-8") as fh:
            fh.write("\n".join(new_done) + "\n")
    return report


def brief(project, role):
    path = os.path.join(project, ".foreigners-pov", "agents", f"{role}.md")
    lines = [l.rstrip("\n") for l in open(path, encoding="utf-8")] if os.path.exists(path) else []
    if "## Closed" in [l.split(" (")[0] for l in lines]:
        lines = lines[:[l.split(" (")[0] for l in lines].index("## Closed")]
    keep = [l for l in lines if l.startswith(("## ", "- "))][:CAP]
    return keep


def main(argv):
    if len(argv) < 3 or argv[2] not in ("merge", "brief"):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    project = argv[1]
    if argv[2] == "brief":
        if len(argv) < 4:
            print("brief needs a role", file=sys.stderr)
            return 2
        out = brief(project, argv[3])
        print("\n".join(out) if out else f"No notes yet for {argv[3]}.")
        return 0
    out = merge(project, argv[3] if len(argv) > 3 else None)
    print("\n".join(out) if out else "NOTHING")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

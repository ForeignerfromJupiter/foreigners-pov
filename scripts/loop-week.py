#!/usr/bin/env python3
"""Foreigner's POV loop: the weekly scorecard, counted by code, not estimated by a model.

Usage: loop-week.py <project_dir> [--days 7] [--repo owner/name ...] [--write]

Counts, for the last <days> days:
  - shipped:   the person's pull requests merged
  - rejected:  the person's pull requests closed without merging
  - reverted:  merged pull requests whose title starts with "Revert"
  - first-pass review rate: merged pull requests whose first human review did not request changes
  - review rounds: reviews requesting changes, per merged pull request
  - spend and cost per shipped change, from the dollar amounts in .foreigners-pov/spend.md
  - expectations due: lines in .foreigners-pov/expect.md whose date has passed and whose Result is open
  - rule trials: rules in .foreigners-pov/rules.md carrying `Trial: <metric> <baseline> since <date>`,
    with this week's value of that metric, so the retro keeps or reverts each one by the numbers
  - rules to retire or rewrite: a rule whose `Last fired:` date is over 28 days old (it isn't doing
    anything), or whose `Missed anyway:` count is 2 or more (the miss came back despite it: make it a check)
  - roles: rows of .foreigners-pov/roles.md (`| date | cycle | role | claims | kept | contradicted | caught later |`)
    summed per role for the last 28 days and the 28 before; kept rate = kept / claims. A role below the
    `plain` row (plain Claude given the same task) or below 0.5 in both periods is flagged to demote; a role
    with rows before but none in the last 28 days is flagged dormant
  - bets due: lines in .foreigners-pov/bets.md whose `decide <date>` has passed and whose Result is open,
    with the spend.md dollars on lines naming the bet against its `cap $<n>`
  - loops to pause: from spend.md tick lines carrying `loop=<name>`, `fired`, `first=yes|no` and
    `taken=yes|no`; a loop that fired in the last 14 days but was never first to know and never taken
  - waiting on the person: inbox.md entries marked waiting for more than 3 days
  - days since the one number was read: the last spend.md line naming a watch run (none in 7 days is flagged)
  - gaps with no owner: postmortems (.foreigners-pov/postmortems/*.md) whose `Should have caught:` is none,
    by `Class:`; a class seen twice is flagged to hire (draft a new role)

Repositories: --repo, else the `Repos:` line in .foreigners-pov/loop.md, else the project's origin.
Needs `gh` for the pull request counts; without it those print "unknown", never 0.
If .foreigners-pov/pr-counts.json exists ({"shipped","rejected","reverted","first_pass_ok","rounds"}: an
export or a test fixture), it is used instead of `gh`.
--write appends one row to .foreigners-pov/scorecard.md. Without it, reads only. Sends nothing.
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

METRICS = ("shipped", "rejected", "reverted", "first_pass", "rounds", "spend", "cost_per_shipped")


def run(*args):
    try:
        p = subprocess.run(list(args), capture_output=True, text=True, timeout=60)
        return p.stdout if p.returncode == 0 else None
    except Exception:
        return None


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def repos_for(project, given):
    if given:
        return given
    m = re.search(r"^Repos:\s*(.+)$", read(os.path.join(project, ".foreigners-pov", "loop.md")), re.M)
    if m:
        return [r.strip() for r in re.split(r"[,|]", m.group(1)) if "/" in r]
    url = (run("git", "-C", project, "remote", "get-url", "origin") or "").strip()
    m = re.search(r"[:/]([^/:]+/[^/]+?)(?:\.git)?$", url)
    return [m.group(1)] if m else []


def prs(repo, state, since):
    out = run("gh", "pr", "list", "-R", repo, "--author", "@me", "--state", state, "-L", "100",
              "--search", f"updated:>={since}", "--json", "number,title,mergedAt,closedAt,reviews")
    return None if out is None else json.loads(out)


def pr_counts(repos, since_dt):
    since = since_dt.strftime("%Y-%m-%d")
    c = {"shipped": 0, "rejected": 0, "reverted": 0, "first_pass_ok": 0, "rounds": 0}
    for repo in repos:
        merged, closed = prs(repo, "merged", since), prs(repo, "closed", since)
        if merged is None or closed is None:
            return None
        for p in merged:
            if not p.get("mergedAt") or p["mergedAt"][:10] < since:
                continue
            c["shipped"] += 1
            if p["title"].lower().startswith("revert"):
                c["reverted"] += 1
            human = [r for r in p.get("reviews") or []
                     if not (r.get("author") or {}).get("login", "").endswith("[bot]")
                     and r.get("state") in ("APPROVED", "CHANGES_REQUESTED", "COMMENTED")]
            human.sort(key=lambda r: r.get("submittedAt") or "")
            if human and human[0]["state"] != "CHANGES_REQUESTED":
                c["first_pass_ok"] += 1
            c["rounds"] += sum(1 for r in human if r["state"] == "CHANGES_REQUESTED")
        for p in closed:
            if not p.get("mergedAt") and p.get("closedAt") and p["closedAt"][:10] >= since:
                c["rejected"] += 1
    return c


def spend(project, since_dt):
    total = 0.0
    for line in read(os.path.join(project, ".foreigners-pov", "spend.md")).splitlines():
        m = re.match(r"\|?\s*(\d{4}-\d{2}-\d{2})", line.strip())
        if not m or m.group(1) < since_dt.strftime("%Y-%m-%d"):
            continue
        for amount in re.findall(r"\$(\d+(?:\.\d+)?)", line):
            total += float(amount)
    return round(total, 2)


def due_expectations(project, today):
    out = []
    for line in read(os.path.join(project, ".foreigners-pov", "expect.md")).splitlines():
        m = re.search(r"by (\d{4}-\d{2}-\d{2})", line)
        if m and m.group(1) <= today and re.search(r"Result:\s*open", line, re.I):
            out.append(line.strip().lstrip("- ").strip())
    return out


def trials(project):
    out = []
    for line in read(os.path.join(project, ".foreigners-pov", "rules.md")).splitlines():
        m = re.search(r"Trial:\s*(\w+)\s+([\d.]+)\s+since\s+(\d{4}-\d{2}-\d{2})", line)
        if m:
            out.append((m.group(1), float(m.group(2)), m.group(3), line.strip()[:120]))
    return out


def stale_rules(project, today):
    out = []
    for line in read(os.path.join(project, ".foreigners-pov", "rules.md")).splitlines():
        fired = re.search(r"Last fired:\s*(\d{4}-\d{2}-\d{2})", line)
        missed = re.search(r"Missed anyway:\s*(\d+)", line)
        if missed and int(missed.group(1)) >= 2:
            out.append(f"rewrite as a check (missed anyway {missed.group(1)} times) | {line.strip()[:110]}")
        elif fired and (today - datetime.strptime(fired.group(1), "%Y-%m-%d").date()).days > 28:
            out.append(f"retire (last fired {fired.group(1)}) | {line.strip()[:110]}")
    return out


def role_rows(project, today):
    """{role: [ [claims, kept, contradicted, later] for the last 28 days, the same for the 28 before ]}"""
    roles = {}
    for line in read(os.path.join(project, ".foreigners-pov", "roles.md")).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 7 or not re.match(r"\d{4}-\d{2}-\d{2}$", cells[0]):
            continue
        try:
            age = (today - datetime.strptime(cells[0], "%Y-%m-%d").date()).days
            nums = [int(re.match(r"\d+", c).group()) for c in cells[3:7]]
        except (ValueError, AttributeError):
            continue
        if age > 56:
            continue
        slot = roles.setdefault(cells[2].lower(), [[0, 0, 0, 0], [0, 0, 0, 0]])[0 if age <= 28 else 1]
        for i, n in enumerate(nums):
            slot[i] += n
    return roles


def role_flags(roles):
    def rate(s):
        return round(s[1] / s[0], 2) if s[0] else None
    plain = roles.get("plain")
    out = []
    for role, (now, before) in sorted(roles.items()):
        if role == "plain":
            continue
        r_now, r_before = rate(now), rate(before)
        bars = [rate(plain[0]) if plain else None, rate(plain[1]) if plain else None]
        bars = [b if b is not None else 0.5 for b in bars]
        if not now[0] and before[0]:
            flag = "dormant (no work in 28 days)"
        elif r_now is not None and r_before is not None and r_now < bars[0] and r_before < bars[1]:
            flag = "demote (below " + ("plain" if plain else "0.5") + " in both periods)"
        else:
            flag = "keep"
        out.append(f"{role}: kept {fmt_rate(r_now)} now, {fmt_rate(r_before)} before; caught later {now[3]} -> {flag}")
    return out


def fmt_rate(v):
    return "unknown" if v is None else str(v)


def unowned_gaps(project):
    folder = os.path.join(project, ".foreigners-pov", "postmortems")
    try:
        names = sorted(n for n in os.listdir(folder) if n.endswith(".md"))
    except OSError:
        return []
    classes = {}
    for n in names:
        text = read(os.path.join(folder, n))
        owner = re.search(r"^Should have caught:\s*(.*)$", text, re.M | re.I)
        cls = re.search(r"^Class:\s*(.*)$", text, re.M | re.I)
        if owner and cls and owner.group(1).strip().lower().startswith(("none", "no role", "nobody")):
            classes.setdefault(cls.group(1).strip().lower(), []).append(n[:-3])
    return [f"{c}: {len(v)} ({', '.join(v)}) -> " + ("hire: draft a role with one eval seed" if len(v) >= 2 else "watch")
            for c, v in sorted(classes.items())]


def bets_due(project, today):
    out, spent = [], read(os.path.join(project, ".foreigners-pov", "spend.md")).splitlines()
    for line in read(os.path.join(project, ".foreigners-pov", "bets.md")).splitlines():
        name = re.match(r"-\s*([\w-]+)\s*\|", line.strip())
        due = re.search(r"decide\s+(\d{4}-\d{2}-\d{2})", line)
        if not name or not due or not re.search(r"Result:\s*open", line, re.I):
            continue
        cap = re.search(r"cap\s*\$\s*([\d.]+)", line)
        cost = sum(float(x) for l in spent if name.group(1) in l for x in re.findall(r"\$\s*([\d.]+)", l))
        over = cap and cost > float(cap.group(1))
        if datetime.strptime(due.group(1), "%Y-%m-%d").date() <= today or over:
            out.append(f"{name.group(1)}: decide {due.group(1)}, spent ${cost:.2f}" + (f" of cap ${cap.group(1)}" if cap else "")
                       + (" (over the cap: decide now)" if over else "") + " -> keep, change or kill against its kill rule")
    return out


def loops_to_pause(project, today):
    seen = {}
    for line in read(os.path.join(project, ".foreigners-pov", "spend.md")).splitlines():
        d = re.match(r"\W*(\d{4}-\d{2}-\d{2})", line)
        loop = re.search(r"loop=([\w-]+)", line)
        if not d or not loop or "fired" not in line:
            continue
        if (today - datetime.strptime(d.group(1), "%Y-%m-%d").date()).days > 14:
            continue
        s = seen.setdefault(loop.group(1), [0, 0, 0])
        s[0] += 1
        s[1] += "first=yes" in line
        s[2] += "taken=yes" in line
    return [f"{name}: fired {f}, first to know 0, taken 0 in 14 days -> pause it and say why in one line"
            for name, (f, first, taken) in sorted(seen.items()) if f and not first and not taken]


def waiting(project, today):
    out = []
    for line in read(os.path.join(project, ".foreigners-pov", "inbox.md")).splitlines():
        m = re.match(r"#+\s*(\d{4}-\d{2}-\d{2}):\s*(.*)", line)
        if m and "waiting" in m.group(2).lower():
            age = (today - datetime.strptime(m.group(1), "%Y-%m-%d").date()).days
            if age > 3:
                out.append(f"{m.group(2)[:90]} ({age} days): ask again in one line, or drop it with a reason")
    return out


def number_read(project, today):
    last = None
    for line in read(os.path.join(project, ".foreigners-pov", "spend.md")).splitlines():
        m = re.match(r"\W*(\d{4}-\d{2}-\d{2})", line)
        if m and re.search(r"\bwatch\b", line, re.I):
            last = max(last or m.group(1), m.group(1))
    if not last:
        return ["never read in spend.md: run the watch check, or say why the number can't be read yet"]
    days = (today - datetime.strptime(last, "%Y-%m-%d").date()).days
    return [f"last read {last} ({days} days ago)" + (": read it this week" if days > 7 else "")]


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    project, days, given, write = argv[0], 7, [], "--write" in argv
    if "--days" in argv:
        days = int(argv[argv.index("--days") + 1])
    for i, a in enumerate(argv):
        if a == "--repo":
            given.append(argv[i + 1])
    now = datetime.now(timezone.utc)
    since = now - timedelta(days=days)
    repos = repos_for(project, given)
    fixed = os.path.join(project, ".foreigners-pov", "pr-counts.json")
    if os.path.exists(fixed):
        c = json.load(open(fixed, encoding="utf-8"))
    else:
        c = pr_counts(repos, since) if repos else None
    s = spend(project, since)
    m = {"spend": s}
    if c is None:
        m.update({k: None for k in ("shipped", "rejected", "reverted", "first_pass", "rounds", "cost_per_shipped")})
    else:
        sh = c["shipped"]
        m.update({"shipped": sh, "rejected": c["rejected"], "reverted": c["reverted"],
                  "first_pass": round(c["first_pass_ok"] / sh, 2) if sh else None,
                  "rounds": round(c["rounds"] / sh, 2) if sh else None,
                  "cost_per_shipped": round(s / sh, 2) if sh else None})

    def fmt(v):
        return "unknown" if v is None else str(v)

    week = f"{since.strftime('%Y-%m-%d')} to {now.strftime('%Y-%m-%d')}"
    print(f"## Scorecard {week} ({', '.join(repos) or 'no repository'})")
    for k in METRICS:
        print(f"- {k}: {fmt(m[k])}")
    due = due_expectations(project, now.strftime("%Y-%m-%d"))
    print("## Expectations due" if due else "## Expectations due: none")
    for d in due:
        print(f"- {d}")
    t = trials(project)
    print("## Rule trials" if t else "## Rule trials: none")
    for metric, base, start, text in t:
        now_v = m.get(metric)
        better_low = metric in ("rejected", "reverted", "rounds", "spend", "cost_per_shipped")
        if now_v is None:
            verdict = "unknown: keep the trial running"
        elif (now_v <= base) if better_low else (now_v >= base):
            verdict = "held or improved: keep"
        else:
            verdict = "worse: revert the rule"
        print(f"- {metric} baseline {base} since {start}, now {fmt(now_v)} -> {verdict} | {text}")
    today = now.date()
    for title, lines in (("Rules to retire or rewrite", stale_rules(project, today)),
                         ("Roles", role_flags(role_rows(project, today))),
                         ("Gaps with no owner", unowned_gaps(project)),
                         ("Bets due", bets_due(project, today)),
                         ("Loops to pause", loops_to_pause(project, today)),
                         ("Waiting on the person", waiting(project, today)),
                         ("The one number", number_read(project, today))):
        print(f"## {title}" if lines else f"## {title}: none")
        for line in lines:
            print(f"- {line}")
    if write:
        path = os.path.join(project, ".foreigners-pov", "scorecard.md")
        new = not os.path.exists(path)
        with open(path, "a", encoding="utf-8") as f:
            if new:
                f.write("# Weekly scorecard (written by loop-week.py)\n| Week | " + " | ".join(METRICS) + " |\n|"
                        + "---|" * (len(METRICS) + 1) + "\n")
            f.write(f"| {week} | " + " | ".join(fmt(m[k]) for k in METRICS) + " |\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

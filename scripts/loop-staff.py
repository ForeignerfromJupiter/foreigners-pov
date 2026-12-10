#!/usr/bin/env python3
"""Foreigner's POV loop: who joins this piece of work.

Usage: loop-staff.py --tags tag1,tag2,... [--size tiny|small|medium|large] [--project <dir>]

Prints the roster for the product manager (the conductor) to start: members do work in the run,
consults review at checkpoints with their standing questions (skills/akatsuki/team.md). The
conductor may remove or add a role, and writes why in the team notes.

Tags: number-moved, feedback, new-concept, open-route, agreed-design, named-means, visible, illustration,
existing-users, launch, code, data, sensitive, many-findings, two-platforms, marketing, tiny,
and startup work: market, social, content, lifecycle, paid-ads, support, community, pricing, legal, partnerships.
A role the team grew for the project (.foreigners-pov/agents/roles/<role>.md, see hiring.md) is a tag by its file name.
Startup roles join only when the project's `Startup:` line (in .foreigners-pov/loop.md, read with --project)
is suggest or auto; suggest is the default when there is no line. In suggest they draft a pick; nothing runs alone.
named-means: the request names a control or a fix ("add a big red Cancel button") rather than a goal.
It counts as open-route: one route builds the named means well, another aims at the cause the evidence shows.
--project: looks for data files (data/, *.csv, analytics exports) and adds number-moved when it finds any.
Tiny is refused next to number-moved, named-means, new-concept or existing-users: those need the checks.
Changes nothing.
"""
import os
import sys

DATA_HINTS = ("data", "analytics", "metrics", "exports")

TAGS = ["number-moved", "feedback", "new-concept", "open-route", "agreed-design", "visible",
        "illustration", "named-means", "existing-users", "launch", "code", "data", "sensitive", "many-findings",
        "two-platforms", "marketing", "tiny"] + ["market", "social", "content", "lifecycle", "paid-ads", "support",
        "community", "pricing", "legal", "partnerships"]
STARTUP_ROLES = {
    "social": "posts on the person's own accounts, in their voice",
    "content": "content and search pages, cited by AI answers",
    "lifecycle": "onboarding, activation and win-back messages",
    "paid-ads": "an ads plan and creatives; every spend asks",
    "support": "tickets and reviews into replies and fixes",
    "community": "the project's own spaces",
    "pricing": "plans, packaging, unit economics; changes ask",
    "legal": "privacy, terms, claims and platform rules (a check, not legal advice)",
    "partnerships": "partners and outreach, drafts only",
}

# role -> (stage, model at small, medium, large); stages run in this order.
STAGES = ["understand", "design", "build", "check", "launch"]
ROLE = {
    "analyst": ("understand", "Sonnet, medium", "Sonnet, high", "Opus, high"),
    "user-researcher": ("understand", "Sonnet, medium", "Sonnet, high", "Sonnet, high"),
    "researcher": ("understand", "Sonnet, medium", "Sonnet, high", "Opus, medium"),
    "war-room": ("understand", "Sonnet, medium", "Opus, medium", "Opus, high"),
    "product-designer": ("design", "Sonnet, high", "Opus, medium", "Opus, high"),
    "visual-designer": ("design", "Sonnet, high", "Sonnet, high", "Opus, medium"),
    "ux-writer": ("design", "Sonnet, medium", "Sonnet, medium", "Sonnet, high"),
    "illustrator": ("design", "Sonnet, medium", "Sonnet, high", "Sonnet, high"),
    "marketing-designer": ("launch", "Sonnet, high", "Sonnet, high", "Opus, medium"),
    "explorer": ("build", "Sonnet, medium", "Sonnet, high", "Sonnet, high"),
    "builder": ("build", "Sonnet, high", "Sonnet, high", "Opus, high"),
    "evaluator": ("check", "Sonnet, high", "Sonnet, high", "Opus, high"),
    "code-reviewer": ("check", "Sonnet, high", "Sonnet, high", "Opus, medium"),
    "accessibility-auditor": ("check", "Sonnet, medium", "Sonnet, high", "Sonnet, high"),
    "design-reviewer": ("check", "Sonnet, medium", "Sonnet, medium", "Sonnet, high"),
    "challenger": ("check", "Sonnet, medium", "Sonnet, high", "Opus, medium"),
    "release-manager": ("launch", "Sonnet, medium", "Sonnet, medium", "Sonnet, high"),
    "growth-marketer": ("launch", "Sonnet, medium", "Sonnet, high", "Opus, medium"),
    "market-analyst": ("understand", "Sonnet, medium", "Sonnet, high", "Opus, medium"),
}
CONSULT_MODEL = "Haiku for a yes/no checklist, Sonnet medium when it must read a design or diff"
CHECKPOINTS = {
    "growth-marketer": "framing, before ship",
    "ux-writer": "design, built",
    "analyst": "framing, before ship",
    "user-researcher": "framing",
    "product-designer": "framing, built",
    "visual-designer": "built",
    "accessibility-auditor": "design, built",
    "design-reviewer": "built",
    "code-reviewer": "built",
    "release-manager": "before ship",
    "war-room": "framing",
}
CAPS = {"tiny": (1, 0), "small": (3, 6), "medium": (6, 6), "large": (8, 8)}


def staff(tags, size=None, startup="suggest", hired=()):
    t = set(tags)
    members, consults, notes = {}, {}, []
    asked = sorted(t & (set(STARTUP_ROLES) | {"market"}))
    if asked and startup == "off":
        t -= set(asked)
        notes.append(f"Startup: off in loop.md, so {', '.join(asked)} left out.")

    def member(role, why, count=1):
        members[role] = (max(count, members.get(role, (0, ""))[0]), why)
        consults.pop(role, None)

    def consult(role, why):
        if role not in members:
            consults.setdefault(role, why)

    if "named-means" in t:
        t.add("open-route")
        if "agreed-design" in t:
            t.discard("agreed-design")
            notes.append("named-means: the request names a means, so the design isn't agreed yet. "
                         "One route builds the named means well; another aims at the cause the evidence shows.")
    blockers = sorted(t & {"number-moved", "named-means", "new-concept", "existing-users"})
    if "tiny" in t and blockers:
        t.discard("tiny")
        notes.append(f"Not tiny: {', '.join(blockers)} needs the analyst split, a second route and the checks.")
    if "tiny" in t:
        member("builder", "tiny change: one builder, nobody else")
        return {"members": members, "consults": {}, "size": "tiny",
                "notes": ["Tiny: if it's the person's own quick design round, Akatsuki stays out of it (loops.md)."]}

    if "number-moved" in t:
        member("analyst", "a number moved: prove it's real and find where, before anything else")
    if "feedback" in t:
        member("user-researcher", "feedback-driven: group what people said, with counts and examples")
    if "new-concept" in t:
        member("researcher", "new concept: how others solve it, the pattern board, the rules")
        member("war-room", "new concept: pre-mortem before anything is built")
        member("challenger", "filter the war room's risks")
    if "open-route" in t:
        member("product-designer", "the route isn't decided: lead the routes, including another way")
        member("explorer", "build 2 or 3 different routes fast, one explorer per route", count=2)
    if "agreed-design" in t:
        member("builder", "the design is agreed: build it end to end")
        consult("product-designer", "on call for gaps and deviations")
    if "visible" in t:
        if "open-route" in t or "illustration" in t:
            member("visual-designer", "people see it and the look is open")
        else:
            consult("visual-designer", "check the built screens against the system")
        consult("ux-writer", "the words on every screen")
        member("accessibility-auditor", "people see it: scan and operate every state")
        member("design-reviewer", "built UI against the project's design source")
        consult("product-designer", "all states, another way")
    if "illustration" in t:
        member("illustrator", "art is needed")
    if "existing-users" in t:
        consult("growth-marketer", "how existing users find and adopt it")
        consult("ux-writer", "the what's new moment")
        consult("analyst", "how adoption is measured")
    if "launch" in t:
        member("growth-marketer", "launch: message, channels, adoption")
        member("marketing-designer", "launch material")
        member("release-manager", "rollout steps, CI, store checks, rollback")
        consult("analyst", "the experiment and decision date")
    if "marketing" in t:
        member("growth-marketer", "the audience, the promise, the proof")
        member("marketing-designer", "the page or material")
    if "code" in t or "agreed-design" in t or "open-route" in t:
        member("evaluator", "every built version is checked against its done list")
        consult("code-reviewer", "architecture, security, speed, scope")
        consult("release-manager", "flag, rollback, CI before ship")
    if "data" in t:
        member("code-reviewer", "data or backend change: migration, rollback, indexes")
    if "sensitive" in t:
        member("war-room", "sensitive area: a risk view at framing")
        member("researcher", "the rules for this area in the person's region")
    if "market" in t:
        member("market-analyst", "the market and the business: size as sourced ranges, competitors, pricing")
    for r in sorted(t & set(STARTUP_ROLES)):
        member(f"specialist:{r}", STARTUP_ROLES[r])
    if t & set(STARTUP_ROLES):
        consult("growth-marketer", "leads the marketing seats: one message, one plan")
        notes.append(f"Startup: {startup}. " + ("Draft only: the work goes to the person as a pick." if startup == "suggest" else "Act inside startup.md; money and sensitive messages still ask."))
    for r in sorted(t & set(hired)):
        member(f"specialist:{r}", f"a role the team grew: .foreigners-pov/agents/roles/{r}.md (trial until it passes 3 first reviews; hiring.md)")
    if "many-findings" in t:
        member("challenger", "more than three findings: keep only the real ones")
    if "two-platforms" in t:
        notes.append("Two platforms: one builder or explorer per platform, or one with a parity check by the evaluator.")
        for role in ("builder", "explorer"):
            if role in members:
                n, why = members[role]
                members[role] = (n * 2 if role == "builder" else n, why + "; per platform")
    if not members:
        member("product-designer", "no tags matched: frame it with the design lead first")
        notes.append("No tags matched; re-tag after framing.")
    if members.get("analyst") is None and ("code" in t or "agreed-design" in t or "open-route" in t):
        consult("analyst", "tracking and the guardrail")

    working = sum(n for r, (n, _) in members.items() if r not in ("evaluator", "challenger", "accessibility-auditor", "code-reviewer", "design-reviewer"))
    if not size:
        size = "small" if working <= 2 else "medium" if working <= 5 else "large"
    cap_w, cap_c = CAPS[size]
    if size == "large":
        notes.append("Large: run in stages (understand, design, build, check, launch); at most 8 agents at once.")
    elif working > cap_w:
        notes.append(f"{working} working agents is over the {size} cap of {cap_w}: drop one route or run in stages.")
    if len(consults) > cap_c:
        notes.append(f"{len(consults)} consults is over the {size} cap of {cap_c}: keep the ones whose questions this work raises.")
    return {"members": members, "consults": consults, "size": size, "notes": notes}


def data_files(project):
    """Data the analyst should split before anyone designs: data folders and table exports."""
    hits = []
    for root, dirs, files in os.walk(project):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("node_modules", "build", "dist", "vendor", "Pods")]
        rel = os.path.relpath(root, project)
        if rel.count(os.sep) > 2:
            dirs[:] = []
        if os.path.basename(root).lower() in DATA_HINTS and files:
            hits.append(rel)
        hits += [os.path.join(rel, f) for f in files if f.lower().endswith((".csv", ".tsv"))]
    return sorted(set(hits))[:5]


def model_for(role, size):
    if role.startswith("specialist:"):
        return {"large": "Sonnet, high"}.get(size, "Sonnet, medium")
    if role not in ROLE:
        return "inherit"
    idx = {"tiny": 1, "small": 1, "medium": 2, "large": 3}[size]
    return ROLE[role][idx]


def hired_roles(project):
    """Roles the team grew for this project: .foreigners-pov/agents/roles/<role>.md."""
    d = os.path.join(project, ".foreigners-pov", "agents", "roles")
    return sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md")) if os.path.isdir(d) else []


def startup_mode(project):
    """The project's Startup: line; suggest when there is none."""
    try:
        for line in open(os.path.join(project, ".foreigners-pov", "loop.md")):
            if line.startswith("Startup:"):
                v = line.split(":", 1)[1].strip().split()[0].lower()
                return v if v in ("auto", "suggest", "off") else "suggest"
    except OSError:
        pass
    return "suggest"


def main():
    args = sys.argv[1:]
    if "--tags" not in args:
        print(__doc__)
        sys.exit(2)
    tags = [x.strip() for x in args[args.index("--tags") + 1].split(",") if x.strip()]
    found = []
    if "--project" in args:
        found = data_files(args[args.index("--project") + 1])
        if found and "number-moved" not in tags:
            tags.append("number-moved")
    hired = hired_roles(args[args.index("--project") + 1]) if "--project" in args else []
    unknown = [x for x in tags if x not in TAGS and x not in hired]
    size = args[args.index("--size") + 1] if "--size" in args else None
    mode = startup_mode(args[args.index("--project") + 1]) if "--project" in args else "suggest"
    r = staff(tags, size, mode, hired)
    print(f"Size: {r['size']}")
    print("Members (start these; each reads skills/akatsuki/team.md through its brief):")
    order = sorted(r["members"].items(), key=lambda kv: STAGES.index(ROLE.get(kv[0], ("launch",) if kv[0].startswith("specialist:") else ("build",))[0]))
    for role, (n, why) in order:
        stage = ROLE.get(role, ("launch",) if role.startswith("specialist:") else ("build",))[0]
        count = f" x{n}" if n > 1 else ""
        print(f"  - {role}{count} [{stage}; {model_for(role, r['size'])}]: {why}")
    if r["consults"]:
        print(f"Consults (one short review each, {CONSULT_MODEL}):")
        for role, why in r["consults"].items():
            print(f"  - {role} at {CHECKPOINTS.get(role, 'built')}: {why}")
    if found:
        print(f"Data found ({', '.join(found)}): number-moved added, the analyst splits it first.")
    for n in r["notes"]:
        print(f"Note: {n}")
    if unknown:
        print(f"Unknown tags ignored: {', '.join(unknown)}. If no role covers this work, the team can grow one (skills/akatsuki/hiring.md).")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Foreigner's POV loop: may the loop spend now? Checked before every tick and every build.

Usage: loop-usage.py <project_dir> [--probe-file FILE]
(loop-changes.py runs this itself whenever something changed.)

Finds out how Claude Code is paid for here, with one tiny headless run (Haiku, one turn,
no tools, no connectors), and compares it with the limits in `.foreigners-pov/loop.md`:

  Limits: plan 5-hour 80% | plan weekly 80% | API $30 a day

  - On a plan (Pro, Max, Team): the 5-hour and weekly usage Claude Code reports.
  - On an API key: the loop's own spend in `spend.md`, today (or this week if the line says
    "a week").

Prints one line, first word:
  RUN   under every limit (with the numbers);
  ASK   a limit is reached and the person hasn't been asked in this window: send one message;
  WAIT  a limit is reached, already asked, no go-ahead yet: stop quietly until it resets;
  GO    a limit is reached but the person said run for this window.
  CHECK the check itself failed: run only what's cheap and read-only, and say so.

The loop records asks and go-aheads in `spend.md` with the exact tokens this script prints,
so a window is asked about once and a go-ahead lasts until that window resets.
Reads only; never reads keys or credential files.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta

DEFAULTS = {"five_hour": 80.0, "seven_day": 80.0, "api": 30.0, "api_period": "day"}
NAMES = {"five_hour": "5-hour", "seven_day": "weekly", "api": "API spend"}


def read(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return ""


def limits(loop_md):
    lim = dict(DEFAULTS)
    line = next((l for l in loop_md.splitlines() if l.strip().lower().startswith("limits:")), "")
    m = re.search(r"5-hour\s+(\d+(?:\.\d+)?)\s*%", line, re.I)
    if m:
        lim["five_hour"] = float(m.group(1))
    m = re.search(r"weekly\s+(\d+(?:\.\d+)?)\s*%", line, re.I)
    if m:
        lim["seven_day"] = float(m.group(1))
    m = re.search(r"API\s+\$\s*(\d+(?:\.\d+)?)(?:\s+a\s+(day|week))?", line, re.I)
    if m:
        lim["api"] = float(m.group(1))
        lim["api_period"] = (m.group(2) or "day").lower()
    return lim


def probe(probe_file):
    """Return (api_key_source, windows) where windows maps name -> (percent, resets_epoch)."""
    if probe_file:
        text = read(probe_file)
    else:
        cmd = ["claude", "-p", "Reply with OK", "--model", "haiku", "--max-turns", "1",
               "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}', "--tools", "",
               "--output-format", "stream-json", "--verbose"]
        try:
            # Run outside the project, so this check never shows up as one of the person's sessions.
            text = subprocess.run(cmd, capture_output=True, text=True, timeout=120, cwd=tempfile.gettempdir()).stdout
        except Exception:
            return None, {}
    source, windows = None, {}
    for line in text.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "system" and d.get("subtype") == "init":
            source = d.get("apiKeySource")
        if d.get("type") == "rate_limit_event":
            info = d.get("rate_limit_info") or {}
            for name, w in (info.get("unifiedWindows") or {}).items():
                if isinstance(w, dict) and w.get("utilization") is not None:
                    windows[name] = (round(float(w["utilization"]) * 100, 1), int(w.get("resetsAt") or 0))
            kind = info.get("rateLimitType")
            if kind and kind not in windows and info.get("utilization") is not None:
                windows[kind] = (round(float(info["utilization"]) * 100, 1), int(info.get("resetsAt") or 0))
    return source, windows


def api_spend(spend_md, period):
    today = datetime.now().date()
    start = today - timedelta(days=today.weekday()) if period == "week" else today
    total = 0.0
    for line in spend_md.splitlines():
        m = re.match(r"\|?\s*(\d{4}-\d{2}-\d{2})", line.strip())
        if not m:
            continue
        try:
            day = datetime.strptime(m.group(1), "%Y-%m-%d").date()
        except ValueError:
            continue
        if day < start:
            continue
        costs = re.findall(r"\$\s*(\d+(?:\.\d+)?)", line)
        if costs:
            total += float(costs[-1])
    next_reset = start + timedelta(days=7 if period == "week" else 1)
    reset_epoch = int(datetime.combine(next_reset, datetime.min.time()).timestamp())
    return round(total, 2), reset_epoch


def when(epoch):
    if not epoch:
        return "unknown"
    t = datetime.fromtimestamp(epoch)
    return t.strftime("%a %H:%M") if (t.date() - datetime.now().date()).days >= 1 else t.strftime("today %H:%M")


def verdict(project, probe_file=None):
    brain = os.path.join(project, ".foreigners-pov")
    lim = limits(read(os.path.join(brain, "loop.md")))
    spend_md = read(os.path.join(brain, "spend.md"))

    source, windows = probe(probe_file)
    over, parts = [], []
    if source and source != "none":
        spent, reset = api_spend(spend_md, lim["api_period"])
        parts.append(f"API key: ${spent} of ${lim['api']:g} {'today' if lim['api_period'] == 'day' else 'this week'}")
        if spent >= lim["api"]:
            over.append(("api", spent, reset, f"${spent} of ${lim['api']:g}"))
    elif windows:
        for name in ("five_hour", "seven_day"):
            if name in windows:
                pct, reset = windows[name]
                parts.append(f"{NAMES[name]} {pct:g}% (limit {lim[name]:g}%, resets {when(reset)})")
                if pct >= lim[name]:
                    over.append((name, pct, reset, f"{pct:g}% of the {NAMES[name]} plan usage"))
    elif source == "none":
        # On a plan, Claude Code reports usage once it nears its own warning levels (about 75%).
        # No report means usage is below that, so under the default limits.
        return "RUN plan usage not reported, which means it is below Claude Code's warning level"
    else:
        return "CHECK usage couldn't be read (the check run failed); run only cheap read-only work and say so"

    summary = "; ".join(parts)
    if not over:
        return f"RUN {summary}"
    # The window that resets last decides how long the loop waits.
    name, _, reset, said = max(over, key=lambda o: o[2])
    token = f"usage {name} {reset}"
    if f"go-ahead {token}" in spend_md:
        return (f"GO {said}; the person said run until it resets {when(reset)}. Record nothing new. ({summary})")
    elif f"asked {token}" in spend_md:
        return f"WAIT {said}; asked already, no go-ahead. Resumes on its own after {when(reset)}. ({summary})"
    return (f"ASK {said}; limit reached. Send one message: paused until {when(reset)}, reply \"run\" to continue. "
            f"Then add a spend line with: asked {token} | on \"run\", add: go-ahead {token} ({summary})")


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        print(__doc__)
        sys.exit(2)
    probe_file = args[args.index("--probe-file") + 1] if "--probe-file" in args else None
    print(verdict(args[0], probe_file))


if __name__ == "__main__":
    main()

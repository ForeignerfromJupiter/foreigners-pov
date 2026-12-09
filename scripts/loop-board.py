#!/usr/bin/env python3
"""Foreigner's POV: the mission board, with claims that can't collide.

  loop-board.py <project> list [--team <n>]          open missions (and who holds the claimed ones)
  loop-board.py <project> add <rank> <team> <text>    add a mission; prints its ID (M1, M2, ...)
  loop-board.py <project> claim <id> <seat>           claim an open mission; exit 1 if someone else holds it
  loop-board.py <project> done <id> [<note>]          mark a mission done
  loop-board.py <project> release <id>                give a claimed mission back

Missions live in `.foreigners-pov/board.md` under `## Missions`, one line each:
  - M3: <what> | rank: C | team: 5 | status: open | claimed: builder-2 2026-12-10 | done: 2026-12-11 <note>
Every change takes a lock file first (`board.lock`, created only if absent, so two agents can't both get it) and
writes the board through a temporary file, so two teams claiming at once can't both win or corrupt the file.
A lock older than 2 minutes is treated as left behind by a crashed run and removed.
"""
import datetime
import os
import re
import sys
import time

RANKS = ("D", "C", "B", "A", "S")
LINE = re.compile(r"^- (?P<id>M\d+): (?P<rest>.*)$")


class Lock:
    def __init__(self, brain):
        self.path = os.path.join(brain, "board.lock")

    def __enter__(self):
        start = time.time()
        while True:
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, str(os.getpid()).encode())
                os.close(fd)
                return self
            except FileExistsError:
                try:
                    if time.time() - os.path.getmtime(self.path) > 120:
                        os.remove(self.path)
                        continue
                except OSError:
                    continue
                if time.time() - start > 10:
                    raise SystemExit("board is locked by another run; try again")
                time.sleep(0.1)

    def __exit__(self, *a):
        try:
            os.remove(self.path)
        except OSError:
            pass


def fields(rest):
    parts = [p.strip() for p in rest.split(" | ")]
    f = {"what": parts[0]}
    for p in parts[1:]:
        if ":" in p:
            k, v = p.split(":", 1)
            f[k.strip()] = v.strip()
    return f


def render(mid, f):
    keys = ["rank", "team", "status", "claimed", "done"]
    return f"- {mid}: {f['what']}" + "".join(f" | {k}: {f[k]}" for k in keys if f.get(k))


def read(path):
    if not os.path.exists(path):
        return ["# Board", "", "## Missions"]
    return open(path, encoding="utf-8").read().rstrip("\n").split("\n")


def write(path, lines):
    tmp = path + ".tmp"
    open(tmp, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    os.replace(tmp, path)


def main(argv):
    if len(argv) < 3:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    brain = os.path.join(argv[1], ".foreigners-pov")
    path = os.path.join(brain, "board.md")
    cmd, args = argv[2], argv[3:]
    today = datetime.date.today().isoformat()
    if cmd == "list":
        team = args[1] if len(args) > 1 and args[0] == "--team" else None
        rows = []
        for l in read(path):
            m = LINE.match(l)
            if m:
                f = fields(m["rest"])
                if f.get("status") in ("open", "claimed") and (not team or f.get("team") == team):
                    rows.append(l)
        print("\n".join(rows) if rows else "NOTHING")
        return 0
    os.makedirs(brain, exist_ok=True)
    with Lock(brain):
        lines = read(path)
        if cmd == "add":
            if len(args) < 3 or args[0].upper() not in RANKS:
                print("add <rank D|C|B|A|S> <team> <text>", file=sys.stderr)
                return 2
            n = max([int(m["id"][1:]) for m in map(LINE.match, lines) if m] + [0]) + 1
            if "## Missions" not in lines:
                lines += ["", "## Missions"]
            i = lines.index("## Missions") + 1
            while i < len(lines) and lines[i].startswith("- "):
                i += 1
            lines.insert(i, render(f"M{n}", {"what": " ".join(args[2:]), "rank": args[0].upper(), "team": args[1], "status": "open"}))
            write(path, lines)
            print(f"M{n}")
            return 0
        if cmd not in ("claim", "done", "release") or not args:
            print(__doc__.split("\n\n")[1], file=sys.stderr)
            return 2
        for i, l in enumerate(lines):
            m = LINE.match(l)
            if not m or m["id"] != args[0].upper():
                continue
            f = fields(m["rest"])
            if cmd == "claim":
                if len(args) < 2:
                    print("claim <id> <seat>", file=sys.stderr)
                    return 2
                if f.get("status") != "open":
                    print(f"{m['id']} is {f.get('status')}" + (f", held by {f['claimed']}" if f.get("claimed") else ""))
                    return 1
                f["status"], f["claimed"] = "claimed", f"{args[1]} {today}"
            elif cmd == "done":
                f["status"], f["done"] = "done", (today + " " + " ".join(args[1:])).strip()
            else:
                f["status"], f["claimed"] = "open", ""
            lines[i] = render(m["id"], f)
            write(path, lines)
            print(lines[i])
            return 0
        print(f"no mission {args[0]}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

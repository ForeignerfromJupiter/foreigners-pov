#!/usr/bin/env python3
"""Foreigner's POV loop: check the message to the person before it is sent.

Usage: loop-message-check.py <message file> [--tiny] [--picked]

Prints PASS, or one MISSING line per gap, and exits 1 when anything is missing.
Fix a gap by doing the work, never by writing filler: no switch means add the smallest one,
no split means ask the analyst, one variant means build another route.
--tiny: a tiny change (one builder) may show a single variant.
--picked: building the person's picked route, so a single variant is expected.
Reads only the given file; changes nothing.
"""
import re
import sys

MONTHS = "jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec"


def check(text, tiny=False, picked=False):
    missing = []
    low = text.lower()
    built = re.search(r"^built:\s*$(.*?)^(my pick|people already|how we)", text, re.S | re.M | re.I)
    variants = len(re.findall(r"^\s*\d+\.\s", built.group(1), re.M)) if built else len(re.findall(r"^\s*\d+\.\s", text, re.M))
    if variants < 2 and not (tiny or picked):
        missing.append("Built: only %d variant. Build a second route (a different cause or another way), or say it is tiny with --tiny." % variants)
    if not re.search(r"^my pick:\s*\S", text, re.M | re.I) and variants >= 2:
        missing.append("My pick: missing.")
    m = re.search(r"^people already affected:(.*)$", text, re.M | re.I)
    affected = m.group(1).replace("\u2192", "->") if m else ""
    if not m or "->" not in affected or len(affected.split("->", 1)[1].strip()) < 10:
        missing.append("People already affected: needs '<who> -> <what the pick does for them, built into it>'.")
    # The options offered must be the variants built: no option the person can't open.
    count = variants if variants >= 1 else 1
    pick = re.search(r"^my pick:\W*(\d+)", text, re.M | re.I)
    if pick and int(pick.group(1)) > count:
        missing.append(f"My pick: names variant {pick.group(1)}, but only {count} built.")
    reply = re.search(r"^reply with (.*)$", text, re.M | re.I)
    offered = [int(n) for n in re.findall(r"\b(\d)\b", reply.group(1))] if reply else []
    if offered and max(offered) > count:
        missing.append(f"Reply line offers option {max(offered)}, but only {count} built. Offer exactly the variants built.")
    m = re.search(r"^how we'll know:(.*)$", text, re.M | re.I)
    line = m.group(1).lower() if m else ""
    if not m:
        missing.append("How we'll know: missing.")
    else:
        if "stop if" not in line:
            missing.append("How we'll know: needs 'stop if <stop line>'.")
        if "decide on" not in line or not re.search(rf"\d{{4}}-\d{{2}}-\d{{2}}|\b({MONTHS})[a-z]*\s+\d{{1,2}}|\b\d{{1,2}}\s+({MONTHS})", line):
            missing.append("How we'll know: needs 'decide on <date>' with a real date.")
        if not re.search(r"\bby (\w+ )?(platform|phone|device|group|segment|cohort|new|plan|country)", line):
            missing.append("How we'll know: needs the number split 'by <platform or group>'.")
        if any(p in line for p in ("no number to watch", "nothing to measure", "can't measure", "cannot measure")):
            missing.append("How we'll know: 'nothing to measure' isn't allowed: name the event to add and the number it feeds.")
    if not re.search(r"\bflag\b|\?preview=1|\bswitch\b", low):
        missing.append("No switch: every variant ships behind a flag off by default (add the smallest one if the project has none) and says how to preview it (?preview=1).")
    if re.search(r"no flags? (here|exist|in this)|there are no flags", low):
        missing.append("'No flags here' isn't a reason: add the smallest flag (a constant off by default plus ?preview=1).")
    return missing


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    text = open(args[0], encoding="utf-8").read()
    missing = check(text, tiny="--tiny" in sys.argv, picked="--picked" in sys.argv)
    if missing:
        for m in missing:
            print("MISSING " + m)
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()

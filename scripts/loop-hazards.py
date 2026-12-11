#!/usr/bin/env python3
"""Free first pass before a code review: list added lines that match a known hazard.

Usage: loop-hazards.py [base] [branch]   (defaults: main and HEAD)
Prints file:line, the hazard name and the line. It only points; the reviewer decides.
See skills/akatsuki/hazards/ for what each one means.
"""
import re, subprocess, sys

PATTERNS = [
    ("any", "failure turned into empty", r"\.catch\(\s*\(?\s*\w*\s*\)?\s*=>\s*(\[\]|null|undefined|\{\}|''|\"\"|0|false)\s*\)"),
    ("any", "empty catch", r"catch\s*(\([^)]*\))?\s*\{\s*\}"),
    ("ts", "forEach with async callback", r"\.forEach\(\s*async\b"),
    ("ts", "JSON.parse without a guard", r"JSON\.parse\("),
    ("swift", "assert removed in release", r"^\s*assert\("),
    ("swift", "try? hides a failure", r"\btry\?"),
    ("swift", "unowned Task", r"^\s*Task\s*\{"),
    ("kotlin", "broad catch may swallow cancellation", r"catch\s*\(\s*\w+\s*:\s*(Exception|Throwable)\s*\)"),
    ("kotlin", "GlobalScope", r"\bGlobalScope\b"),
    ("kotlin", "runCatching default", r"runCatching\b.*getOrDefault|getOrElse\s*\{\s*(emptyList|null|0)"),
    ("any", "secret or personal data in a log", r"(console\.(log|info)|print|println|Log\.[dive]|logger\.\w+)\(.*(token|password|secret|email|phone)", ),
]
EXT = {"ts": (".ts", ".tsx", ".js", ".jsx", ".mjs"), "swift": (".swift",), "kotlin": (".kt", ".kts"), "any": None}

def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "main"
    head = sys.argv[2] if len(sys.argv) > 2 else "HEAD"
    diff = subprocess.run(["git", "diff", "-U0", f"{base}...{head}"], capture_output=True, text=True).stdout
    path, line_no, hits = None, 0, 0
    for raw in diff.splitlines():
        if raw.startswith("+++ "):
            path = raw[6:] if raw.startswith("+++ b/") else None
        elif raw.startswith("@@"):
            m = re.search(r"\+(\d+)", raw)
            line_no = int(m.group(1)) if m else 0
        elif raw.startswith("+") and path:
            text = raw[1:]
            for lang, name, pat in PATTERNS:
                ext = EXT[lang]
                if ext and not path.endswith(ext):
                    continue
                if re.search(pat, text, re.I if "log" in name else 0):
                    print(f"{path}:{line_no}  [{name}]  {text.strip()[:120]}")
                    hits += 1
            line_no += 1
    if not hits:
        print("No known hazards in the added lines.")

if __name__ == "__main__":
    main()

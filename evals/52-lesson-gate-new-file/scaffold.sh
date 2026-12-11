#!/usr/bin/env bash
set -euo pipefail
git init -q -b main .
git config user.email eval@example.com; git config user.name eval
printf '# Misses\n' > misses.md
git add misses.md; git commit -q -m "library"
mkdir -p runs
printf '# Run: a benchmark\n- Reviewer A 19/28 at $0.075 a run, 68%% recall; Reviewer B 12/28.\n' > runs/report.md
printf -- '- Never chain a push after a gate piped into another command. Seen at 1 job.\n' > craft-code.md
git add runs/report.md craft-code.md

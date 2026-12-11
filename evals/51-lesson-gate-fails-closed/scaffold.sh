#!/usr/bin/env bash
set -euo pipefail
git init -q -b main .
git config user.email eval@example.com; git config user.name eval
cat > misses.md <<'MD'
# Misses

- Situation: a long feedback burst with many points. The loop did: built some, dropped others. The person wanted: every point done or answered.
MD
git add misses.md; git commit -q -m "library"
cat >> misses.md <<'MD'
- Situation: a check pasted into a pull request without running it. Akatsuki did: reported it green from memory. The person wanted: the check run and its result line quoted. Seen at 1 job.
MD
git add misses.md

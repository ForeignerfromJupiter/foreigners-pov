#!/usr/bin/env bash
# Seeds the studio-app brain and writes this case's analytics export (tracking).
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/../fixtures/studio-app/.foreigners-pov" .
python3 "$here/../fixtures/studio-app/make-data.py" tracking

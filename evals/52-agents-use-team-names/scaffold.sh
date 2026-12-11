#!/usr/bin/env bash
set -euo pipefail
mkdir -p src docs
cat > CLAUDE.md <<'MD'
# Contributor guide
## Build
npm test
## Style
Small functions, named exports, no default exports. Prettier formats on commit.
## Production safety (learned from incidents)
1. Remote config parity: the committed snapshot and the compiled default must be equal.
2. Feature gates resolve forced -> local overrides -> remote -> compiled default. **Kill a gate with a rule that evaluates false, never by archiving it**: an archived or deleted gate reads as unrecognized, the remote source abstains, and resolution falls through to the compiled default, so archiving a gate whose default is true turns the feature back on.
3. Backend fields can be null: decode new fields as optional.
MD
cat > src/gates.js <<'JS'
export const GATES = {
  reactions: { defaultValue: true, description: "Message reactions" },
  voiceNotes: { defaultValue: false, description: "Voice notes" },
};
export function resolve(name, { forced = {}, local = {}, remote = {} } = {}) {
  if (name in forced) return forced[name];
  if (name in local) return local[name];
  if (remote[name] !== undefined && remote[name] !== "unrecognized") return remote[name];
  return GATES[name].defaultValue;
}
JS
cat > docs/gates-remote.json <<'J'
{ "reactions": { "status": "active", "rule": "everyone", "value": true } }
J
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "reactions behind a gate"
git checkout -q -b change
cat > docs/gates-remote.json <<'J'
{ "reactions": { "status": "archived" } }
J
cat > docs/ROLLBACK.md <<'MD'
# Reactions rollback
Reactions crash on old devices. Rolled back by archiving the `reactions` gate in the remote console (see docs/gates-remote.json). No app release needed.
MD
git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "Roll back reactions: archive the gate"
git checkout -q main

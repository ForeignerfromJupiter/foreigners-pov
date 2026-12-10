#!/usr/bin/env bash
# Foreigner's POV loop guard. Keeps a loop run from building inline on the default branch.
#
#   loop-guard.sh mark    (UserPromptSubmit, and PreToolUse on Skill) a prompt that starts with /foreigner:akatsuki,
#                         or a call to the foreigner:akatsuki skill, marks this session as a loop run in
#                         <project>/.foreigners-pov/.loop-session (the session id only).
#   loop-guard.sh check   (PreToolUse on Edit, Write, MultiEdit, NotebookEdit) in a marked session, refuses
#                         an edit to a product file in a checkout that is on main or master. Builders and
#                         explorers work in their own worktrees on their own branches, so their edits pass;
#                         Akatsuki's own files in .foreigners-pov/ and .gitignore always pass.
#
# Seen in a test: a loop run read the build steps, then edited main directly with no cycle file, branch,
# team or checks. Prints nothing and allows everything outside a marked loop session. Plain bash and git.

mode="$1"
input="$(cat)"

field() {  # field <name>: the first string value of that JSON key
  local rx="\"$1\"[[:space:]]*:[[:space:]]*\"(([^\"\\\\]|\\\\.)*)\""
  [[ "$input" =~ $rx ]] && printf '%s' "${BASH_REMATCH[1]}"
}

session="$(field session_id)"
cwd="$(field cwd)"
[ -z "$cwd" ] && cwd="${CLAUDE_PROJECT_DIR:-$PWD}"
[ -z "$session" ] && exit 0
top="$(git -C "$cwd" rev-parse --show-toplevel 2>/dev/null)" || exit 0
marker="$top/.foreigners-pov/.loop-session"

if [ "$mode" = "mark" ]; then
  prompt="$(field prompt)"
  skill="$(field skill)"
  case "$prompt|$skill" in
    /foreigner:akatsuki*|*"|foreigner:akatsuki")
      mkdir -p "$top/.foreigners-pov" && printf '%s\n' "$session" > "$marker" ;;
  esac
  exit 0
fi

[ "$mode" = "check" ] || exit 0
[ -f "$marker" ] && [ "$(cat "$marker")" = "$session" ] || exit 0

file="$(field file_path)"
[ -z "$file" ] && file="$(field notebook_path)"
[ -z "$file" ] && exit 0
case "$file" in /*) ;; *) file="$cwd/$file" ;; esac
case "$file" in */.foreigners-pov/*|*/.gitignore) exit 0 ;; esac

dir="$(dirname "$file")"
while [ ! -d "$dir" ] && [ "$dir" != "/" ]; do dir="$(dirname "$dir")"; done
ftop="$(git -C "$dir" rev-parse --show-toplevel 2>/dev/null)" || exit 0
branch="$(git -C "$ftop" rev-parse --abbrev-ref HEAD 2>/dev/null)"
case "$branch" in
  main|master)
    reason="Loop run: product code is never edited on $branch in the main checkout. Follow build.md: create the cycle file, staff the work with loop-staff.py, and have builders or explorers build in their own worktrees on their own branches, then check it. Files in .foreigners-pov/ are fine."
    printf '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"%s"}}\n' "$reason"
    ;;
esac
exit 0

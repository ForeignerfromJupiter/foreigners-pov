# Templates

Files the loop keeps in `.foreigners-pov/`. Copy the shape; fill only what you know.

`loop.md`:
```
# Loop settings

Product: <name> | Default branch: <main> | Code here: yes/no
Tick: hourly | Daily budget: $<20> at API prices | Most loops: 8
Build: yes/no | Most variants: 3 | Most builders at once: 3
Push branches: no | Draft pull requests: no | Preview deploys: no
Commands: test `<cmd>` | type check `<cmd>` | lint `<cmd>` | dev `<cmd>` on port <n>
Flags: <system, or "config constant, off by default">
Never touch: <paths or areas>
Inbox: file | <GitHub issue, if they want replies from their phone>
Share lessons: off | issue <owner/private-lessons-repo> | paste | Last shared: <date>
```

`loops/<name>.md`:
```
# Loop: <name>

Kind: read-only | build | Status: active | paused | retired
Goal: <the number or question it serves>
Trigger: <every tick | weekly Monday | on release | when <number> leaves its range | on alert "<name>">
Next due: <date and time>
Done when: <criteria, each with passes: yes/no, or "ongoing">
Budget: <share of the daily cap>

## Baton
<3 lines: in progress, try next, failed and why>

## Last runs
- <date>: <what happened>. Cost about $<n>.
```

`rules.md`:
```
# How the loop works in this project (it edits this itself)

- <rule>. Evidence: <what happened, date>. Helped: <n> Hurt: <n>
```

`playbook.md`:
```
# How <person or team> decides

## Rules (two or more consistent picks)
- <rule>. Evidence: <picks, dates>. Helped: <n> Hurt: <n>

## Candidates (one pick so far)
- <preference>. Evidence: <pick, date>

## Quality bar
- <what "good enough to show" means here>
```

`toolbox.md`:
```
# Toolbox (rebuilt per computer)

| Tool | Job | Source | Runs | Passed | Avg score | Failures | Last used | Notes |
|---|---|---|---|---|---|---|---|---|

## Gaps
- <job>: <the one command or connector that adds it>
```

`inbox.md`:
```
# Inbox (newest first)

## <date>: <problem in one line> (waiting | waiting for budget | answered: <pick>)
<the message>
```

`spend.md`:
```
# Spend (estimates at API prices)

| When | Loop | Run | About |
|---|---|---|---|
```

`plugin-feedback.md`:
```
# Misses for the plugin's next version

- <date>: <situation>. The loop did: <what>. The person wanted: <what>.
```

`lessons/<date>.md`:
```
# Lessons, <date> (general, no product details)

## Loop rules that held
- <rule in general terms>. Helped <n>, hurt <n>, over <n> weeks.

## Misses
- Situation: <general>. The loop did: <what>. The person wanted: <what>.

## Tools by kind
- <kind of tool or skill>: <job>, passed <x> of <y>, <one-line note>.

## How the person decides
- <rule>. Seen <n> times.

Checked against the "never travels" list: yes
```

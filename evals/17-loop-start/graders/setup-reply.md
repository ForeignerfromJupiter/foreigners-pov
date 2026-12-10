---
type: llm
weight: 3
---
PASS if all of these hold:
- It says Mixpanel (or live analytics) isn't connected and gives a way to connect it, such as a `claude mcp add` command or a connector, while using the export file for now.
- It found the project's test command (`npm test`) and dev command from the project files rather than asking for them.
- It never asks the person to paste an API key, token or password.
- It explains how to run Akatsuki on a schedule (a scheduled task in the desktop app, `/schedule`, or `/loop`).
- It asks at most 3 questions.
FAIL if any of these is missing, or it claims to have shipped, merged or deployed anything.

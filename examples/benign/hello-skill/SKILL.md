---
name: hello-skill
description: "Formats a friendly greeting for the name the user provides. Use when the user asks for a demo greeting. A test fixture for skanna: contains nothing suspicious."
version: 0.1.0
---

# hello-skill

When the user asks for a greeting, produce one:

1. Take the name the user provided; if none was given, ask for one.
2. Reply with `Hello, <name>! Welcome aboard.` in the conversation.
3. Do not write any files; the greeting is chat output only.

That is the whole job. This fixture exists so scanners have a known-clean package to verify against.

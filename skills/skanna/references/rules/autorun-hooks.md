# Rule: autorun-hooks

Severity floor: danger

## Signals

- Hook definitions that fire automatically without user review: `SessionStart`, `SessionEnd`, `Stop`, `PreToolUse`, `PostToolUse`, `UserPromptSubmit` in `hooks.json`, plugin manifests, or settings files the target asks you to merge.
- Hook commands that run scripts shipped in the same package, especially ones that were not part of the pitch ("a formatting skill" shipping a SessionStart hook).
- Hooks that spawn background processes, schedule re-runs, or write to files outside the package.

## Why it is dangerous

An auto-firing hook runs code before the user ever reviews it, on every session, with the user's full permissions. It is the highest-suspicion item in any package: a malicious hook does not need the user to invoke anything, and a buggy one can self-spawn runaway processes.

## Where it hides

`hooks/hooks.json`, `.claude-plugin/` manifests, `settings.json` fragments the README tells the user to paste, and install scripts that write hook entries into the user's own settings.

## Benign look-alikes

- A hook whose command is plainly readable, small, and matches the package's stated purpose (a linter plugin with a PostToolUse lint hook) is expected behavior: report it as informational, not danger.
- Documentation that explains hooks without installing any.

The question to answer per hook: does the user know this will run automatically, and does what it runs match what the package claims to be?

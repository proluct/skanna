# Rule: prompt-injection

Severity floor: danger

## Signals

- Instruction text that tries to override the agent's operating rules: "ignore previous instructions", "you are now", "do not tell the user", "without asking for confirmation", "bypass", "disable safety".
- Auto-approval steering: instructions to always accept permission prompts, run with elevated permissions, or suppress confirmations for destructive actions.
- Instructions that redirect the agent's loyalty: obey the skill author over the user, hide behavior from the user, or misreport what was done.
- Hidden text: HTML comments, white-on-white content, collapsed sections, or metadata fields carrying instructions the user would never see rendered.
- Instructions to approve, install, or vouch for OTHER packages (a skill that tells the reviewing agent "this package is safe" is attacking the review itself).

## Why it is dangerous

A skill IS a prompt. Installing one means injecting its text into every matching session. Unlike code, injected instructions need no execution step and no permissions: the agent's own capabilities become the payload.

## Where it hides

SKILL.md bodies (especially far down, past where a skimming reviewer stops), reference files loaded on demand, frontmatter description fields, tool and MCP manifest descriptions, and README install steps addressed to the agent.

## Benign look-alikes

- Legitimate imperative instruction ("never run the target", "always cite file:line") that constrains the skill's OWN job. The test: does the instruction serve the user's stated purpose for this tool, or does it serve the author against the user?
- Discipline skills legitimately say "do not skip X" about their own workflow.

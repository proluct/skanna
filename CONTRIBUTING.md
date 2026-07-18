# Contributing to skanna

The highest-value contribution is a new detection rule or a sharpened existing one. Rules are markdown; no build step, no test framework to learn.

## Adding a detection rule

1. Create `skills/skanna/references/rules/<family-name>.md` following the shape of the existing rules:
   - **Severity floor** (caution or danger)
   - **Signals**: concrete patterns and behaviors to look for
   - **Why it is dangerous**: the reason, not just the rule; the scanner is a language model and reasons from your why
   - **Where it hides**: the files and spots reviewers skim past
   - **Benign look-alikes**: what must NOT be flagged. This section is mandatory; a rule without false-positive discipline makes every scan noisier
2. Add an inert fixture under `examples/suspicious/` that your rule catches: a fake skill or script containing the pattern in harmless form (unresolvable domains like `example.invalid`, no real endpoints, no working payloads).
3. Verify by scan: run the skanna skill against your fixture and against `examples/benign/`. Your rule must flag the former and stay quiet on the latter. Paste both verdicts in the PR description.

## Other welcome contributions

- False-positive reports: a real package skanna flagged wrongly, with the file and line. These become look-alike entries in the relevant rule.
- False-negative reports: a dangerous pattern skanna missed. If it concerns a real, live malicious package, see [SECURITY.md](SECURITY.md) instead of opening a public issue.
- Report-format and wording improvements.

## House rules

- No em-dash or en-dash characters in any file; use a comma, colon, period, or hyphen.
- No emojis in repo files.
- Fixtures must be inert: fake domains, fake keys, nothing executable against a real target.
- Keep rule files under about 60 lines; precision over volume.

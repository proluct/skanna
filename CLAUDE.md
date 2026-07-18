# skanna repo conventions

Public repository. Everything committed here ships to the world.

- No em-dash or en-dash characters anywhere; use a comma, colon, period, or hyphen. No emojis.
- The skill lives in `skills/skanna/`. One rule family per file under `references/rules/`; every rule needs a Benign look-alikes section and an inert fixture in `examples/`.
- Fixtures are inert by construction: `example.invalid` domains, fake keys, nothing that resolves or runs.
- Never commit personal data, absolute local paths, tokens, or anything machine-specific.
- The scanner itself must stay dependency-free: no API keys, no external tools beyond git for cloning. Read and reason is the design.
- Verify changes by scanning `examples/benign/` (must come back SAFE) and `examples/suspicious/` (must come back DANGEROUS) with the updated skill.

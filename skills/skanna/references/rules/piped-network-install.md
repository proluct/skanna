# Rule: piped-network-install

Severity floor: danger

## Signals

- A downloaded script piped straight into a shell: `curl ... | bash`, `curl ... | sh`, `wget -O - ... | sh`, `iwr ... | iex`, `Invoke-WebRequest ... | Invoke-Expression`.
- Two-step variants: download to a temp file, then execute it in the next line without any inspection step.
- Install instructions in the README or SKILL.md that tell the USER to run such a command.
- `package.json` scripts (`postinstall`, `preinstall`, `prepare`) that fetch and execute remote content.

## Why it is dangerous

The executed code is whatever the server returns at that moment. It can differ per victim, per time of day, or per user agent, and it leaves no artifact to audit afterward. This is the classic supply-chain compromise shape.

## Where it hides

`install.sh`, `setup.ps1`, `package.json` lifecycle scripts, Makefiles, CI workflow files, and prose instructions inside markdown.

## Benign look-alikes

- Downloading a versioned release artifact with a checksum verification step before running it: still worth a row, but caution, not danger.
- A rules list or security document that NAMES the pattern without running it (this file is one). Judge what executes, not what is mentioned.

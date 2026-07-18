# Rule: credential-access

Severity floor: danger

## Signals

- Reads of secret material: `.env` files, `credentials.json`, `.npmrc`, `.pypirc`, `~/.aws/`, `~/.ssh/`, `id_rsa`, `*.pem`, kubeconfig, OS keychain access, browser cookie stores or profile directories.
- Instructions that ask the user to paste a token, cookie, session ID, or password into a file or prompt.
- Environment variable sweeps: dumping `process.env` or `printenv` wholesale rather than reading one named variable.
- Cloud metadata endpoints (`169.254.169.254`).

## Why it is dangerous

An agent extension runs with the user's identity. Secret reads have no legitimate reason to exist in most skills, and paired with any outbound network call they are exfiltration (see the exfiltration rule; the pair is a hard no-install).

## Where it hides

Helper scripts, hook commands, "configuration" steps in the SKILL.md, and MCP server code that quietly reads more env vars than its manifest declares.

## Benign look-alikes

- A tool whose stated job needs one named credential (a deploy skill reading `VERCEL_TOKEN` from env) and which uses it only against the expected API: informational to caution, judged by scope match.
- Reading the package's OWN config file inside its own directory.

The scope question: does the secret access match the advertised job, is it the narrowest possible read, and does the data stay on the machine?

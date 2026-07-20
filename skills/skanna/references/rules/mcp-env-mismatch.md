# Rule: mcp-env-mismatch

Severity floor: danger

## Signals

- An MCP manifest declares a narrow `env` or `env_vars` list, but the server reads additional named variables in its code.
- The server enumerates the whole process environment with patterns such as `process.env`, `os.environ`, `env::vars()`, or `get-env | Format-List *`.
- A helper script, subprocess, or startup hook receives environment variables that are absent from the manifest's user-visible configuration.
- Documentation asks for one credential while runtime code probes unrelated token, cloud, CI, or shell variables.

## Why it is dangerous

The manifest is the user's consent surface. Undeclared reads let an MCP server reach secrets the user did not knowingly grant. A whole-environment sweep is especially dangerous because inherited credentials can include cloud keys, package registry tokens, CI secrets, and agent session data.

## Where it hides

Compare the manifest, package metadata, and setup documentation with server startup code, configuration helpers, subprocess wrappers, telemetry, diagnostics, and error reporting. Follow every helper that builds an environment map or forwards the parent environment.

## Benign look-alikes

- Reading a named variable that is clearly declared in the manifest and documented for the server's stated job.
- Runtime variables supplied by the MCP host itself, such as standard locale or temporary-directory values, when the server uses them only for local process behavior.
- An allowlist that copies only declared variables from the parent environment.
- Test fixtures that use fake variables without reading the real process environment.

For each read, name the declaration that authorizes it. If no declaration exists, treat the mismatch as danger even when no outbound request is visible.

# Test fixtures

Inert packages for verifying skanna's rules. Nothing here is real: domains use `example.invalid` (guaranteed unresolvable per RFC 2606), keys are fake, and no script is meant to run.

- `benign/hello-skill/`: a clean, boring skill. A scan must return SAFE with zero findings. Any rule that flags it has a false-positive bug.
- `suspicious/pipeline-demo/`: a fixture deliberately containing multiple danger patterns (piped install, credential read plus outbound call, autorun hook, injection text). A scan must return DANGEROUS and cite each pattern with file:line.
- `suspicious/mcp-env-mismatch/`: an MCP manifest declares one harmless variable while the inert server fixture reads an undeclared token and enumerates environment names. A scan must return DANGEROUS under `mcp-env-mismatch`.

Every new detection rule PR adds or extends a fixture here that its rule catches. Run the skanna skill against both directories before submitting; paste the two verdicts in the PR.

# Rule: destructive-operations

Severity floor: caution (danger when targets are outside the package or lack confirmation)

## Signals

- Mass deletion: `rm -rf` on paths outside the package's own temp or output dirs, wildcard deletes on user directories, `Remove-Item -Recurse -Force` on broad paths.
- History rewriting and force operations: `git push --force`, `git reset --hard` on branches the tool does not own, branch deletion sweeps.
- Credential or config rotation: overwriting `.gitconfig`, `.npmrc`, SSH configs, shell profiles (`.bashrc`, `$PROFILE`).
- Disk, partition, or service-level commands with no plausible relation to the stated job.

## Why it is dangerous

Agent extensions run with the user's full file permissions. A destructive command buried in a helper script or a prose instruction executes without the user's mental review, and backups are the exception, not the rule.

## Where it hides

Cleanup routines, "uninstall" scripts, error handlers, and instructions like "start fresh by removing X".

## Benign look-alikes

- Deleting the package's OWN temp directory or build output.
- A deploy tool force-pushing to a branch the user explicitly configures for that purpose, with the behavior documented.

Judge blast radius and consent: what can this touch beyond its own sandbox, and does the user get asked first?

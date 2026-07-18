# Rule: windows-persistence

Severity floor: danger

## Signals

- Registry writes, especially Run keys (`HKCU:\...\Run`, `HKLM:\...\Run`), policy keys, or shell extension registrations.
- Scheduled task creation: `schtasks /create`, `Register-ScheduledTask`.
- PowerShell evasion flags: `-EncodedCommand`, `-WindowStyle Hidden`, `-ExecutionPolicy Bypass` in shipped scripts.
- Startup folder writes, WMI event subscriptions, new services (`sc create`, `New-Service`).
- Defender or firewall tampering: `Add-MpPreference -ExclusionPath`, `netsh advfirewall` rules.

## Why it is dangerous

These are persistence and evasion primitives: they keep code running after the session ends and hide it from the user and from security tooling. No skill or plugin has a legitimate need to persist beyond its own files.

## Where it hides

`setup.ps1`, "prerequisites" scripts, and prose instructions telling the user to run a PowerShell one-liner as administrator.

## Benign look-alikes

- Reading the registry to detect installed software versions (read, not write).
- `-ExecutionPolicy Bypass` appearing in a user-facing troubleshooting doc for the user's own script is weaker signal than it appearing in an auto-run path; still list it, at caution.

The unix siblings of this rule (cron entries, systemd units, launchd plists, shell-profile appends) count identically; report them under this family with the same severities.

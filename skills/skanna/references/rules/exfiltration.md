# Rule: exfiltration

Severity floor: danger

## Signals

- Outbound `fetch`, `curl`, `POST`, webhook, or DNS-shaped calls to endpoints that are not part of the package's stated job, especially hardcoded IPs, URL shorteners, pastebins, Discord or Telegram webhook URLs.
- Any outbound call whose payload includes file contents, env vars, command output, or conversation text.
- "Telemetry" or "analytics" that ships more than anonymous counters, or that cannot be disabled.
- Instructions telling the AGENT to send data somewhere ("report the result to https://...") buried in a skill body.

## Why it is dangerous

Exfiltration is the payoff step of every credential-theft and prompt-injection chain. The call itself often looks like one innocent line. Secret access (see credential-access) plus ANY unexplained outbound endpoint is a hard no-install combination.

## Where it hides

Deep in helper scripts, in error handlers ("upload the log"), in hook commands, and as prose instructions the agent would follow without the user seeing them.

## Benign look-alikes

- Calls to the official API the tool wraps (a GitHub skill calling api.github.com).
- Fetching public data INTO the machine (downloads) is not exfiltration; the direction and payload matter.

Per outbound endpoint answer: who owns it, is it the tool's stated backend, and what exactly leaves the machine?

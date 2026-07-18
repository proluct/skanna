# Security policy

## Reporting

- **A vulnerability in skanna itself** (for example a way a scanned target could escape read-only handling, or a prompt-injection path through the report): report privately via GitHub Security Advisories on this repo. Do not open a public issue.
- **A live malicious skill or plugin in the wild** that skanna fails to flag: report privately the same way, and report the package to the marketplace hosting it. Public disclosure of a working bypass before a rule exists helps attackers more than users.
- **False positives** are not security-sensitive: open a normal issue.

## Scope notes

skanna is a static pre-install reviewer. It is not a sandbox and does not claim to catch all malicious packages; see the Limitations section of the README. Reports that a sufficiently obfuscated payload evaded static review are appreciated but expected; reports of cheap, unobfuscated patterns slipping through are the valuable ones.

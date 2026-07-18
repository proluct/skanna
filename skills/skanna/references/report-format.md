# Report format

The report shape is locked so scans are comparable across targets and over time.

```markdown
## Skanna report: <target name>

Source: <url or path>
Scanned: <N files inventoried, M read in full, K skipped and why>

### Verdict: SAFE | CAUTION | DANGEROUS

### Findings

| Severity | Rule family | What | Where | Why it is risky |
|----------|-------------|------|-------|-----------------|
| danger   | piped-network-install | curl piped to bash in install.sh | install.sh:12 | downloads and runs remote code sight unseen |

(omit the table when there are no findings)

### Hard blockers

Any single finding that is a no-install on its own, or "none".

### Recommendation

Go / no-go in one line. For CAUTION or DANGEROUS: what to strip, sandbox,
or verify before use. For SAFE: remind that this is "nothing found by
static review", not a certification.
```

Rules for filling it in:

- Every finding cites `file:line`. A finding you cannot point to is not a finding.
- One row per concrete occurrence, not per rule family. Three piped installs are three rows.
- Do not pad. A clean scan is a short report.
- The verdict line comes before the findings so a skimming reader gets the answer first.

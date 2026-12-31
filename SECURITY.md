# Security policy

Report vulnerabilities privately through GitHub if available; do not attach customer captures, device configurations, credentials or private addresses to public issues.

## Trust boundaries

- Static browser computation is local; no telemetry, uploads or remote requests.
- Files are untrusted; size limits, strict parsing and textContent rendering prevent code execution from imported values.
- Local command-line tools act on explicitly specified files only. NOC probes loopback only. No privileged operations are invoked.
- Synthetic examples use fictional data. Imported captures/configurations may contain sensitive metadata; keep them local.

No devices are modified; local file transaction only, not SSH or vendor-specific configuration.

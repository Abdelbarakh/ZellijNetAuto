# Architecture — ZellijNetAuto

Compare desired and observed structured interface state; plan changes and apply/rollback a local configuration file.

```mermaid
flowchart LR
 U[User] --> W[Browser UI]
 U --> C[Node CLI]
 W --> V[Validated input]
 C --> V
 V --> E[Deterministic engine]
 E --> R[Evidence and results]
```

## Decisions
A shared ES module avoids browser/CLI algorithm drift. Static Pages hosts only application assets, never user data. Runtime dependencies are intentionally absent in v0.1.0.

## Limits
No devices are modified; local file transaction only, not SSH or vendor-specific configuration.

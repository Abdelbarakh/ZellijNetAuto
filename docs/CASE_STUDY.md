# Engineering case study — ZellijNetAuto

## Problem
Compare desired and observed structured interface state; plan changes and apply/rollback a local configuration file.

## Implementation
Shared Node/browser engine, input validation, evidence table, responsive UI, automated contract and regression checks.

## Reproduce
`npm ci && npm run build && npm test`; see [architecture](ARCHITECTURE.md) and [runbook](RUNBOOK.md).

## Evidence and limits
Local: four Node tests passed, including functional and invalid-input cases; Chromium passed four viewport/theme combinations × 11 locales. See the linked Actions run for independent CI status; no benchmark or production claim is made. No devices are modified; local file transaction only, not SSH or vendor-specific configuration.

# Runbook

Node 24; `npm ci`, `npm run build`, `npm test`. Launch browser with `python -m http.server 8080 --bind 127.0.0.1 --directory web`.

Run CLI: `node app/cli.mjs fixtures/sample.json`. Invalid input exits 2. Reset restores the synthetic fixture; import never transmits data.

No devices are modified; local file transaction only, not SSH or vendor-specific configuration.

## Local file transaction

Copy fixtures/current.json to local-state.json, then:

```bash
node app/transaction.mjs apply local-state.json fixtures/desired.json
node app/transaction.mjs rollback local-state.json
```
The transaction creates an exclusive backup, writes a replacement atomically, and refuses a concurrent lock. Use only a private lab directory; a crash can leave a lock or backup requiring manual inspection. This is not a switch configuration deployment.

<div align="center">
<img src="assets/logo.svg" width="100" alt="ZellijNetAuto logo">
<h1>ZellijNetAuto</h1>
<p>Compare desired and observed structured interface state; plan changes and apply/rollback a local configuration file.</p>
<p>Independent engineering lab · Zellij Studio · Abdelbarakh</p>
<p><a href="https://abdelbarakh.github.io/ZellijNetAuto/">Live application</a> · <a href="https://abdelbarakh.github.io/case-studies/zellijnetauto/">Engineering case study</a></p>
<a href="https://github.com/Abdelbarakh/ZellijNetAuto/actions/workflows/ci.yml"><img alt="Engineering quality" src="https://github.com/Abdelbarakh/ZellijNetAuto/actions/workflows/ci.yml/badge.svg"></a>
<img alt="Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-blue">
</div>

[Engineering quality](https://github.com/Abdelbarakh/ZellijNetAuto/actions) · [Architecture](docs/ARCHITECTURE.md) · [Security](SECURITY.md) · [Case study](docs/CASE_STUDY.md) · [Runbook](docs/RUNBOOK.md) · [License](LICENSE)

## Application
![Actual browser capture of synthetic sample](assets/preview.png)

Compare desired and observed structured interface state; plan changes and apply/rollback a local configuration file. The same engine runs in Node.js and the browser. 11-language navigation and Arabic RTL, responsive desktop/mobile layouts, light/dark mode. Technical labels and descriptions remain English.

## Quick install
| Platform | Runtime |
|---|---|
| Web · Android · iOS | Responsive website |
| Windows · Linux · macOS | Node.js CLI or browser |
No native mobile package or store release is claimed.

```bash
npm ci
npm run build
npm test
node app/cli.mjs fixtures/sample.json
python -m http.server 8080 --bind 127.0.0.1 --directory web
```

Open http://localhost:8080/. 

## Architecture
```mermaid
flowchart LR
 A[Browser or CLI] --> B[Validate input]
 B --> C[Analysis engine]
 C --> D[Result and evidence]
```

## CI/CD flow
```mermaid
flowchart LR
 A[Commit] --> B[Node dependency install]
 B --> C[Syntax and unit tests]
 C --> D[Chromium desktop and mobile]
 D --> E[Studio Pages deployment]
```

## Verified results and limitations
Local Node.js 24: 4/4 tests passed; npm ci and build passed. Chromium verified 4 viewport/theme combinations × 11 navigation locales, import, reset, invalid data and theme. Inspect Actions for independent CI results. No devices are modified; local file transaction only, not SSH or vendor-specific configuration.


## Local file transaction

Copy fixtures/current.json to local-state.json, then:

```bash
node app/transaction.mjs apply local-state.json fixtures/desired.json
node app/transaction.mjs rollback local-state.json
```
The transaction creates an exclusive backup, writes a replacement atomically, and refuses a concurrent lock. Use only a private lab directory; a crash can leave a lock or backup requiring manual inspection. This is not a switch configuration deployment.

## License
Apache-2.0. See LICENSE. All committed fixtures are synthetic.

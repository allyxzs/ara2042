# ARA 2042 · AI Agent Workflow Designer

[Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Draw the workflow, keep the checkpoints.**

A local-first ARA agent. It runs only on your machine, with zero dependencies and no external network.

## What it does

Design local AI-agent workflows and score each flow on automation, human checkpoints, tool safety and complexity before you build it.

## How scoring works

Each item is scored 0–100 as a weighted mean of its four metrics (inverted metrics count as `100 − value`). Bands: ≥80 excellent, ≥65 good, ≥50 watch, below that critical. Any metric whose effective value is under 40 is flagged.

Automation 25%, Checkpoints 30%, Tool safety 25%, Complexity 20% (inv.).

## Demo (deterministic, offline)

`./bin/ara2042 demo` — fixed fictional data, same output every run:

| Workflows | Automation | Checkpoints | Tool safety | Complexity | Score | Band |
|---|---|---|---|---|---|---|
| Inbox Triage | 78 | 85 | 90 | 44 | **78.7** | Good |
| Repo Publisher | 66 | 92 | 74 | 61 | **70.4** | Good |
| Research Sweep | 84 | 58 | 69 | 72 | **61.3** | Watch |
| Invoice Parser | 71 | 80 | 88 | 38 | **76.2** | Good |
| Deploy Watcher | 59 | 95 | 82 | 55 | **72.8** | Good |
| Data Janitor | 88 | 47 | 63 | 67 | **58.5** | Watch |

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

```sh
./bin/ara2042 demo
./bin/ara2042 design exemplo/items.json
./bin/ara2042 grafico assets/grafico.svg
./bin/ara2042 serve          # http://127.0.0.1:20420
./bin/ara2042 --version
```

The web interface is trilingual (EN/PT/ES) with a visible selector; English is
the default and your choice is saved in `localStorage`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2042","porta":20420}`
- `GET /api/demo` → scored demo items as JSON
- `POST /api/design` with `{"items":[{"name":"…", …metrics 0–100}]}` → scored result

## Tests

```sh
make check   # tests (incl. EN/PT/ES i18n) + deterministic chart diff + demo + example
```

## Privacy

The server binds only to `127.0.0.1`. No account, no telemetry, no CDN, no external requests: your inputs never leave this machine.

## Honest limits

Honest limits: scores come only from your estimates. This designer does not run agents, call models or verify that a workflow is safe in production; the demo flows are fictional.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).

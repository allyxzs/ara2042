# ARA 2042 · Designer de Fluxos de Agentes de IA

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Desenhe o fluxo, mantenha os checkpoints.**

Um agente ARA local-first. Roda só na sua máquina, com zero dependências e sem rede externa.

## O que faz

Desenhe fluxos locais de agentes de IA e pontue cada fluxo em automação, checkpoints humanos, segurança de ferramentas e complexidade antes de construir.

## Como funciona a pontuação

Cada item recebe 0–100 como média ponderada das quatro métricas (métricas invertidas contam como `100 − valor`). Faixas: ≥80 excelente, ≥65 bom, ≥50 atenção, abaixo disso crítico. Qualquer métrica com valor efetivo abaixo de 40 é sinalizada.

Automação 25%, Checkpoints 30%, Segurança de ferramentas 25%, Complexidade 20% (inv.).

## Demo (determinística, offline)

`./bin/ara2042 demo` — fixed fictional data, same output every run:

| Fluxos | Automação | Checkpoints | Segurança de ferramentas | Complexidade | Score | Band |
|---|---|---|---|---|---|---|
| Inbox Triage | 78 | 85 | 90 | 44 | **78.7** | Bom |
| Repo Publisher | 66 | 92 | 74 | 61 | **70.4** | Bom |
| Research Sweep | 84 | 58 | 69 | 72 | **61.3** | Atenção |
| Invoice Parser | 71 | 80 | 88 | 38 | **76.2** | Bom |
| Deploy Watcher | 59 | 95 | 82 | 55 | **72.8** | Bom |
| Data Janitor | 88 | 47 | 63 | 67 | **58.5** | Atenção |

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

```sh
make check   # tests (incl. EN/PT/ES i18n) + deterministic chart diff + demo + example
```

## Privacidade

O servidor escuta só em `127.0.0.1`. Sem conta, sem telemetria, sem CDN, sem requisições externas: suas entradas nunca saem desta máquina.

## Limites honestos

Limites honestos: as pontuações vêm só das suas estimativas. Este designer não executa agentes, não chama modelos nem verifica se um fluxo é seguro em produção; os fluxos da demo são fictícios.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).

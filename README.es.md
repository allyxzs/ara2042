# ARA 2042 · Diseñador de Flujos de Agentes de IA

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Dibuja el flujo, mantén los puntos de control.**

Un agente ARA local-first. Se ejecuta solo en tu máquina, con cero dependencias y sin red externa.

## Qué hace

Diseña flujos locales de agentes de IA y puntúa cada flujo en automatización, puntos de control humanos, seguridad de herramientas y complejidad antes de construirlo.

## Cómo funciona la puntuación

Cada elemento recibe 0–100 como media ponderada de sus cuatro métricas (las invertidas cuentan como `100 − valor`). Bandas: ≥80 excelente, ≥65 bueno, ≥50 atención, por debajo crítico. Toda métrica con valor efectivo bajo 40 se marca.

Automatización 25%, Puntos de control 30%, Seguridad de herramientas 25%, Complejidad 20% (inv.).

## Demo (determinista, sin conexión)

`./bin/ara2042 demo` — fixed fictional data, same output every run:

| Flujos | Automatización | Puntos de control | Seguridad de herramientas | Complejidad | Score | Band |
|---|---|---|---|---|---|---|
| Inbox Triage | 78 | 85 | 90 | 44 | **78.7** | Bueno |
| Repo Publisher | 66 | 92 | 74 | 61 | **70.4** | Bueno |
| Research Sweep | 84 | 58 | 69 | 72 | **61.3** | Atención |
| Invoice Parser | 71 | 80 | 88 | 38 | **76.2** | Bueno |
| Deploy Watcher | 59 | 95 | 82 | 55 | **72.8** | Bueno |
| Data Janitor | 88 | 47 | 63 | 67 | **58.5** | Atención |

## Captura de pantalla

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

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

## Pruebas

```sh
make check   # tests (incl. EN/PT/ES i18n) + deterministic chart diff + demo + example
```

## Privacidad

El servidor escucha solo en `127.0.0.1`. Sin cuenta, sin telemetría, sin CDN, sin solicitudes externas: tus entradas nunca salen de esta máquina.

## Límites honestos

Límites honestos: las puntuaciones vienen solo de tus estimaciones. Este diseñador no ejecuta agentes, no llama modelos ni verifica que un flujo sea seguro en producción; los flujos de la demo son ficticios.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).

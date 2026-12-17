<p align="center"><img src="assets/demo.gif" alt="ARA 1390 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1390 logo" width="120"></p>

# ARA 1390 — Curador de Futuros Posibles

**Una vitrina cian de escenarios: selecciona una cartera equilibrada de futuros posibles.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1390/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1390 selecciona y contextualiza acervos de futuros posibles: cada escenario recibe nota de prioridad (impacto esperado, impacto, brecha de preparación), una postura (actuar ya / preparar / observar) y el curador elige una cartera diversa en temas de hasta cuatro escenarios para la vitrina.

- Trilingual interface EN (default) / PT / ES with selector and saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself
- Local and private: `127.0.0.1:13900` only, standard library only

## Interfaz

![ARA 1390](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1390 demo
./bin/ara1390 curate exemplo/cenarios.json
./bin/ara1390 grafico assets/grafico.svg
./bin/ara1390 serve   # http://127.0.0.1:13900
make check
```

## Demo determinista

```text
ARA 1390 — Possible Futures Curator (demo, 2026-12-17)
- * AI tutors for all            priority  71.7 act_now  education · 5y · p=0.80
- * Water reuse everywhere       priority  61.2 act_now  water · 12y · p=0.50
- * 15-minute neighborhoods      priority  58.4 act_now  cities · 10y · p=0.65
- * Local food webs              priority  46.7 prepare  food · 8y · p=0.55
-   Orbital debris cleanup       priority  40.1 prepare  space · 15y · p=0.30
-   Four-day workweek            priority  39.8 prepare  work · 6y · p=0.45
6 scenarios · 4 in showcase · 6 themes · mean expected 41.2
```

## Entrada de ejemplo

Ver [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1390","porta":13900}` |
| GET | `/api/demo` | resultado determinista de la demo |
| POST | `/api/curate` | análisis principal (cuerpo JSON como el ejemplo) |

## Pruebas

```bash
make check
```

Las pruebas cubren la puntuación central, los endpoints health/demo de la API, la página trilingüe (diccionarios EN/PT/ES con claves idénticas, selector, preferencia guardada, inglés por defecto) y los tres READMEs enlazándose.

## Privacidad

Corre solo en `127.0.0.1:13900`. Sin red externa, sin CDN, sin telemetría; tus datos nunca salen de tu máquina.

## Límites honestos

Límites honestos: ayuda local de curaduría a partir de probabilidades e impactos que aportas. No predice el futuro y no sustituye asesoría profesional de prospectiva, riesgo o inversión.

## Licencia

MIT © 2026 allyxzs

<p align="center"><img src="assets/demo.gif" alt="ARA 1390 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1390 logo" width="120"></p>

# ARA 1390 — Curador de Futuros Possíveis

**Uma vitrine ciano de cenários: selecione um portfólio equilibrado de futuros possíveis.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1390/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1390 seleciona e contextualiza acervos de futuros possíveis: cada cenário recebe nota de prioridade (impacto esperado, impacto, lacuna de prontidão), uma postura (agir já / preparar / observar) e o curador escolhe um portfólio diverso em temas de até quatro cenários para a vitrine.

- Trilingual interface EN (default) / PT / ES with selector and saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself
- Local and private: `127.0.0.1:13900` only, standard library only

## Interface

![ARA 1390](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1390 demo
./bin/ara1390 curate exemplo/cenarios.json
./bin/ara1390 grafico assets/grafico.svg
./bin/ara1390 serve   # http://127.0.0.1:13900
make check
```

## Demo determinística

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

## Entrada de exemplo

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1390","porta":13900}` |
| GET | `/api/demo` | resultado determinístico da demo |
| POST | `/api/curate` | análise principal (corpo JSON como o exemplo) |

## Testes

```bash
make check
```

Os testes cobrem a pontuação central, os endpoints health/demo da API, a página trilíngue (dicionários EN/PT/ES com chaves idênticas, seletor, preferência salva, inglês padrão) e os três READMEs se linkando.

## Privacidade

Roda só em `127.0.0.1:13900`. Sem rede externa, sem CDN, sem telemetria; seus dados nunca saem da sua máquina.

## Limites honestos

Limites honestos: ajuda local de curadoria a partir de probabilidades e impactos que você fornece. Não prevê o futuro e não substitui consultoria profissional de prospecção, risco ou investimento.

## Licença

MIT © 2026 allyxzs

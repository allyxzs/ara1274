<p align="center"><img src="assets/demo.gif" alt="Demo ARA 1274" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo ARA 1274" width="120"></p>

# ARA 1274 — Simulador de Recrutamento

**Arraste os sliders mostarda, compare cenários de contratação e seus custos — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1274/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1274 simula cenários de recrutamento a partir das suas premissas — vagas, candidatos por vaga, conversão %, custo por contratação, horas de recrutador e janela planejada — e calcula contratações esperadas, taxa de preenchimento, custo total, custo por contratação esperada e dias estimados para preencher, comparando os cenários (mais barato por contratação, mais rápido, melhor preenchimento).

- Laboratório de sliders mostarda: cada slider recalcula ao vivo com a mesma fórmula do núcleo Python
- Cartões de cenários: clique para carregar, adicione o cenário atual, barras de custo e veredito
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Fórmula (ilustrativa)

```text
candidatos     = vagas * candidatos_por_vaga
contratações   = min(vagas, candidatos * conversão_pct / 100)
custo_total    = contratações * custo_por_contratação + horas_recrutador * custo_hora (padrão 75)
dias_estimados = dias planejados / taxa_de_preenchimento
```

## Interface

![ARA 1274](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1274 demo
./bin/ara1274 demo --lang pt
./bin/ara1274 simulate exemplo/scenarios.json
./bin/ara1274 grafico assets/grafico.svg
./bin/ara1274 serve   # http://127.0.0.1:12740
make check
```

## Demo determinística

```text
ARA 1274 — Recruitment Simulator (demo, 2026-12-17)
- Steady pipeline    expected hires 8.6/12 · fill 72% · total cost 45648 · per hire 5283.33 · est. days 83.3
- Referral push      expected hires 10.8/12 · fill 90% · total cost 32940 · per hire 3050.0 · est. days 50.0
- Agency sprint      expected hires 10.8/12 · fill 90% · total cost 76950 · per hire 7125.0 · est. days 33.3
cheapest per hire: Referral push · fastest to fill: Agency sprint · best fill: Referral push
```

## Exemplo de entrada

Veja [`exemplo/scenarios.json`](exemplo/scenarios.json) — dados fictícios fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1274","porta":12740}` |
| GET | `/api/demo` | simulação demo determinística |
| POST | `/api/simulate` | simula `{"scenarios":[...]}` |

## Testes

```bash
make test
make check   # build + testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:12740`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Isto é uma **simulação ilustrativa com as suas premissas**: **não é previsão nem aconselhamento financeiro** e não substitui profissionais de RH ou finanças. Contratação real depende de mercado, cargo, qualidade do canal e muitos fatores que o modelo não vê.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).

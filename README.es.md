<p align="center"><img src="assets/demo.gif" alt="Demo ARA 1274" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo ARA 1274" width="120"></p>

# ARA 1274 — Simulador de Reclutamiento

**Arrastra los controles mostaza, compara escenarios de contratación y sus costos, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1274/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1274 simula escenarios de reclutamiento desde tus propias premisas — vacantes, candidatos por vacante, conversión %, costo por contratación, horas de reclutador y ventana planificada — y calcula contrataciones esperadas, tasa de cobertura, costo total, costo por contratación esperada y días estimados para cubrir, comparando los escenarios (más barato por contratación, más rápido, mejor cobertura).

- Laboratorio de controles mostaza: cada control recalcula en vivo con la misma fórmula que el núcleo Python
- Fichas de escenarios: clic para cargar, añade tu escenario actual, barras de costo y veredicto
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Fórmula (ilustrativa)

```text
candidatos     = vacantes * candidatos_por_vacante
contrataciones = min(vacantes, candidatos * conversión_pct / 100)
costo_total    = contrataciones * costo_por_contratación + horas_reclutador * costo_hora (predeterminado 75)
días_estimados = días planificados / tasa_de_cobertura
```

## Interfaz

![ARA 1274](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1274 demo
./bin/ara1274 demo --lang es
./bin/ara1274 simulate exemplo/scenarios.json
./bin/ara1274 grafico assets/grafico.svg
./bin/ara1274 serve   # http://127.0.0.1:12740
make check
```

## Demo determinista

```text
ARA 1274 — Recruitment Simulator (demo, 2026-12-17)
- Steady pipeline    expected hires 8.6/12 · fill 72% · total cost 45648 · per hire 5283.33 · est. days 83.3
- Referral push      expected hires 10.8/12 · fill 90% · total cost 32940 · per hire 3050.0 · est. days 50.0
- Agency sprint      expected hires 10.8/12 · fill 90% · total cost 76950 · per hire 7125.0 · est. days 33.3
cheapest per hire: Referral push · fastest to fill: Agency sprint · best fill: Referral push
```

## Ejemplo de entrada

Mira [`exemplo/scenarios.json`](exemplo/scenarios.json): datos ficticios fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1274","porta":12740}` |
| GET | `/api/demo` | simulación demo determinista |
| POST | `/api/simulate` | simula `{"scenarios":[...]}` |

## Pruebas

```bash
make test
make check   # build + pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:12740`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Esto es una **simulación ilustrativa con tus propias premisas**: **no es una previsión ni asesoramiento financiero** y no sustituye a profesionales de RR. HH. o finanzas. La contratación real depende del mercado, el puesto, la calidad del canal y muchos factores que el modelo no ve.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).

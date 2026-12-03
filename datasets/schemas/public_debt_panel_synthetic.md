# Diccionario: `public_debt_panel_synthetic.csv`

- **Nombre:** panel país-año de deuda pública (sintético)
- **Ruta:** `datasets/synthetic/public_debt_panel_synthetic.csv`
- **Filas:** 450 (10 países ficticios × 45 años)
- **Origen:** generado por `apps/macrofinancial_risk_lab/deuda.py` con semilla 2026
- **Licencia:** CC BY-NC-SA 4.0; ver `DATA_LICENSES.md`
- **Fecha de generación:** 2026-12-03
- **Privacidad:** sin personas, entidades ni países reales
- **Usado en:** `apps/macrofinancial_risk_lab/`, `docs/riesgo-macrofinanciero.md`

## Método de generación

Un factor común mueve las condiciones financieras. Crecimiento, tasa y balance
primario dependen de ellas; el balance responde además al nivel de deuda. Con tensión
aparece un ajuste stock-flujo positivo. La deuda sale de la identidad
`d_t = d_(t-1)(1+i)/(1+gn) - pb + sf`.

## Diccionario

| Campo | Unidad | Significado |
|---|---|---|
| `obs_id` | cadena | Identificador país-año |
| `pais` | cadena | `PAIS_A` a `PAIS_J`, ficticios |
| `anio_indice` | 1 a 45 | No es un calendario |
| `condiciones_financieras` | índice | Positivo es más estrecho |
| `crecimiento_real_pct` | % | Crecimiento real del año |
| `inflacion_pct` | % | Deflactor del producto |
| `tasa_implicita_pct` | % | Tasa nominal efectiva sobre la deuda |
| `balance_primario_pib_pct` | puntos de PIB | Positivo es superávit |
| `ajuste_stock_flujo_pib_pct` | puntos de PIB | Positivo aumenta la deuda |
| `deuda_bruta_pib_pct` | % del PIB | Deuda bruta del gobierno general al cierre |

## Supuestos

- Países relacionados solo por el factor común.
- El balance primario responde al nivel de deuda y a la tensión financiera.
- Sin moneda extranjera ni estructura de vencimientos.

## Limitaciones

- No relaciona esta deuda con `deuda_publica_pib_pct` del panel trimestral.
- El proceso es conocido: recuperarlo no valida ningún método sobre datos reales.
- Las asimetrías se pusieron a propósito.

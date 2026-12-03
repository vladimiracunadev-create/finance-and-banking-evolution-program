# Diccionario: `macrofinancial_panel_synthetic.csv`

- **Nombre:** panel país-trimestre de riesgo macrofinanciero (sintético)
- **Ruta:** `datasets/synthetic/macrofinancial_panel_synthetic.csv`
- **Filas:** 320 (8 países ficticios × 40 trimestres)
- **Origen:** generado por `apps/macrofinancial_risk_lab/datos.py` con semilla 2026
- **Licencia:** CC BY-NC-SA 4.0; ver `DATA_LICENSES.md`
- **Fecha de generación:** 2026-12-03
- **Privacidad:** sin personas, entidades ni países reales
- **Usado en:** `apps/macrofinancial_risk_lab/`, `docs/riesgo-macrofinanciero.md`

## Método de generación

Un factor global autorregresivo mueve las condiciones financieras de cada país; la
media y la dispersión del crecimiento siguiente dependen de ellas; el spread suma un
efecto de país, 18 pb por punto de fragilidad, 22 pb por punto de riesgo de cola,
deuda, factor global y ruido. **La interacción verdadera es cero.**

## Diccionario

| Campo | Tipo | Significado | NO significa |
|---|---|---|---|
| `obs_id` | cadena | Identificador país-trimestre | No es una fecha |
| `pais` | cadena | `PAIS_A` a `PAIS_H` | No representa un país real |
| `trimestre` | cadena | `T01` a `T40` | No es un calendario |
| `condiciones_financieras` | decimal | Índice; positivo es más estrecho | No es un índice publicado |
| `fragilidad_bancaria_pct` | decimal | Fragilidad del sistema, en % | No es el JLoss de ningún estudio |
| `deuda_publica_pib_pct` | decimal | Deuda sobre producto | No es un dato fiscal |
| `balance_fiscal_pib_pct` | decimal | Balance sobre producto; negativo es déficit | No es el balance primario |
| `morosidad_pct` | decimal | Morosidad bancaria | No es una definición regulatoria |
| `riesgo_global` | decimal | Factor común a todos los países | No es el VIX |
| `crecimiento_siguiente_pct` | decimal | Crecimiento del período siguiente | No es un pronóstico |
| `spread_soberano_pb` | decimal | Diferencial en puntos base | No es EMBI ni CDS |

## Supuestos

- Relaciones lineales; países relacionados solo por el factor global.
- Sin causalidad inversa del spread hacia la banca.

## Calidad

Unicidad de `obs_id`: 100 %. El archivo se regenera con la misma semilla.

## Limitaciones

- El proceso generador es conocido: recuperar sus coeficientes no valida el método
  sobre datos reales.
- Ocho países son muy pocos para inferencia agrupada.
- No sirve para estimar nada sobre una economía real.

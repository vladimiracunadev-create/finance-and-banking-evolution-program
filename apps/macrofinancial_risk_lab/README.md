# Laboratorio de riesgo macrofinanciero

Aproximaciones educativas, con la biblioteca estándar y sin red, de los métodos de la
[guía de riesgo macrofinanciero](../../docs/riesgo-macrofinanciero.md).

> ## Aviso
>
> Datos **sintéticos**. No estima nada sobre ningún país o banco, no pronostica
> crisis, no reproduce ningún estudio y no constituye asesoría ni requerimiento
> regulatorio.

## Uso

Informe reproducible para el comité de riesgos:

```bash
python apps/macrofinancial_risk_lab/cli.py informe --salida informe.md
```

Distancia al incumplimiento de Merton:

```bash
python apps/macrofinancial_risk_lab/cli.py merton --capital 12 --vol 0.4 --deuda 100
```

Escenarios normal, adverso y extremo:

```bash
python apps/macrofinancial_risk_lab/cli.py escenarios
```

Debt-at-Risk, escenarios de deuda, sensibilidad e informe para el comité:

```bash
python apps/macrofinancial_risk_lab/cli.py dar --salida dar.md
```

Identidad de la deuda con tus cifras:

```bash
python apps/macrofinancial_risk_lab/cli.py deuda --deuda 60 --tasa 6 --crecimiento 2 --inflacion 3 --primario 0.5
```

Refinanciamiento anual por instrumentos y pronóstico sintético del spread:

```bash
python apps/macrofinancial_risk_lab/cli.py refinanciar --spreads 200,400,600,800
python apps/macrofinancial_risk_lab/cli.py spread
```

Panel con interacción:

```bash
python apps/macrofinancial_risk_lab/cli.py panel
```

## Módulos

| Módulo | Qué hace | Simplificación |
|---|---|---|
| `datos.py` | Genera y lee el panel | Proceso generador lineal y conocido |
| `merton.py` | Merton y punto de incumplimiento tipo KMV | Un vencimiento, volatilidad constante |
| `conjunta.py` | Pérdida conjunta con un factor | Sin red interbancaria ni ventas forzadas |
| `cuantiles.py` | Regresión cuantílica y GaR | Mínimos cuadrados reponderados |
| `panel.py` | Efectos fijos y errores agrupados | Sin efectos de tiempo ni *wild bootstrap* |
| `analisis.py` | Bootstrap en dos etapas y sensibilidad | Pocas repeticiones |
| `escenarios.py` | Escenarios y canal soberano del Banco Austral | Duración lineal, activos ponderados constantes |
| `deuda.py` | Identidad de la deuda y panel anual sintético | Sin moneda ni vencimientos |
| `dar.py` | Cuantiles localización-escala, DaR, validación e informe | Sin t asimétrica ni intervalos |
| `refinanciamiento.py` | Motor anual por instrumentos, impago y reestructuración | Solo USD, paso anual |
| `spread.py` | Pronóstico del spread con origen móvil | Sintético, sin calibrar |
| `informe.py` | Informe con gráficos de texto | Sin interfaz gráfica |

## Pruebas

```bash
python -m pytest tests/test_macrofinancial_risk_lab.py tests/test_debt_at_risk.py tests/test_refinanciamiento_soberano.py -q
```

Las pruebas `documenta_el_problema` fijan dos trampas: la pérdida esperada no ve la
correlación, y una interacción no concluyente no se convierte en amplificación.

Aprobar estas pruebas comprueba el programa, no valida el método de Debt-at-Risk.

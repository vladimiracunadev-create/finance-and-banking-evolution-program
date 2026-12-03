# Caso · Fragilidad bancaria, riesgo de cola y spread soberano: leer una investigación

**Tema:** inferencia empírica en riesgo soberano · **Partes relacionadas:** 6, 8,
11, 12, 15 y 16 · **Naturaleza:** investigación real documentada (tesis de
magíster), leída como caso de método · **Fecha de corte:** commit `c355e7e` del
2026-11-18 · **Fecha de consulta:** 2026-12-03

> ⚖️ **Aviso.** Es una lectura de este programa, no una evaluación académica ni una
> validación. No se ejecutó el código del repositorio ni se reprodujo ninguna cifra:
> se leyeron sus archivos. No se copiaron datos. Los ejercicios numéricos propios
> usan datos sintéticos.

## Hechos

- Autor: Mauricio Valenzuela Corvalán; tesis de Magíster en Economía Aplicada,
  Universidad de Chile, 2026.
- Licencia MIT para el código del autor; los datos de terceros quedan fuera.
- La tesis declara un uso extenso de herramientas de IA.
- Muestra principal: 13 economías emergentes, trimestral, 2004T2–2026T2, 765
  observaciones.
- Variables: spread EMBI en logaritmo; fragilidad `JLoss` (probabilidades Merton–KMV
  y percentil 99 de pérdida); riesgo de cola `D = −GaR` al 5 %.
- Especificación principal: efectos fijos de país y tiempo, regresores rezagados,
  **sin instrumentos**; los instrumentos aparecen como robustez.

## Actores

| Actor | Qué persigue |
|---|---|
| Autor y comisión | Saber qué agrega el riesgo de cola a la fragilidad |
| Proveedores de datos | Proteger la licencia de sus series |
| Lector de un banco | Saber si puede usar el resultado para decidir |

## Decisiones

| Decisión de diseño | Consecuencia para el lector |
|---|---|
| Correlación, `LGD`, tasa y percentil comunes en `JLoss` | La medida es comparable y depende de esos supuestos |
| Tope superior en la rejilla de pérdidas | Según nuestra lectura de sus archivos está activo en la gran mayoría de las observaciones; `JLoss` queda cercana a una probabilidad media **[I]** |
| Especificación modificada tras ver resultados (la tesis lo declara) | Los valores p no se leen como en una prueba preregistrada |
| Informar varias formas de inferencia | Se ve que la significancia depende de la elegida |

## Riesgos

Riesgo de modelo (la medida de fragilidad), de inferencia (pocos países), de
identificación (la causa puede ir en dos sentidos) y de reproducibilidad (las series
comerciales no se pueden redistribuir).

## Regulación

La investigación no establece requerimientos. `JLoss` y `GaR` no son exigencias de la
CMF, del Banco Central de Chile ni de Basilea.

## Controles

| Control presente | Control que falta para decidir con esto |
|---|---|
| Errores robustos y *wild bootstrap* | Reproducción independiente desde datos de origen |
| Dejar un país fuera | Evaluación fuera de muestra favorable |
| Correcciones por pruebas múltiples | Estrategia causal convincente |

## Resultado

Cifras tomadas de los archivos del repositorio en el commit indicado, **sin
reproducir**. Especificación log-log, 765 observaciones.

| Hipótesis **[B]** | Estimación (error) | p robusto | p *wild* por país | Lectura |
|---|---|---:|---:|---|
| Más fragilidad, más spread | 0,099 (0,033) | 0,003 | 0,33 | **[C]** sugerente, **[D]** frágil |
| Más riesgo de cola, más spread | 0,032 (0,015) | 0,033 | 0,20 | **[C]** sugerente, **[D]** frágil |
| La coincidencia amplifica | −0,011 (0,007) | 0,11 | 0,89 | **[D]** sin evidencia |

- El repositorio informa que sin Turquía la primera asociación pierde significancia y
  sin Polonia la segunda **[D]**.
- Con controles adicionales (649 observaciones), la asociación de la fragilidad
  desaparece **[D]**.
- Informa que los dos riesgos coinciden más de lo esperado y que **no hay evidencia de
  amplificación**; su prueba de equivalencia descarta efectos grandes, no pequeños.
- La investigación **no demuestra causalidad**.

Hay documentos internos del repositorio con cifras de versiones anteriores: antes de
citar, fija el commit.

## Lecciones

1. «Significativo» depende de cómo se calcula la incertidumbre.
2. Simultaneidad no es amplificación.
3. No encontrar un efecto no demuestra que no exista.
4. Una medida compuesta hay que abrirla: sus topes y parámetros son parte del dato.
5. Publicar código sin datos permite auditar la lógica, no las cifras.
6. **[E]** Para un banco, la simultaneidad basta para exigir escenarios conjuntos,
   aun sin evidencia de multiplicación.

## Preguntas

1. ¿Qué decisión de un comité cambiaría si la interacción fuera claramente positiva,
   y cuál se mantiene aunque no lo sea?
2. ¿Por qué el valor p pasa de 0,003 a 0,33 al cambiar la inferencia?
3. ¿Qué harías antes de usar una medida cuyo tope numérico está casi siempre activo?
4. ¿Qué argumento haría falta para hablar de causalidad?
5. ¿Qué publicarías para que otra persona reproduzca el trabajo sin violar la licencia
   de los datos?

## Fuentes

- Valenzuela Corvalán, M. (2026). Repositorio de la investigación, commit
  `c355e7e5f197fe06568b1126a81c76c6bbb305ff` (consultado el 2026-12-03).
  <https://github.com/mauriciovalenzuela742/Financial-fragility-tail-risk-and-sovereign-spread-in-emerging-economies>
- Chari, A. y otros (2024). *Sovereign credit spreads, banking fragility, and global
  factors*. Journal of Financial Stability. <https://doi.org/10.1016/j.jfs.2024.101235>
- Adrian, T., Boyarchenko, N. y Giannone, D. (2019). *Vulnerable Growth*. American
  Economic Review. <https://doi.org/10.1257/aer.20161923>

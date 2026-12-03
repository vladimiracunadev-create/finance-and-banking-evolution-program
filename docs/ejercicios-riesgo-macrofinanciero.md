# 🧮 Ejercicios y evaluación: riesgo macrofinanciero

Complemento de la [guía](riesgo-macrofinanciero.md). Todas las cifras son
**sintéticas**. Las pruebas de
[`tests/test_riesgo_macrofinanciero_ejercicios.py`](../tests/test_riesgo_macrofinanciero_ejercicios.py)
recalculan las soluciones.

## Ejemplo guiado 1 · Del hogar al banco: riesgos que llegan juntos

Un hogar gana 1 000, paga una cuota de 300 y gasta 600: le sobran 100. Si pierde
horas, el ingreso baja a 850 (margen −50). Si sube la tasa, la cuota pasa a 360
(margen 40). **Juntos**: 850 − 360 − 600 = **−110**. Los efectos solo se suman (−150
y −60 sobre un margen de 100): llegar juntos ya es grave **sin** que se multipliquen.

## Ejemplo guiado 2 · Distancia al incumplimiento

Activos 120, volatilidad 10 %, deuda corta 60, deuda larga 40.

1. Punto de incumplimiento: 60 + 0,5 × 40 = **80**.
2. Una desviación en dinero: 120 × 0,10 = **12**.
3. `DD` = (120 − 80) / 12 = **3,33**.

Los activos tendrían que caer 3,33 desviaciones. No significa «3,33 años» ni da una
frecuencia histórica.

## Ejercicios resueltos

### E1 · Probabilidad implícita en un spread

Spread 200 pb y recuperación 40 %. `PD ≈ 0,02 / 0,60` = **3,33 %** anual, neutral al
riesgo.

### E2 · Prima de un CDS

Nominal 10 000 000 y prima 250 pb: **250 000** al año, 62 500 por trimestre.

### E3 · Pérdida en bonos soberanos

Cartera 60 000, duración modificada 4, alza 139 pb: `60 000 × 4 × 0,0139` = **3 336**.
Aproximación lineal: ignora la convexidad.

### E4 · Merton con deriva

`V = 120`, `D = 100`, `μ = 3 %`, `σ = 10 %`, `T = 1`.
`d2 = [ln 1,2 + (0,03 − 0,005)] / 0,10` = **2,07**; `Φ(−d2)` = **1,91 %**.

### E5 · Dinámica de la deuda

`d = 60 %`, `r = 6 %`, `g = 2 %`, superávit primario 0,5.
`Δd = (0,04 / 1,02) × 60 − 0,5` = **1,85 puntos**. Estabilizarla exige un superávit
primario de **2,35**.

### E6 · El rescate aparece en la deuda

En E5, el Estado inyecta 4 % del producto a los bancos (`sf = 4`): `Δd` = **5,85
puntos**.

### E7 · Pérdida esperada del sistema

Pasivos 500, 300 y 200; `PD` 2 %, 4 % y 10 %; `LGD` 45 %.
`(500 × 0,02 + 300 × 0,04 + 200 × 0,10) × 0,45` = 18,9, el **1,89 %** del sistema. La
correlación no entra: para la cola hay que simular.

### E8 · GaR incondicional frente a condicional

Media 2,5 y desviación 2: referencia normal `2,5 − 1,645 × 2` = **−0,79 %**. Con la
regresión del laboratorio `Q = 0,97 − 1,50 × x` y condiciones `x = 1,5`: **−1,28 %**.
La primera ignora el estado actual.

### E9 · Lectura de coeficientes

Elasticidad 0,099: si la fragilidad sube 10 %, el spread asociado sube
`1,1^0,099 − 1` = **0,95 %**. Semielasticidad 0,032 por punto: con 2 puntos más de
riesgo de cola, `e^0,064 − 1` = **6,6 %**. Son asociaciones.

### E10 · Efecto marginal con interacción

`β1 = 17,2`, `β3 = 1,08`, riesgo de cola 1: **18,28 pb** por punto de fragilidad. Sin
el intervalo, la cifra está incompleta.

### E11 · Backtest de un cuantil

40 trimestres, `τ = 5 %`: se esperan 2 excedencias y se observan 5. La probabilidad
binomial de 5 o más es **4,8 %**. Es una señal de alerta, no una prueba definitiva: si
las cinco vienen de un mismo episodio, no son independientes.

### E12 · Prueba inversa del Banco Austral

Con freno y aporte: capital 42 740, activos ponderados 264 100, requerimiento 11,34 %,
bonos 60 000 y duración 4 (estos dos son supuestos nuevos).
`(42 740 − 0,1134 × 264 100) / (60 000 × 4)` = **533 pb**.

## Preguntas abiertas

1. ¿Puede un indicador subir sin que ningún banco haya empeorado?
2. ¿Cuándo usarías un CDS y cuándo el spread de un bono, y qué harías si divergen?
3. ¿Qué perdería un comité que solo mira la pérdida esperada del sistema?
4. ¿Cómo comunicarías un resultado no concluyente sin que se lea como «no hay riesgo»?
5. ¿Qué activador pondrías antes de que el spread llegue al punto de quiebre?

## Práctica autónoma con el laboratorio

```powershell
python apps/macrofinancial_risk_lab/cli.py informe --salida informe.md
```

1. Cambia la correlación del escenario adverso y explica qué cifra **no** cambia.
2. Cambia la duración de los bonos a 2 y a 7 y rehace la prueba inversa.
3. Compara las dos medidas de incertidumbre de la interacción y escribe tres frases:
   qué se encontró, qué no y qué decisión no depende de ello.

## Actividad de comité

Grupos de cuatro: riesgos, tesorería, estrategia y auditoría. Con el informe del
laboratorio aprueben a lo sumo tres decisiones, cada una con activador, responsable,
plazo y la evidencia que la revertiría. Auditoría señala un supuesto que, de ser
falso, cambie una decisión.

## Rúbrica

| Criterio | Insuficiente | Competente | Destacado |
|---|---|---|---|
| Cálculo | Errores de escala o unidades | Correcto y con unidades | Además comprueba sensibilidad |
| Interpretación | Confunde asociación con causa | Distingue ambas | Etiqueta A–E y explica por qué |
| Incertidumbre | No la menciona | Informa el intervalo | Compara métodos de inferencia |
| Decisión | Genérica | Con activador y responsable | Con condición de reversión |
| Límites | Ausentes | Enumerados | Dice cuáles cambiarían la decisión |

## Deuda en riesgo: ejercicios de dificultad creciente

Complemento de la [sección 13 de la guía](riesgo-macrofinanciero.md#13--deuda-pública-en-riesgo-debt-at-risk).
Cifras sintéticas. El orden importa: cada ejercicio usa el anterior.

### D1 · Deuda sobre PIB

Deuda bruta 720, activos financieros 180, PIB nominal 1 200. Bruta = **60 %**; neta =
`(720 − 180) / 1 200` = **45 %**. Comparar la bruta de un país con la neta de otro es un
error de definición.

### D2 · Proyectar con la identidad

`d = 60`, `i = 6 %`, `g = 2 %`, `π = 3 %`, `pb = 0,5`. `gn` = 5,06 %. Cierre **60,04**;
superávit estabilizador **0,54**. Se reproduce con:

```powershell
python apps/macrofinancial_risk_lab/cli.py deuda --deuda 60 --tasa 6 --crecimiento 2 --inflacion 3 --primario 0.5
```

### D3 · Leer P50 y P95

`P50 = 57,8` y `P95 = 62,5` a 3 años. Según el modelo, la mitad de la distribución
queda bajo 57,8 y un 5 % sobre 62,5. No dice que la deuda vaya a ser 62,5.

### D4 · Brecha

`62,5 − 57,8` = **4,7** puntos de riesgo al alza. El DaR sigue siendo 62,5.

### D5 · Contrastar escenarios financieros

Severo: `P50 = 62,7` y `P95 = 71,4`. Frente al base, la mediana sube **4,9** y el DaR
**8,9**; la brecha pasa de 4,7 a **8,7**. La distribución se desplaza y se ensancha.

### D6 · Refinanciamiento

Tasa media 6 %, mercado 9 %, se refinancia 20 % al año: **6,6 %** y **7,08 %**. Con deuda
60 y `gn` de 5,06 %, el primer año añade `60 × 0,006 / 1,0506` = **0,34** puntos.

### D7 · Balance bancario

Spread +139 pb, bonos 60 000, duración 4: pérdida **3 336**; sobre activos ponderados
342 107 son **0,98** puntos de capital. El supuesto de spread es externo al DaR.

### D8 · Dictamen de comité

Escribe una página con tres cifras, dos decisiones y lo que no se puede concluir.

| Respuesta correcta | Inferencia injustificada |
|---|---|
| «Con este modelo, el percentil 95 a 3 años pasa de 62,5 a 71,4 en el estado severo» | «La deuda llegará a 71,4» |
| «Revisaremos el límite soberano si el DaR supera el apetito aprobado» | «Sobre 71,4 el país no paga» |
| «Spread y DaR empeoran en el mismo escenario supuesto» | «El DaR causa el spread» |
| «La identidad severa supera al DaR porque supone que no hay corrección fiscal» | «El modelo cuantílico está mal» |

## Rúbrica de deuda en riesgo

| Criterio | Insuficiente | Competente | Destacado |
|---|---|---|---|
| Definiciones | Confunde DaR y brecha | Las distingue | Además separa bruta, neta, déficit e impago |
| Cálculo | Mezcla tasas reales y nominales | Identidad correcta | Prueba sensibilidad y refinanciamiento |
| Validación | No la menciona | Excedencias fuera de muestra | Explica la fuga de datos y la dependencia |
| Inferencia | Causal o determinista | Condicional | Dice qué evidencia cambiaría la decisión |

## Refinanciamiento soberano: ejercicios

Complemento de la [sección 14 de la guía](riesgo-macrofinanciero.md#14--refinanciar-una-deuda-año-tras-año).
Los spreads son supuestos.

### R1 · Tasa nueva

Referencia 4 %, spread 400 puntos base: `4 + 400 / 100` = **8 %**.

### R2 · Intereses de renovar todo

`6 000 × 8 %` = **480**.

### R3 · Vencimiento parcial

Vence 20 %, cupón antiguo 4 %, tasa nueva 6 %: `1 200 × 6 % + 4 800 × 4 %` = **264**.

### R4 · Financiar intereses

Año 2 con 6 360 al 8 %: **508,8**; deuda **6 868,8**.

### R5 · Faltante

Vencen 6 000, caja 2 000, acceso 70 %: emisión 2 800, faltante **1 200**.

### R6 · Caída del PIB

PIB 10 000, deuda 6 000, crecimiento −10 % y sin inflación: `6 000 / 9 000` = **66,7 %**
el primer año.

### R7 · Quita

30 % sobre 6 000: **1 800** menos para el emisor y pérdida equivalente para los tenedores.

### R8 · Comité

Responde: qué spread se usó y de dónde sale, en qué año deja de ser viable y qué
supuesto cambiaría la respuesta.

| Respuesta correcta | Inferencia injustificada |
|---|---|
| «Con spreads supuestos de hasta 800 pb los intereses suman 2 160» | «El país pagará 800 pb» |
| «Con cierre sobre 500 pb el faltante aparece en el año 3» | «El mercado cierra en 500 pb» |
| «Sin faltante en el horizonte» | «La deuda es sostenible» |

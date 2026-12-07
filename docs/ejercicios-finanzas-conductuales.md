# Ejercicios: finanzas conductuales y comportamiento colectivo

Todos los datos son **sintéticos**. Intenta cada ejercicio antes de leer la
solución. Los resultados se recalculan en
`tests/test_finanzas_conductuales_ejercicios.py`. Marco conceptual en la
[guía](finanzas-conductuales-y-comunidades.md).

## F1 · Valor según la teoría de las perspectivas

Apuesta 50/50: ganar 120 o perder 100. Función de valor `v(x) = x^α` si `x ≥ 0` y
`v(x) = −λ·(−x)^β` si `x < 0`, con `α = β = 0,88` y `λ = 2,25` (estimaciones
medianas de Tversky y Kahneman, 1992). Se omite la ponderación de probabilidades.

**Solución.** Valor esperado en dinero: `+10`. Valor subjetivo:
`0,5·120^0,88 − 0,5·2,25·100^0,88 = −31,0`. Se rechaza una apuesta favorable. La
ganancia que dejaría indiferente es `100·2,25^(1/0,88) = 251`. **Límite:** los
parámetros son de un experimento, no una constante personal.

## F2 · Rendimiento, volatilidad y caída máxima

Precios al cierre de cuatro periodos: 100 → 180 → 360 → 90 → 135.

**Solución.** Retornos `r = P_t/P_(t−1) − 1`: +80 %, +100 %, −75 %, +50 %. Total
+35 %. Media aritmética 38,75 %; media geométrica `1,35^(1/4) − 1 = 7,8 %`.
Desviación estándar muestral 78,6 %. Caída máxima `1 − 90/360 = 75 %`; para
recuperarla hace falta `1/(1 − 0,75) − 1 = 300 %`. Publicar «38,75 % promedio» es
cierto y engañoso.

## F3 · Rendimiento del activo y del inversionista

Con la misma serie, una persona compra 1 unidad a 100 y, tras la subida,
10 unidades a 360. El precio queda en 90.

**Solución.** Invirtió 3.700 y tiene `11 × 90 = 990`: pierde 73,2 %. El precio
cayó solo 10 % desde su primera compra. La diferencia es el momento y el tamaño
de los aportes (7·13, brecha del inversionista).

## F4 · Sesgo de supervivencia

Se lanzan 100 activos. Diez siguen visibles y ganan en promedio 200 %; los otros
90 perdieron en promedio 80 % y ya no aparecen.

**Solución.** Sobrevivientes: +200 %. Población:
`(10·200 % + 90·(−80 %)) / 100 = −52 %`. La mediana es −80 %. Pide siempre el
denominador: cuántos empezaron.

## F5 · La racha que no prueba habilidad

Mil cuentas predicen sube o baja al azar durante 10 periodos.

**Solución.** Una cuenta acierta las diez con probabilidad `1/1024`. Que **al
menos una** lo logre: `1 − (1 − 1/1024)^1000 = 62,4 %`. La cuenta ganadora será la
que se vea y se comparta.

## F6 · El comprador más tonto

Precio 50; valor fundamental estimado 20. Con probabilidad `p` otro compra a 75;
si no, el precio vuelve a 20. Sin descuento ni costos.

**Solución.** Indiferencia: `75p + 20(1 − p) = 50`, así `p = 30/55 = 54,5 %`.
Quien compra necesita creer que hallará comprador más de la mitad de las veces.

## F7 · Cascada informativa

Cada persona recibe una señal privada correcta con probabilidad `q = 0,7`, decide
en orden y ve las decisiones previas. Regla: si las dos primeras decisiones no
resueltas coinciden, los siguientes las imitan; si difieren, se cancelan y el
conteo vuelve a empezar.

**Solución.** Cada par termina en cascada correcta (`0,49`), incorrecta (`0,09`) o
cancelación (`0,42`). Probabilidad de terminar en cascada incorrecta:
`0,09 / (0,49 + 0,09) = 15,5 %`. Mil personas siguiendo la cascada **no** son mil
señales: son dos. La simulación del test reproduce el valor con semilla fija.

## F8 · Capitalización frente a dinero que puede salir

Un mercado automático de producto constante tiene 1.000 fichas y 100.000 USD
(`x·y = k`). Oferta total: 1.000.000 de fichas. Sin comisiones.

**Solución.** Precio marginal `y/x = 100`; capitalización 100 millones. Quien
vende 500 fichas, «valoradas» en 50.000, recibe
`100.000 − k/1.500 = 33.333`. En todo el fondo hay 100.000 USD: la capitalización
no es dinero disponible.

## F9 · Concentración de tenedores

Una billetera tiene 40 %, otra 20 %, otra 10 % y 300 billeteras 0,1 % cada una.

**Solución.** Índice de Herfindahl-Hirschman en puntos:
`40² + 20² + 10² + 300·0,1² = 2.103`. **Límite:** una persona puede controlar
varias billeteras, de modo que el índice es una cota inferior de la concentración,
salvo que una billetera sea de custodia y agrupe a muchos clientes.

## F10 · Auditar una afirmación de rentabilidad

«+400 % en tres meses, mira mi captura». Escribe las preguntas antes de leer.

**Pauta.** ¿Cuántas operaciones y cuentas hubo? ¿Resultado realizado o a precio
de pantalla? ¿Neto de comisiones e impuestos? ¿Con qué apalancamiento y caída
máxima? ¿Contra qué referencia? ¿Quién paga la publicación y qué posición tiene
el emisor? Si no se responden, la cifra no es evidencia.

## Rúbrica

| Criterio | Logrado | Parcial |
|---|---|---|
| Cálculo | Fórmula, variables y supuestos explícitos | Resultado sin supuestos |
| Evidencia | Distingue dato, modelo e inferencia | Los mezcla |
| Límite | Dice qué no puede concluirse | Omite el límite |
| Lenguaje | Describe conductas, no etiqueta personas | Usa la etiqueta como explicación |

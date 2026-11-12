# Ejercicios y evaluación: inteligencia económica, espionaje y riesgos humanos

Material práctico de la [guía](espionaje-economico-e-inteligencia-financiera.md) y
de los casos
[NVIDIA 2026](../case-studies/economic-intelligence/nvidia-alegaciones-de-inteligencia-2026.md)
y [seis episodios comparados](../case-studies/economic-intelligence/casos-comparados-espionaje-y-fraude-interno.md).
Reúne dos ejemplos guiados, doce ejercicios con solución (cuatro básicos, cuatro
intermedios, cuatro avanzados), cinco preguntas abiertas, una actividad de comité y
la rúbrica. Se puede hacer **sin programar**: con lectura, calculadora y una hoja de
trabajo. Las clases que lo usan están en la
[matriz e itinerario](inteligencia-economica-matriz-e-itinerario.md).

## Cómo leer este documento

Cada ejercicio sigue el mismo orden: **qué se pregunta → fórmula con variables y
unidades → datos → cálculo paso a paso → interpretación → límite**. Antes de cada
bloque de cálculo hay un párrafo que dice por qué aparece; después, otro que extrae
la consecuencia.

> 🔎 **Dos tipos de dato, nunca mezclados.** Las cifras marcadas **[H]** o **[D]**
> provienen de documentos o de prensa atribuida y figuran en los expedientes.
> Todo lo demás —las empresas *Acme Capital* y *Banco Tajy*, sus empleados y sus
> operaciones— es **[S] sintético**: inventado para calcular, sin relación con
> ninguna entidad ni persona reales. La unidad monetaria sintética es «millones de
> unidades monetarias» (**m.u.**).

| Símbolo | Significado | Unidad |
|---|---|---|
| `R` | retorno observado de una acción | % |
| `Rm` | retorno del mercado en el mismo día | % |
| `β` | sensibilidad de la acción al mercado | adimensional |
| `AR = R − β·Rm` | retorno anormal | % |
| `CAR` | suma de los retornos anormales de la ventana | % |
| `σ` | desviación diaria del retorno anormal en condiciones normales | % |
| `p` | probabilidad de que un fraude pase un control | adimensional |
| `f` | frecuencia anual esperada del evento | eventos/año |
| `S` | severidad media del evento | m.u. |
| `EL = f · S · p` | pérdida esperada anual | m.u./año |

El modelo `AR = R − β·Rm` es una simplificación pedagógica del estudio de eventos.
Un estudio real estima `β` en una ventana previa, usa más de un factor y comprueba
la significación estadística.

---

## Parte A · Dos ejemplos guiados

### Ejemplo guiado 1: un retorno anormal que no se puede atribuir

**Qué se pregunta.** *Acme Capital* cae 6 % un día en que el mercado cae 1 %. ¿Cuánto
de esa caída es «anormal»?

**Fórmula.** `AR = R − β·Rm`, con `β = 1,2` **[S]**.

**Cálculo.**

1. Retorno esperado por el mercado: `β·Rm = 1,2 × (−1 %) = −1,2 %`.
2. Retorno anormal: `AR = −6 % − (−1,2 %) = −4,8 %`.

**Interpretación.** De los seis puntos, 1,2 se explican por el mercado y **4,8
quedan sin explicar**. «Sin explicar» no es «explicado por la noticia»: puede
deberse a la noticia, a otra noticia del mismo día o al azar.

**Límite.** Con una sola observación no se puede afirmar nada sobre causas; falta
conocer la dispersión normal `σ` (ejercicio I4).

### Ejemplo guiado 2: por qué el segundo control vale menos de lo que parece

**Qué se pregunta.** Un banco sintético tiene un fraude interno con `f = 0,5`
eventos al año y `S = 20` m.u. Un control deja pasar el fraude con `p = 0,10`. ¿Cuánto
reduce la pérdida esperada un segundo control independiente?

**Cálculo.**

1. Un control: `EL = 0,5 × 20 × 0,10 = 1,0` m.u./año.
2. Dos controles independientes: `p = 0,10 × 0,10 = 0,01`; `EL = 0,5 × 20 × 0,01 = 0,10`.
3. Reducción: `1,0 − 0,10 = 0,9` m.u./año.

**Interpretación.** La multiplicación de probabilidades solo vale si los controles
son **independientes**. El ejercicio I1 rompe esa suposición.

---

## Parte B · Ejercicios básicos

### B1. El efecto bursátil de NVIDIA, sin causalidad

**Datos [D].** El 12 de noviembre de 2026 la acción abrió con una caída de ≈ 10 % y
el Nasdaq cedió 0,6 % (prensa). `β = 1,0` y `β = 1,5` **[S]**.

**Cálculo.** `AR(β=1,0) = −10 − 1,0×(−0,6) = −9,4 %`. `AR(β=1,5) = −10 − 1,5×(−0,6) = −9,1 %`.

**Interpretación.** El resultado casi no depende de `β`, porque el mercado se movió
poco. Lo que sí importa es que ese día coincidieron la renuncia, la búsqueda de
sucesor y la investigación: el retorno anormal es **real pero no atribuible a una
sola causa**.

**Segundo cálculo.** El 9 de noviembre, `−4,3 %` y «casi 200 000 millones» implican
una capitalización previa de `200 000 / 0,043 ≈ 4 651` miles de millones de dólares
(≈ 4,65 billones).

### B2. La pérdida de Société Générale se reconstruye con dos cifras

**Datos [D].** Ganancia ocultada en 2007: 1 400 M EUR; costo de cerrar posiciones: 6 300 M EUR;
posiciones cerradas: ≈ 50 000 M EUR.

**Cálculo.** `6 300 − 1 400 = 4 900` M EUR. Como proporción del nocional cerrado:
`4 900 / 50 000 = 9,8 %`.

**Interpretación.** La pérdida final es la diferencia entre lo que costó cerrar y la
ganancia que se había ocultado; no es la «cantidad robada».

### B3. Información privilegiada: ganancia, devolución y múltiplo

**Datos [S].** Un operador compra 10 000 títulos a 100 antes de una noticia que los
lleva a 120. Supuesto del ejercicio: la autoridad puede reclamar la ganancia más un
múltiplo `m = 3` de ella.

**Cálculo.** Ganancia: `10 000 × 20 = 200 000`. Devolución: `200 000`. Múltiplo:
`3 × 200 000 = 600 000`. Exposición: `200 000 + 600 000 = 800 000`.

**Interpretación.** La exposición supera cuatro veces la ganancia. El múltiplo
real depende de la ley del país; **verifíquese la norma vigente**.

### B4. ¿Espionaje, secreto comercial, fraude o competencia lícita?

Clasifica con la tabla de la guía (sección 4). La clave está al final del
documento.

1. Un analista compara las tarifas publicadas de tres bancos.
2. Un programador copia código de su empleador antes de irse a un competidor.
3. Un ingeniero entrega planos a un servicio de otro Estado.
4. Un operador oculta posiciones y registra operaciones ficticias.
5. Un empleado recibe dinero de un proveedor a cambio de adjudicarle contratos.
6. Un operador compra títulos tras ver un informe interno no publicado.

**Clave.** 1 competencia lícita; 2 robo de secreto comercial; 3 espionaje económico;
4 fraude interno; 5 corrupción; 6 uso de información privilegiada.

---

## Parte C · Ejercicios intermedios

### I1. Dos aprobaciones, pero con colusión

**Datos [S].** Como en el ejemplo guiado 2, con la salvedad de que con probabilidad
`q = 0,05` los dos aprobadores se ponen de acuerdo y el fraude pasa con seguridad.
Cada control individual deja pasar con `p = 0,10`. El segundo control cuesta
0,4 m.u./año.

**Cálculo.** `p = q + (1 − q)·p² = 0,05 + 0,95 × 0,01 = 0,0595`. `EL = 0,5 × 20 × 0,0595 = 0,595`.
Beneficio frente a un solo control: `1,0 − 0,595 = 0,405`. Beneficio neto de costo:
`0,405 − 0,4 = 0,005`.

**Interpretación.** Un 5 % de colusión reduce el beneficio de 0,9 a 0,405 y lo deja
casi en cero tras el costo. La separación de funciones **no se agota en poner dos
firmas**: exige independencia (rotación, líneas de reporte distintas).

### I2. Concentración de decisión en una persona clave

**Datos [S].** Cinco directivos con cuotas de decisión de 60, 10, 10, 10 y 10 %.

**Cálculo.** `HHI = 60² + 4 × 10² = 3 600 + 400 = 4 000`. Si fueran iguales (20 % cada
uno), `HHI = 5 × 20² = 2 000`. Número efectivo de decisores: `10 000 / 4 000 = 2,5`
frente a `5`.

**Interpretación.** La empresa se comporta como si tuviera dos decisores y medio.
Un plan de sucesión mide cuánto ese 60 % puede repartirse.

### I3. Contraparte con alerta reputacional

**Datos [S].** Crédito de 100 m.u., `LGD = 45 %`, margen de intermediación anual de
1,5 %. `PD` base 2 %; tras una alerta sobre la contraparte, `PD` revisada 3,5 %.

**Cálculo.** `EL base = 100 × 0,02 × 0,45 = 0,90`. `EL revisada = 100 × 0,035 × 0,45 = 1,575`.
Margen: `100 × 1,5 % = 1,5`. Resultado: `1,5 − 1,575 = −0,075` m.u./año.

**Interpretación.** La alerta cambia el resultado de positivo (`1,5 − 0,9 = +0,6`) a
negativo. No prueba que la contraparte haya hecho algo: indica que **el precio ya
no compensa el riesgo**.

### I4. Retorno anormal acumulado en una ventana de tres días

**Datos [S].** *Acme Capital*: `R = (−4, −1, −9) %`; `Rm = (−0,8, 0,2, −0,6) %`; `β = 1,2`;
`σ = 2 %`.

**Cálculo.** Esperados: `(−0,96, 0,24, −0,72)`. `AR = (−3,04, −1,24, −8,28)`.
`CAR = −12,56 %`. Estadístico: `t = CAR / (σ·√3) = −12,56 / (2 × 1,732) ≈ −3,63`.

**Interpretación.** `|t| > 1,96`: el comportamiento es estadísticamente inusual. Aun
así **no identifica la causa**: la ventana contiene varias noticias.

---

## Parte D · Ejercicios avanzados

### A1. Costo y beneficio de un programa de amenaza interna

**Datos [S].** 40 personas con acceso crítico. El programa (mínimo privilegio,
rotación, canal confidencial de ayuda) cuesta 0,8 m.u./año y reduce `f` de 0,5 a 0,2
eventos/año, con `S = 20`.

**Cálculo.** Beneficio: `(0,5 − 0,2) × 20 = 6,0`. Neto: `6,0 − 0,8 = 5,2`. Punto de
equilibrio en reducción de frecuencia: `0,8 / 20 = 0,04` eventos/año.

**Interpretación.** El programa se justifica si evita 0,04 eventos al año; el
supuesto de reducir 0,3 es optimista y conviene hacer sensibilidad.

### A2. Valor de un secreto comercial y daño de su filtración

**Datos [S].** Un modelo de ejecución da una ventaja de 2 puntos básicos sobre 5 000
m.u. gestionados cada año. Si se filtra, la ventaja cae a la mitad. Tasa de
descuento 10 %, flujo perpetuo.

**Cálculo.** Ventaja anual: `5 000 × 0,0002 = 1,0`. Tras filtración: `0,5`. Pérdida
anual: `0,5`. Valor presente: `0,5 / 0,10 = 5,0` m.u.

**Interpretación.** El secreto vale 10 m.u. (`1,0/0,10`) y la filtración destruye la
mitad. Es un orden de magnitud para decidir cuánto gastar en protegerlo.

### A3. Test de legitimidad de la inteligencia competitiva

Aplica cuatro preguntas a cada escenario: ¿la fuente es pública?, ¿hubo
consentimiento?, ¿se usó engaño?, ¿se rompió un deber de confidencialidad? Un «sí»
a las dos últimas hace ilícita la conducta.

| Escenario | Pública | Consentimiento | Engaño | Rompe deber | Resultado |
|---|:-:|:-:|:-:|:-:|---|
| Analizar memorias anuales de un rival | sí | n/a | no | no | Lícita |
| Preguntar en una feria a un vendedor | sí | sí | no | no | Lícita |
| Fingir ser cliente para obtener tarifas internas | no | no | **sí** | no | Ilícita |
| Contratar a un ex empleado y pedirle la base de clientes | no | n/a | no | **sí** | Ilícita |
| Leer ofertas de empleo del rival | sí | n/a | no | no | Lícita |
| Pedir a un empleado del rival un informe interno | no | no | no | **sí** | Ilícita |

### A4. Qué efecto puede detectar un estudio de eventos

**Datos [S].** `σ = 2 %` diario, ventana de 3 días, nivel de 5 % (`z = 1,96`).

**Cálculo.** Efecto mínimo detectable: `1,96 × σ × √3 = 1,96 × 2 × 1,732 ≈ 6,79 %`.

**Interpretación.** Un efecto real de 4 % sobre la ventana **no sería distinguible**
del ruido. «No se detecta efecto» no significa «no hubo efecto».

---

## Parte E · Preguntas abiertas

1. ¿Qué diferencia hay entre una alegación de inteligencia, una decisión del
   directorio y un impacto financiero? Da un ejemplo de cada una.
2. ¿Por qué un control correctamente diseñado puede dejar de funcionar sin que nadie
   cambie nada?
3. ¿Cómo protegerías a un empleado vulnerable sin vigilar su vida privada?
4. ¿Cuándo la inteligencia competitiva se convierte en espionaje?
5. ¿Qué información necesitarías para atribuir una caída bursátil a una noticia?

## Parte F · Actividad de comité

El *comité de riesgos* de *Acme Capital* recibe una alerta: un director mantiene
una relación no declarada con un proveedor cuyo contrato se renueva este mes. Cada
grupo (cinco personas) entrega en 40 minutos:

1. una línea de tiempo con cada dato etiquetado **H/D/P/I/S**;
2. tres medidas inmediatas, ordenadas, y el riesgo que atiende cada una;
3. dos preguntas que **no** se harán porque invaden la vida privada sin necesidad;
4. un comunicado interno de 100 palabras que no acuse ni minimice.

## Parte G · Rúbrica

| Criterio | Peso | Nivel 4 | Nivel 1 |
|---|---:|---|---|
| Separación de alegación, decisión e impacto | 20 % | Marca cada dato correctamente | Mezcla los tres niveles |
| Cálculo y justificación | 30 % | Fórmula, unidades y paso a paso | Solo resultado |
| Proporcionalidad y ética | 30 % | Controles justificados sin vigilancia | Propone vigilancia general |
| Comunicación | 20 % | Clara, sin acusar | Acusa o minimiza |

Nota de ejemplo: `0,2×4 + 0,3×4 + 0,3×1 + 0,2×1 = 2,5`.

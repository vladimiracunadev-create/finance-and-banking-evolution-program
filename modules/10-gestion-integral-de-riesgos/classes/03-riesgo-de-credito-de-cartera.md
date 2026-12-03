<!-- meta
part: 11
class: 3
title: "Riesgo de crédito de cartera y concentración"
level: profesional
duration_minutes: 90
status: complete
-->

<!-- gen:header:start -->
# Clase 03 · Riesgo de crédito de cartera y concentración

> [← 02 · Taxonomía de riesgos bancarios](02-taxonomia-de-riesgos.md) · [Índice de la parte](../README.md) · [04 · Riesgo de liquidez →](04-riesgo-de-liquidez.md)

**Parte 11 — Gestión integral de riesgos** · **Nivel:** Profesional — perfil bancario · **Duración:** 90 minutos
<!-- gen:header:end -->

## 🎯 Propósito

Pasar del riesgo de un crédito al riesgo de una cartera. La Parte 9 enseñó a evaluar un deudor; esta
clase enseña que **una cartera de buenos deudores puede ser una mala cartera** si están correlacionados,
y que la concentración es el mecanismo por el que eso ocurre.

La Parte 9 midió el riesgo de un crédito. Esta lo mide para una cartera entera, y ahí aparece algo que no existe en el caso individual: los incumplimientos están correlacionados. Esa correlación es la que hace que una cartera pierda mucho más de lo esperado en una recesión, y la que determina el capital.

## 📚 Objetivos

Al finalizar podrás:

1. **Agregar** pérdidas individuales en una distribución de pérdidas de cartera.
2. **Explicar** el efecto de la correlación sobre la pérdida inesperada.
3. **Medir** la concentración con índices verificables.
4. **Calcular** el capital económico por riesgo de crédito.
5. **Diseñar** límites de concentración con fundamento cuantitativo.

<!-- gen:agenda:start -->
## Agenda de 90 minutos

La clase dura noventa minutos y se recorre en cinco tramos. No es un horario
rígido: es el orden en que los bloques de esta página se sostienen unos a otros, y
por eso conviene respetarlo aunque cambien los tiempos.

Los **diez primeros minutos** se dedican a recuperar la clase anterior, porque casi
todo lo que aquí se explica supone algo que ya se vio. Los **veinticinco
siguientes** desarrollan los conceptos con la fuente oficial a la vista: las
referencias del final de la página no son un adorno bibliográfico, se consultan
mientras se estudia. Del **minuto 35 al 55** se resuelve el ejemplo guiado paso a
paso, sin saltarse ninguno, porque el error típico vive precisamente en el paso que
parece obvio. Los **veinticinco minutos siguientes** son de práctica con datos
propios o sintéticos —nunca reales de terceros—, que es cuando se comprueba si se
entendió. Los **diez últimos** cierran con las preguntas de comprobación y el
registro del entregable.

Si el tiempo aprieta, lo que se recorta es la práctica y se traslada al
laboratorio de la parte; lo que no se recorta nunca es el ejemplo guiado.
<!-- gen:agenda:end -->

## 🧩 Conceptos centrales

Los dos primeros términos son las medidas de cartera; los seis siguientes, lo que las determina. La **correlación de incumplimiento** es el concepto que separa esta clase de la Parte 9: sin ella, la pérdida de una cartera grande sería casi determinista.

| Concepto | Comprensión verificable |
|---|---|
| `pérdida esperada de cartera` | Suma de las pérdidas esperadas individuales. Es aditiva. |
| `pérdida inesperada de cartera` | Menor que la suma de las individuales, salvo correlación perfecta. |
| `correlación de incumplimiento` | Tendencia de dos deudores a incumplir en el mismo escenario. |
| `factor sistémico` | Variable común que afecta a todos los deudores a la vez. |
| `concentración individual` | Exposición grande a un solo deudor o grupo. |
| `concentración sectorial` | Exposición grande a un sector, región o producto. |
| `índice de Herfindahl` | Suma de los cuadrados de las participaciones. Mide concentración. |
| `capital económico` | Capital necesario para absorber la pérdida a un nivel de confianza dado. |
| `distancia al incumplimiento` | Número de desviaciones que separan el valor de los activos del punto de quiebre. |

## 🧠 Modelo mental

El modelo mental es una distribución de pérdidas asimétrica: la mayoría de los años se pierde poco, y de vez en cuando se pierde mucho. La media es la pérdida esperada y la cola es lo que hay que capitalizar; la correlación entre deudores es lo que engorda la cola.

```text
DOS CARTERAS con la misma pérdida esperada

CARTERA A: 1 000 créditos de 100, PD 2 %, sectores diversos
  pérdida esperada = 1 000 × 100 × 0,02 × LGD 45 % = 900
  pérdida inesperada (99,9 %) ≈ 1 400

CARTERA B: 10 créditos de 10 000, PD 2 %, mismo sector
  pérdida esperada = 10 × 10 000 × 0,02 × 0,45 = 900
  pérdida inesperada (99,9 %) ≈ 13 500

MISMA pérdida esperada. La inesperada es casi 10 veces mayor.
```

**Ese es todo el contenido de la clase.** La pérdida esperada no distingue carteras; la inesperada sí, y
es la que consume capital.

## 📖 Desarrollo

### 1. De la pérdida individual a la de cartera

La pérdida de una cartera no es la suma de las individuales cuando hay correlación. El esquema muestra la diferencia.

```text
PÉRDIDA ESPERADA (aditiva, siempre)
  PE_cartera = Σ  PD_i × LGD_i × EAD_i

PÉRDIDA INESPERADA (no aditiva)
  PI_cartera = √( Σ Σ  PI_i × PI_j × ρ_ij )

  si ρ = 0 para todo par:  PI_cartera = √(Σ PI_i²)  ← diversificación máxima
  si ρ = 1 para todo par:  PI_cartera = Σ PI_i      ← ninguna diversificación
```

**La diversificación reduce la pérdida inesperada, nunca la esperada.** Un banco que diversifica no
espera perder menos: espera que la pérdida se aparte menos de lo previsto.

### 2. El modelo de factor único

El modelo que subyace al enfoque de Basilea para riesgo de crédito supone que el incumplimiento depende
de un factor sistémico común y de un factor idiosincrático:

```text
capacidad_i = √ρ · Z  +  √(1−ρ) · ε_i

  Z    factor sistémico (la economía)
  ε_i  factor propio del deudor
  ρ    correlación con el factor sistémico
```

```text
CONSECUENCIAS
  · el riesgo idiosincrático se diversifica con muchos deudores
  · el riesgo sistémico NO se diversifica: afecta a todos a la vez
  · por eso una cartera infinitamente granular sigue teniendo pérdida inesperada
```

| Segmento | Correlación típica supuesta | Razón |
|---|---:|---|
| Hipotecario residencial | 15 % | Alta sensibilidad al ciclo y a las tasas |
| Consumo revolvente | 4 % | Incumplimiento más idiosincrático |
| Otros minoristas | 3–16 % | Según sensibilidad al empleo |
| Empresas grandes | 12–24 % | Decreciente con el tamaño del deudor |
| Pequeñas empresas | Ajuste a la baja | Más idiosincrático |

*(Valores del marco de Basilea III para el enfoque basado en calificaciones internas. Verifica los que
aplica tu jurisdicción.)*

### 3. Medición de la concentración

La concentración se mide en varias dimensiones y cada una añade capital. La tabla las recoge.

```text
ÍNDICE DE HERFINDAHL
  HHI = Σ w_i²        w_i = participación de la exposición i

  cartera perfectamente granular (n iguales): HHI = 1/n
  una sola exposición:                        HHI = 1

  "número efectivo de exposiciones" = 1 / HHI
```

```text
EJEMPLO
  cartera con 200 deudores, pero:
    5 deudores concentran el 40 %  (8 % cada uno)
    195 deudores el 60 %           (0,308 % cada uno)

  HHI = 5 × 0,08² + 195 × 0,00308²
      = 5 × 0,0064 + 195 × 0,0000095
      = 0,0320 + 0,0019 = 0,0339

  número efectivo = 1/0,0339 = 29,5 exposiciones

  la cartera tiene 200 deudores y se comporta como si tuviera 30
```

| Tipo de concentración | Cómo se mide | Límite típico |
|---|---|---|
| Individual | Exposición / patrimonio efectivo | 10–25 % por deudor o grupo |
| Grupo económico | Exposición agregada del grupo | 15–25 % |
| Sectorial | Participación del sector; HHI sectorial | 15–30 % por sector |
| Geográfica | Participación por región | Según exposición del país |
| Producto | Participación por producto | Según apetito |
| Garantía | Dependencia de un tipo de colateral | Especialmente inmobiliario |
| Fuente de repago | Deudores distintos, misma fuente | El más olvidado |

**La concentración por fuente de repago** es la más difícil de detectar: cincuenta proveedores de una
misma empresa grande son formalmente cincuenta deudores independientes y sustantivamente uno solo.

### 4. Capital económico

El capital económico sale del percentil elegido de la distribución de pérdidas. El procedimiento siguiente lo obtiene.

```text
CAPITAL ECONÓMICO = percentil de la distribución de pérdidas − pérdida esperada

  nivel de confianza    99,9 %  ← usual en banca, coherente con
                                  una probabilidad de quiebra de 1 en 1 000 años
  horizonte             1 año
```

```text
FÓRMULA DE BASILEA (enfoque IRB, cartera granular)

  K = LGD × [ N( (N⁻¹(PD) + √ρ · N⁻¹(0,999)) / √(1−ρ) ) − PD ] × ajuste_plazo

  N   distribución normal acumulada
  ρ   correlación del segmento
```

**Esta fórmula supone granularidad perfecta.** Cuando la cartera está concentrada, subestima el capital,
y por eso el Pilar 2 exige un cargo adicional por concentración.

### Caso en desarrollo · Ueno Bank Paraguay: cartera, partes relacionadas y concentración por grupo

La clase mide la concentración de una cartera. El caso de ueno bank añade una pregunta que
los índices no contestan solos: **¿quién es el deudor?** El BCP afirma que en junio de 2026
la Superintendencia detectó créditos a empresas **vinculadas al grupo controlador**, y que
después observó carpetas de crédito con debilidades que obligaron a previsiones adicionales
**[declaraciones atribuidas]**. Que esas operaciones existieran no demuestra que fueran
irregulares: eso es materia de las investigaciones **[pendiente]**.

Una **parte relacionada** es una persona o empresa con vínculo de propiedad, control o
gestión con el banco; prestarle es un riesgo especial porque las condiciones pueden no ser
las de mercado. Una **exposición por grupo** suma los créditos a todas las empresas que
dependen del mismo controlador, porque si el grupo cae, caen juntas. La tabla compara lo que
ve cada forma de medir en una cartera sintética de 1 000 con cuatro empresas del mismo
grupo (60, 40, 30 y 20) y diez deudores independientes de 20.

| Medida | Por nombre | Por grupo |
|---|---:|---:|
| Mayor exposición | 60 | 150 |
| Cinco mayores / cartera | 17,0 % | 23,0 % |
| Índice de Herfindahl (pp²) | 105 | 265 |
| Mayor exposición / capital (100) | 60 % | 150 % |

La lectura es que mirar prestatario por prestatario **subestima la concentración 2,5 veces**
y que, medida contra el capital —que es lo que absorbe la pérdida—, la exposición al grupo
supera el capital completo. Si el grupo perdiera el 40 %, la pérdida (60) equivale a la
provisión que en la Parte 12 se traducirá en una caída del índice de solvencia.

**Práctica con el caso.** Resuelve B4 y A3 de la guía. Declara qué criterio de vinculación
usas (control, dependencia económica) y por qué.
Este bloque ocupa unos diez minutos del tramo de práctica (55–80) y sustituye a uno de los ejercicios del laboratorio, que queda como práctica adicional.

**Para seguir.** El expediente del caso está en [Ueno Bank Paraguay](../../../case-studies/bank-resolution/ueno-bank-paraguay.md), con cada dato etiquetado como hecho, declaración, pendiente, interpretación o supuesto; las soluciones, en [la guía de ejercicios](../../../docs/ejercicios-ueno-bank.md); y el lugar de esta clase en el recorrido, en la [matriz](../../../docs/ueno-bank-matriz-e-itinerario.md). Aquí solo se trabaja la cartera, la vinculación y la concentración.

### Riesgo macrofinanciero · Modelo estructural: Merton y distancia al incumplimiento

Un modelo estructural explica el incumplimiento por el balance: se incumple cuando los activos no alcanzan para la
deuda. El capital se comporta como una opción de compra sobre los activos (Merton, 1974).

```text
E = V Φ(d1) − D e^(−rT) Φ(d2)          σ_E E = Φ(d1) σ_V V
d2 = [ln(V/D) + (r − σ_V²/2) T] / (σ_V √T)      PD neutral al riesgo = Φ(−d2)
versión simplificada tipo KMV:  punto = deuda corta + 0,5 × deuda larga
                                DD = (V − punto) / (V × σ_V)
```

`E` y `σ_E` capital y su volatilidad (observables si cotiza); `V` y `σ_V` activos y su volatilidad (se despejan);
`D` deuda; `r` tasa; `T` horizonte; `Φ` normal acumulada.

**Paso a paso.** Activos 120, volatilidad 10 %, deuda corta 60 y larga 40: punto 80 y `DD` = 40 / 12 = **3,33**. Con
`capital = 12`, volatilidad del capital 40 % y deuda 100, el laboratorio despeja `V` y `σ_V`:

```powershell
python apps/macrofinancial_risk_lab/cli.py merton --capital 12 --vol 0.4 --deuda 100
```

**Cómo se interpreta.** Más distancia, más holgura. **Cuándo se usa:** emisores cotizados y comparación en el tiempo.
**Errores:** tratar `Φ(−DD)` como frecuencia observada; olvidar que la correspondencia comercial de KMV es
propietaria. **Limitaciones en bancos:** depósitos exigibles antes del vencimiento, garantías implícitas y precios
que se mueven por pánico.

**Para seguir.** Fundamentos y límites en la [guía de riesgo macrofinanciero](../../../docs/riesgo-macrofinanciero.md); soluciones en los [ejercicios](../../../docs/ejercicios-riesgo-macrofinanciero.md); recorrido en la [matriz](../../../docs/riesgo-macrofinanciero-matriz-e-itinerario.md). Laboratorio: [riesgo macrofinanciero](../../../apps/macrofinancial_risk_lab/README.md); lectura de método: [caso](../../../case-studies/sovereign-risk/fragilidad-riesgo-de-cola-y-spread-en-emergentes.md).

## 🧮 Ejemplo guiado

El ejemplo calcula la pérdida esperada e inesperada de una cartera con y sin correlación. La diferencia entre ambos casos es lo que justifica todo el aparato de esta clase.

**Situación.** Un banco analiza si su cartera comercial está adecuadamente diversificada.

```text
CARTERA COMERCIAL: 1 240 000, patrimonio efectivo 420 000

DIEZ MAYORES EXPOSICIONES
  deudor  exposición   sector
   1        68 000     construcción
   2        54 000     construcción
   3        49 000     inmobiliario
   4        41 000     construcción
   5        38 000     retail
   6        36 000     inmobiliario
   7        31 000     agroindustria
   8        29 000     retail
   9        27 000     construcción
  10        24 000     transporte
  resto    843 000     diversos (612 deudores)

PARÁMETROS: PD media 2,4 %, LGD 42 %, correlación del segmento 18 %
```

**Paso 1 — evalúa la concentración individual.**

```text
mayor exposición / patrimonio efectivo = 68 000 / 420 000 = 16,2 %
límite normativo habitual: 25 % individual  ✓ cumple

diez mayores / cartera = 397 000 / 1 240 000 = 32,0 %
diez mayores / patrimonio = 397 000 / 420 000 = 94,5 %
```

**Paso 2 — calcula el índice de Herfindahl.**

```text
participaciones de los diez mayores (sobre 1 240 000):
  0,0548  0,0435  0,0395  0,0331  0,0306
  0,0290  0,0250  0,0234  0,0218  0,0194

Σ w² de los diez     = 0,003003+0,001895+0,001562+0,001094+0,000937
                      +0,000843+0,000625+0,000547+0,000474+0,000376
                      = 0,011356
resto: 612 deudores con 843 000 → w medio = 0,001111
Σ w² del resto = 612 × 0,001111² = 0,000755

HHI = 0,012111
número efectivo de exposiciones = 1 / 0,012111 = 82,6

la cartera tiene 622 deudores
y se comporta como si tuviera 83
```

**Paso 3 — evalúa la concentración sectorial.**

```text
construcción:  68+54+41+27 = 190 000  de los diez mayores
inmobiliario:  49+36       =  85 000
retail:        38+29       =  67 000
agroindustria:              27 000  (dato: 31 000)
transporte:                 24 000

construcción + inmobiliario = 275 000 de los diez mayores
en el resto de la cartera, esos sectores suman 218 000

TOTAL construcción + inmobiliario = 493 000 / 1 240 000 = 39,8 %
```

**Paso 4 — evalúa la correlación entre esos dos sectores.**

```text
construcción e inmobiliario NO son sectores independientes:
  · comparten el ciclo de precios de la vivienda
  · comparten sensibilidad a la tasa hipotecaria
  · el constructor vende a la inmobiliaria y ambos dependen del comprador final

correlación histórica de incumplimiento entre ambos: 0,72

para efectos de límite, deben tratarse como UN SOLO sector
39,8 % de la cartera en un sector correlacionado
```

**Paso 5 — calcula el capital regulatorio del segmento.**

```text
usando la fórmula IRB con PD 2,4 %, LGD 42 %, ρ 18 %:

  N⁻¹(0,024) = −1,9774
  N⁻¹(0,999) =  3,0902
  √0,18 = 0,4243    √0,82 = 0,9055

  argumento = (−1,9774 + 0,4243 × 3,0902) / 0,9055
            = (−1,9774 + 1,3112) / 0,9055
            = −0,7358
  N(−0,7358) = 0,2309

  K = 0,42 × (0,2309 − 0,024) = 0,42 × 0,2069 = 0,0869
  → 8,69 % de la exposición, antes del ajuste de plazo

capital sobre la cartera comercial: 0,0869 × 1 240 000 = 107 756
```

**Paso 6 — estima el cargo adicional por concentración.**

```text
la fórmula supone granularidad infinita
con 83 exposiciones efectivas, el ajuste de granularidad
aproximado añade entre 4 % y 9 % del capital del segmento

cargo por concentración individual: ~6 % → 6 465
cargo por concentración sectorial (39,8 % en un sector correlacionado):
  el enfoque supone ρ = 18 %; con un sector que pesa 39,8 %
  la correlación efectiva de la cartera sube a ~0,26
  recalculando K con ρ = 0,26:
    argumento = (−1,9774 + 0,5099 × 3,0902) / 0,8602 = −0,4667
    N(−0,4667) = 0,3203
    K = 0,42 × (0,3203 − 0,024) = 0,1244 → 12,44 %
  capital con correlación ajustada: 154 256

DIFERENCIA POR CONCENTRACIÓN SECTORIAL: 154 256 − 107 756 = 46 500
```

**Paso 7 — decisiones.**

```text
1. El capital regulatorio subestima el riesgo en 46 500 (43 %)
   → reconocerlo como capital adicional en el Pilar 2

2. Límite sectorial: establecer 25 % por sector correlacionado
   exceso actual: 39,8 % − 25 % = 14,8 % → 183 520 a reducir o compensar

3. Plan: no renovar exposiciones del sector al vencimiento,
   originar en sectores no correlacionados, evaluar cobertura
   o venta de cartera

4. Vigilancia: la fuente de repago de construcción e inmobiliario
   es la misma (el comprador final de vivienda). Añadir el indicador
   de precios y de venta de viviendas al tablero de alertas.
```

**Interpreta:** el banco **cumplía todos los límites individuales** y estaba subcapitalizado en 43 %
para su riesgo real. La concentración sectorial no aparecía en ninguna métrica de límite porque los
límites estaban definidos por deudor. Este es el patrón de casi todas las crisis bancarias
documentadas: **límites individuales cumplidos y una concentración sectorial que nadie limitó**.

## 🏦 Del cliente al banco

El cliente recibe un crédito y el banco añade una exposición correlacionada con el resto de su cartera. La tabla enfrenta las dos lecturas.

| Vista del cliente | Vista del banco | Parte |
|---|---|---|
| «Mi empresa es sólida pero me redujeron la línea» | Límite sectorial alcanzado | 11, clase 3 |
| «Todos los bancos dejaron de prestar a mi sector» | Correlación sectorial reconocida a la vez | 11, clase 3 |
| «El banco prefiere muchos créditos chicos» | Granularidad y capital | 9, clase 14 |
| «Mi tasa subió sin que yo cambiara» | Capital del segmento y su costo | 15, clase 7 |
| «El banco pide garantías distintas» | Concentración de colateral | 9, clase 9 |

## 🧪 Práctica

El laboratorio pide calcular el capital económico de una cartera a distintos niveles de correlación y de concentración. Ambos efectos son grandes y se suman.

En `labs/lab-02.md`:

1. Calcula la pérdida esperada e inesperada de dos carteras con la misma media.
2. Mide la concentración con el índice de Herfindahl y el número efectivo.
3. Calcula el capital IRB de un segmento y su ajuste por correlación efectiva.
4. Diseña un conjunto de límites de concentración con su fundamento cuantitativo.

## ⚠️ Errores frecuentes

Los síntomas de la tabla describen carteras que perdieron mucho más de lo modelado. Las causas son correlaciones estimadas en periodos tranquilos y concentración no medida.

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Se cumplen los límites individuales y el riesgo es alto | Sin límite sectorial | Limita por sector correlacionado. |
| Se cuentan deudores, no exposiciones efectivas | Concentración no medida | Usa el número efectivo (1/HHI). |
| Sectores correlacionados tratados por separado | Correlación ignorada | Agrupa por fuente de repago. |
| Se cree que diversificar baja la pérdida esperada | Concepto | Baja la inesperada, no la esperada. |
| Se usa el capital IRB sin ajuste | Supone granularidad infinita | Añade cargo por concentración. |
| Cincuenta deudores con un solo pagador final | Fuente de repago única | Agrégalos como una exposición. |

## ❓ Preguntas de comprobación

1. ¿Por qué dos carteras con la misma pérdida esperada pueden exigir capital muy distinto?
2. ¿Qué mide el número efectivo de exposiciones y por qué es más útil que contar deudores?
3. ¿Por qué el riesgo sistémico no se diversifica?
4. ¿Por qué la fórmula IRB subestima el capital de una cartera concentrada?
5. ¿Qué es la concentración por fuente de repago y por qué es difícil de detectar?
6. ¿Por qué cuatro empresas del mismo controlador son, a efectos de riesgo, un solo deudor, y qué no permite concluir el caso Ueno sobre la calidad de esos créditos?
7. ¿Por qué en el modelo de Merton el capital se parece a una opción de compra?

## 📥 Entregable

Guarda en `portfolio/parte-11/clase-03/`:

- la comparación de las dos carteras con sus pérdidas esperada e inesperada;
- el índice de Herfindahl y el número efectivo de exposiciones calculados;
- el capital del segmento con y sin ajuste por correlación;
- los límites de concentración diseñados con su fundamento.
- las dos columnas (por nombre y por grupo) de la cartera sintética, con el HHI de cada una y una frase sobre qué decisión cambia la lectura por grupo (caso Ueno, A3).
- la distancia al incumplimiento de un caso sintético y dos razones por las que no es una frecuencia real.

<!-- gen:etica:start -->
## 🔐 Seguridad, ética y límites

Trabaja siempre con datos sintéticos o propios: nunca uses datos reales de terceros,
números de cuenta, documentos de identidad ni antecedentes crediticios ajenos. Este
material es formativo y **no constituye asesoría financiera, tributaria ni legal**; las
tasas, comisiones, límites y normas citados cambian y deben verificarse en la fuente
oficial vigente del país donde se aplique. Cuando un cálculo alimente una decisión que
afecte a otra persona, registra los supuestos y quién los aprobó.
<!-- gen:etica:end -->

## 📗 Fuentes y verificación

- Basel Committee on Banking Supervision (2017). *Basel III: Finalising post-crisis reforms*. BIS. Ponderaciones de riesgo y tratamiento de la cartera. <https://www.bis.org/bcbs/publ/d424.htm>
- Basel Committee on Banking Supervision (2005). *An Explanatory Note on the Basel II IRB Risk Weight Functions*. BIS. Derivación de la función de ponderación IRB y su correlación implícita. <https://www.bis.org/bcbs/irbriskweight.htm>
- Basel Committee on Banking Supervision (2014). *Supervisory framework for measuring and controlling large exposures*. BIS. Límites a las grandes exposiciones y definición de grupo conectado.
- Vasicek, O. (2002). "The Distribution of Loan Portfolio Value". *Risk*, 15(12). Modelo de factor único.
- Caouette, J., Altman, E., Narayanan, P. y Nimmo, R. (2008). *Managing Credit Risk* (2.ª ed.). Wiley. Capítulos sobre riesgo de cartera.
- Merton, R. (1974). *On the Pricing of Corporate Debt: The Risk Structure of Interest Rates*. Journal of Finance. Capital como opción sobre los activos y las ecuaciones del modelo estructural. <https://doi.org/10.1111/j.1540-6261.1974.tb03058.x>
- Gray, D., Merton, R. y Bodie, Z. (2007). *New Framework for Measuring and Managing Macrofinancial Risk and Financial Stability*. NBER. Extensión del enfoque estructural a bancos y soberanos. <https://www.nber.org/papers/w13607>
- Verificación local: revisa los límites de exposición individual y de grupo económico, y los cargos por concentración del Pilar 2 en tu jurisdicción.

<!-- gen:footer:start -->
---

| Anterior | Índice | Siguiente |
|---|---|---|
| [← 02 · Taxonomía de riesgos bancarios](02-taxonomia-de-riesgos.md) | [Parte 11](../README.md) · [Programa](../../../SYLLABUS.md) | [04 · Riesgo de liquidez →](04-riesgo-de-liquidez.md) |
<!-- gen:footer:end -->

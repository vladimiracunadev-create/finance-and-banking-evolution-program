# 🌐 Riesgo macrofinanciero: fragilidad bancaria, riesgo de cola y riesgo soberano

Guía transversal del programa. No sustituye a las clases: reúne los fundamentos,
las fórmulas y las limitaciones que varias de ellas usan. El recorrido y la
asignación por clase están en la
[matriz e itinerario](riesgo-macrofinanciero-matriz-e-itinerario.md); los cálculos
resueltos, en [ejercicios y evaluación](ejercicios-riesgo-macrofinanciero.md); el
laboratorio, en
[`apps/macrofinancial_risk_lab/`](../apps/macrofinancial_risk_lab/README.md).

> ⚖️ Material formativo con datos sintéticos. No es un pronóstico de crisis, no es
> asesoría y ningún indicador académico descrito aquí es un requerimiento
> regulatorio.

## 1 · Cómo leer cada afirmación

| Etiqueta | Qué es | Ejemplo |
|---|---|---|
| **A** | Teoría o método aceptado | El capital de una empresa endeudada se puede leer como una opción (Merton, 1974) |
| **B** | Hipótesis de una investigación | La fragilidad bancaria y el riesgo de cola se amplifican entre sí |
| **C** | Asociación empírica encontrada | En una muestra concreta, más fragilidad acompaña a más spread |
| **D** | Resultado no concluyente o no replicado | La amplificación no se distingue de cero |
| **E** | Aplicación pedagógica de este programa | Llevar un alza de spread al balance del Banco Austral |

Una frase sin etiqueta mental suele ascender sola: de B a «se sabe».

## 2 · El vínculo entre banca y finanzas públicas

El Estado y los bancos pueden transmitirse problemas en las dos direcciones **[A]**
(Acharya, Drechsler y Schnabl, 2014).

```text
del banco al Estado    rescate, garantía, menor recaudación por menos crédito
del Estado al banco    bonos soberanos que pierden valor en el balance,
                       financiamiento más caro, garantías que valen menos,
                       ajuste fiscal que reduce el ingreso de los deudores
círculo                pérdida bancaria → gasto público probable → spread sube
                       → bonos en cartera caen → más pérdida bancaria
```

Como la causa puede ir en ambos sentidos, una correlación entre fragilidad y spread
**no dice quién empezó**.

### Dinámica de la deuda

```text
Δd ≈ [(r − g) / (1 + g)] × d − pb + sf
```

| Variable | Significado | Unidad |
|---|---|---|
| `d` | deuda pública sobre producto | % |
| `r` | tasa de interés real de la deuda | tanto por uno |
| `g` | crecimiento real del producto | tanto por uno |
| `pb` | balance primario (superávit positivo) sobre producto | puntos |
| `sf` | otros flujos: rescates, garantías ejecutadas, valoración | puntos |

El término `sf` es el canal por el que una crisis bancaria aparece de golpe en la
deuda. La identidad es contable: no dice a partir de qué nivel un país deja de pagar.

## 3 · Spread soberano, EMBI y CDS

| Indicador | Qué es | Qué mezcla | Cuándo falla |
|---|---|---|---|
| Spread de un bono | Rendimiento menos el de referencia de igual moneda y plazo | Incumplimiento, liquidez, prima por riesgo | Bono poco negociado o plazos distintos |
| EMBI | Familia de índices de J.P. Morgan sobre deuda emergente en moneda extranjera | Lo anterior, más la composición del índice | No cubre deuda en moneda local; es un producto con licencia |
| CDS | Prima anual por asegurar un nominal contra un evento de crédito definido en contrato | Incumplimiento, riesgo de contraparte, liquidez del contrato | El evento contractual no coincide con la pérdida económica |

La aproximación `s ≈ PD_Q × LGD` da una probabilidad **neutral al riesgo**: incluye
la prima que exige el mercado y suele superar a la frecuencia histórica de
incumplimiento. Las series de EMBI y de proveedores comerciales no se redistribuyen
en este repositorio.

## 4 · Modelos estructurales de incumplimiento

### Merton **[A]**

La deuda `D` vence en `T`. Los accionistas reciben `max(V − D, 0)`:

```text
E = V Φ(d1) − D e^(−rT) Φ(d2)
σ_E E = Φ(d1) σ_V V
d1 = [ln(V/D) + (r + σ_V²/2) T] / (σ_V √T)        d2 = d1 − σ_V √T
PD neutral al riesgo = Φ(−d2)
```

| Variable | Significado | ¿Se observa? |
|---|---|---|
| `E` | valor de mercado del capital | Sí, si cotiza |
| `σ_E` | volatilidad del capital | Se estima con precios |
| `D` | valor facial de la deuda | Sí, del balance |
| `V` | valor de los activos | No: se despeja |
| `σ_V` | volatilidad de los activos | No: se despeja |
| `r`, `T` | tasa libre de riesgo y horizonte | Se eligen |
| `Φ` | normal estándar acumulada | No aplica |

Paso a paso: observa `E`, `σ_E` y `D`; resuelve las dos ecuaciones para `V` y `σ_V`;
calcula `d2`; transforma. El laboratorio lo hace por iteración.

### KMV **[A, con límite propietario]**

```text
punto de incumplimiento = deuda de corto plazo + 0,5 × deuda de largo plazo
DD = (V − punto) / (V × σ_V)
```

La versión comercial convierte `DD` en frecuencia esperada con una base privada.
Convertirla con `Φ(−DD)` es una simplificación.

**Límites en un banco:** su deuda son sobre todo depósitos que pueden irse antes del
vencimiento, existe garantía de depósitos y apoyo estatal implícito, los activos no
son lognormales y un precio que cae por pánico mueve la medida sin que haya cambiado
la cartera.

## 5 · Del banco individual al sistema

La pérdida esperada del sistema suma las de cada banco **sin importar cómo se
relacionan**; la cola sí depende de la dependencia **[A]**.

```text
Z_i = √ρ · M + √(1 − ρ) · ε_i         el banco i incumple si Z_i < Φ⁻¹(PD_i)

p_i(M) = Φ[(Φ⁻¹(PD_i) − √ρ · M) / √(1 − ρ)]
```

`M` es el factor común, `ε_i` lo propio y `ρ` la correlación. Con `ρ` alta, varios
caen juntos con más frecuencia aunque ninguna `PD_i` cambie.

### JLoss

Una medida de **pérdida conjunta** resume en un número la cola de pérdidas del
sistema bancario de un país: parte de probabilidades tipo Merton–KMV, impone
dependencia por un factor común y toma un percentil alto. Chari y otros (2024) la
estudian en relación con los spreads soberanos. Sus supuestos (correlación, `LGD`,
tasa, percentil y rejilla numérica) forman parte del número. El laboratorio calcula
una **versión educativa** por simulación, que no reproduce la de ningún artículo.

Otros mecanismos de contagio que un factor común no capta: exposiciones
interbancarias directas, ventas forzadas que bajan precios para todos y corridas por
semejanza.

## 6 · Riesgo de cola del crecimiento: Growth-at-Risk

`GaR(τ)` es el cuantil `τ` de la distribución del crecimiento futuro **condicionada**
al estado de hoy (Adrian, Boyarchenko y Giannone, 2019) **[A]**.

```text
Q_τ(y_(t+h) | x_t) = α(τ) + β(τ)' x_t

(α, β) = argmin Σ ρ_τ(y − α − β'x),      ρ_τ(u) = u × (τ − 1{u<0})
```

| Variable | Significado |
|---|---|
| `y_(t+h)` | crecimiento `h` períodos adelante |
| `x_t` | estado actual: condiciones financieras, crecimiento, apalancamiento |
| `τ` | cuantil, por ejemplo 0,05 |
| `ρ_τ` | pérdida de verificación: penaliza distinto errar por arriba y por abajo |

Interpretación: «dadas las condiciones de hoy, uno de cada veinte períodos parecidos
tendría un crecimiento peor que este valor». No es el peor caso ni la probabilidad
de una crisis. La media puede no moverse mientras la cola empeora.

**GaR no es VaR.** El VaR describe pérdidas de una cartera; el GaR, el crecimiento de
una economía. Comparten la idea de cuantil, no la validación ni el uso.

## 7 · Panel, interacción e incertidumbre

```text
spread_it = α_i + β1 F_i(t−1) + β2 C_i(t−1) + β3 F_i(t−1) × C_i(t−1) + γ' z_it + e_it

efecto asociado a F = β1 + β3 C
Var = Var(β1) + C² Var(β3) + 2 C Cov(β1, β3)
```

| Variable | Significado |
|---|---|
| `α_i` | efecto fijo del país: lo que no cambia en el tiempo |
| `F` | fragilidad bancaria |
| `C` | riesgo de cola, medido como `−GaR` (más alto es peor) |
| `z` | controles: deuda, factores globales |

- Con interacción, `β1` es el efecto de `F` **cuando `C = 0`**; centra las variables
  o informa el efecto en valores concretos.
- Con pocos países, los errores agrupados pueden subestimar la incertidumbre; el
  *wild cluster bootstrap* es una corrección (Cameron, Gelbach y Miller, 2008).
- `C` es un **regresor estimado**: su error no está en los del panel (Pagan, 1984).
- Un instrumento exige relevancia (comprobable) y exclusión (no comprobable del todo).
- Log-log: `β1` es elasticidad. Log-nivel: `100 × (e^β2 − 1)` es el cambio porcentual
  por unidad.

## 8 · Validación, backtesting y alerta temprana

| Pregunta | Prueba | Trampa |
|---|---|---|
| ¿El cuantil se excede lo prometido? | Contar excedencias fuera de muestra | Con 40 trimestres la potencia es muy baja |
| ¿Las excedencias se agrupan? | Revisar rachas | Una crisis aporta muchas a la vez |
| ¿Mejora a una referencia simple? | Comparar pérdida de verificación | Comparar dentro de muestra |
| ¿Resiste quitar un país o un período? | Dejar uno fuera | Informar solo la variante favorable |
| ¿Cuántas hipótesis se probaron? | Corrección por pruebas múltiples | Elegir el horizonte que «funciona» |

Un sistema de alerta temprana intercambia falsas alarmas por crisis no anunciadas. El
umbral es una decisión sobre esos dos costes, no una propiedad de los datos. Además,
si la alerta provoca una respuesta y la crisis no llega, el registro no distingue un
acierto de un error.

## 9 · Capital, liquidez y supervisión

| Instrumento supervisor | Qué aporta la mirada macrofinanciera | Qué no hace |
|---|---|---|
| Capital de Pilar 1 | Nada directo | JLoss o GaR no son requerimientos |
| Pilar 2 y autoevaluación | Escenarios y concentración soberana | No fijan por sí solos un cargo |
| Liquidez | Pérdida de valor y de mercado de los activos soberanos | No sustituye las razones regulatorias |
| Colchones macroprudenciales | Información sobre el ciclo | La decisión es de la autoridad |

El tratamiento prudencial de las exposiciones soberanas ha sido objeto de debate
(Comité de Basilea, documento de discusión de 2017). **Verificación local:** revisa
en la CMF y en el Banco Central de Chile, o en tu supervisor, las reglas vigentes de
capital, liquidez y colchones.

## 10 · Del cliente al banco y al comité

Un hogar con un solo empleo, deuda a tasa variable y ahorro en la empresa donde
trabaja tiene riesgos que **llegan juntos**. Un banco con cartera local, bonos de su
propio Estado y depositantes de la misma economía tiene el mismo problema a otra
escala. La pregunta del comité no es solo «cuál es la probabilidad de crisis», sino
«qué decidimos antes, con qué activador y quién responde».

## 11 · Glosario

| Término | Definición | Qué NO significa |
|---|---|---|
| Fragilidad bancaria | Vulnerabilidad del sistema ante un choque | Que algún banco esté quebrado |
| Riesgo de cola | Lo que ocurre en los resultados extremos desfavorables | El peor caso posible |
| Riesgo soberano | Riesgo de que el Estado no cumpla su deuda | El riesgo país completo |
| Spread | Diferencial de rendimiento frente a una referencia | Probabilidad de incumplimiento |
| Distancia al incumplimiento | Desviaciones entre activos y punto de quiebre | Tiempo hasta la quiebra |
| Contagio | Transmisión de un problema entre entidades o mercados | Mera caída simultánea |
| Simultaneidad | Dos riesgos altos a la vez | Que uno multiplique al otro |
| Interacción | El efecto de un factor depende del nivel de otro | Correlación entre ambos |
| Riesgo de modelo | Pérdida por un modelo erróneo o mal usado | Solo errores de código |
| Deuda en riesgo (DaR) | Percentil 95 condicionado de la deuda/PIB futura | Un máximo ni un umbral de impago |
| Riesgo al alza de la deuda | Diferencia entre los percentiles 95 y 50 | El DaR |
| Ajuste stock-flujo | Variación de la deuda que no explican déficit, tasa ni crecimiento | Un error de medición |
| Localización y escala | Modelo en que una variable mueve el centro y la dispersión | Prueba de causalidad |
| Deuda neta | Deuda bruta menos activos financieros computables | Que los activos sean líquidos |

## 12 · Fuentes

- Merton, R. (1974). *On the Pricing of Corporate Debt: The Risk Structure of Interest Rates*. Journal of Finance. <https://doi.org/10.1111/j.1540-6261.1974.tb03058.x>
- Adrian, T., Boyarchenko, N. y Giannone, D. (2019). *Vulnerable Growth*. American Economic Review. <https://doi.org/10.1257/aer.20161923>
- Koenker, R. y Bassett, G. (1978). *Regression Quantiles*. Econometrica. <https://doi.org/10.2307/1913643>
- Chari, A. y otros (2024). *Sovereign credit spreads, banking fragility, and global factors*. Journal of Financial Stability. <https://doi.org/10.1016/j.jfs.2024.101235>
- Acharya, V., Drechsler, I. y Schnabl, P. (2014). *A Pyrrhic Victory? Bank Bailouts and Sovereign Credit Risk*. Journal of Finance. <https://doi.org/10.1111/jofi.12206>
- Reinhart, C. y Rogoff, K. (2011). *From Financial Crash to Debt Crisis*. American Economic Review. <https://doi.org/10.1257/aer.101.5.1676>
- Cameron, A., Gelbach, J. y Miller, D. (2008). *Bootstrap-Based Improvements for Inference with Clustered Errors*. Review of Economics and Statistics. <https://doi.org/10.1162/rest.90.3.414>
- Pagan, A. (1984). *Econometric Issues in the Analysis of Regressions with Generated Regressors*. International Economic Review. <https://doi.org/10.2307/2648877>
- Gray, D., Merton, R. y Bodie, Z. (2007). *New Framework for Measuring and Managing Macrofinancial Risk and Financial Stability*. NBER. <https://www.nber.org/papers/w13607>
- Basel Committee on Banking Supervision (2017). *The regulatory treatment of sovereign exposures*. BIS. <https://www.bis.org/bcbs/publ/d425.htm>
- Furceri, D., Giannone, D., Kisat, F., Lam, W. R. y Li, H. (2025). *Debt-at-Risk*. IMF Working Paper WP/25/86. <https://doi.org/10.5089/9798229010122.001> · [ficha en el FMI](https://www.imf.org/en/publications/wp/issues/2025/05/05/debt-at-risk-566595)
- Versión de conferencia de los mismos autores, usada para los localizadores de la sección 13: <https://www.ecb.europa.eu/press/conferences/shared/pdf/20260323_forecasting/Kisat_paper.pdf>
- International Monetary Fund (2022). *Staff Guidance Note on the Sovereign Risk and Debt Sustainability Framework for Market Access Countries*. Policy Paper 2022/039. <https://doi.org/10.5089/9798400216862.007>
- Avila-Yiptong, C., Hatcherian, G. e Islam, M. (2026). *Peer Pressure: How Relative Debt Drives Emerging Market Sovereign Spreads*. IMF Working Paper 2026/110. <https://ideas.repec.org/p/imf/imfwpa/2026-110.html>
- Verificación local: <https://www.cmfchile.cl> y <https://www.bcentral.cl/areas/politica-financiera>.

Los DOI se contrastaron en Crossref y las páginas del BIS, NBER, CMF y Banco Central
de Chile respondieron el 2026-12-03. El texto completo de cada obra no se releyó para
esta guía. No se incorporó un documento propio del FMI o del Banco Mundial sobre
los métodos de las secciones 1 a 10 porque no se pudo abrir su página en esa
revisión. Para la sección 13 se leyeron la ficha del documento en el FMI y la versión
de conferencia de sus autores; el PDF del FMI no se pudo descargar.

## 13 · Deuda pública en riesgo (Debt-at-Risk)

Las secciones anteriores preguntan qué tan mal le puede ir a la banca y al crecimiento.
Falta la pregunta fiscal: **qué tan alta podría llegar a ser la deuda pública**. Esta
sección amplía la anterior con el documento de Furceri, Giannone, Kisat, Lam y Li
(2025), y conviene no confundirlo con la investigación de Mauricio Valenzuela: aquella
estudia el **spread** de economías emergentes a partir de la fragilidad bancaria y del
riesgo de cola del crecimiento; esta estudia la **distribución de la deuda**. Son
autores, muestras, variables y métodos distintos.

### 13.1 · De la contabilidad a la distribución

La **deuda bruta** suma los pasivos; la **neta** resta activos financieros. El
**déficit** es el flujo del año, la **sostenibilidad** es un juicio sobre la
trayectoria y el **incumplimiento** es un hecho: no pagar. La razón deuda/PIB obedece
una identidad:

```text
d_t = d_(t−1) (1 + i) / (1 + gn) − pb + sf        1 + gn = (1 + g)(1 + π)
```

Aquí `i` es la tasa nominal efectiva, `gn` el crecimiento nominal, `pb` el balance
primario (positivo si hay superávit) y `sf` el **ajuste stock-flujo**: garantías
ejecutadas, valoración en moneda extranjera, compra de activos. La identidad explica
el pasado con exactitud, pero para mirar adelante necesita supuestos. Por eso se
complementa con una distribución condicional.

### 13.2 · Definiciones

| Medida | Definición | No es |
|---|---|---|
| Proyección central | Percentil 50 de la deuda/PIB a `h` años | La meta del gobierno |
| **DaR** | Percentil 95 de la deuda/PIB a `h` años, condicionado a hoy | Un máximo ni un umbral de impago |
| Riesgo al alza | `P95 − P50` | El DaR |
| Riesgo a la baja | `P50 − P5` | La probabilidad de que la deuda baje |

### 13.3 · Método

El documento usa regresión cuantílica de panel en forma de **localización y escala**,
con efectos fijos por país:

```text
d_(i,t+h) = α_i + X'β + (δ_i + X'γ) ε            h = 1 … 5
Q(τ) = (α_i + δ_i q(τ)) + X'β + X'γ q(τ)          τ = 0,05 0,25 0,50 0,75 0,95
```

`β` desplaza toda la distribución y `γ` la ensancha o estrecha de forma asimétrica.
Se estima en tres pasos (Machado y Santos Silva, 2019): efectos fijos para la
localización; efectos fijos sobre el residuo absoluto para la escala; y cuantiles del
residuo estandarizado. Después el documento ajusta una t asimétrica a los cuantiles de
**cada variable por separado** y combina las densidades con ponderadores que maximizan
la precisión fuera de muestra. La deuda inicial acompaña a cada variable.

### 13.4 · Lo que publicaron los autores

Etiqueta **C** (asociaciones empíricas), no causales. Cifras leídas en la versión de
conferencia que los autores presentaron en 2026 y que publica el BCE; no se
reprodujeron ni se cotejaron línea a línea con el documento del FMI.

| Resultado | Localizador |
|---|---|
| Panel anual 1980–2024 de 90 economías; deuda **bruta** del gobierno general sobre PIB | Sección 2 |
| Percentiles 5, 25, 50, 75 y 95; horizontes de 1 a 5 años | Sección 3, ecuaciones 2 y 3 |
| Ocho predictores: deuda inicial, estrés financiero, spread, incertidumbre, malestar social, balance primario, crecimiento e inflación | Nota 6 |
| Condiciones financieras 1 desviación más estrechas: +3 puntos de PIB en el P95 a 3 años y +1,2 en el P5 | Introducción |
| DaR global a 2027: 116,6 % del PIB, cerca de 20 puntos sobre la mediana de 97,5 | Sección 4.2 |
| DaR a 3 años: 131,1 % en avanzadas y 95,8 % en emergentes y en desarrollo | Sección 4.2 |

Tres precauciones acompañan esas cifras. La mediana se **recentra** en las
proyecciones del *World Economic Outlook*, así que el nivel central no sale del
modelo. Los autores declaran que no buscan efectos marginales ni causales. Y el
resultado global es una agregación que ellos mismos presentan como aproximación,
porque los cuantiles no se suman.

### 13.5 · Lo que hace el laboratorio, y lo que no

| Aspecto | Documento | Laboratorio |
|---|---|---|
| Datos | 90 economías reales | 10 países ficticios, 45 años (etiqueta **E**) |
| Variables | Ocho, una a una | Deuda, condiciones y crecimiento, juntas |
| Distribución | t asimétrica y densidades combinadas | Solo cinco cuantiles |
| Validación | Ponderadores por precisión fuera de muestra | Origen móvil del P95 |
| Inferencia | Errores agrupados | No se calcula |

Los parámetros del panel se eligieron para que la tensión alargue la cola superior: ver
ese resultado en el laboratorio **no es evidencia** de que ocurra en el mundo.

### 13.6 · Cinco indicadores, cinco preguntas

| Indicador | Variable | Cola o momento | Pregunta |
|---|---|---|---|
| JLoss | Pérdidas bancarias conjuntas | Superior | ¿Cuánto puede perder el sistema a la vez? |
| GaR | Crecimiento futuro | Inferior | ¿Qué tan bajo puede ser? |
| DaR | Deuda/PIB futura | Superior | ¿Qué tan alta puede llegar a ser? |
| Spread soberano | Diferencial de rendimiento | Precio de hoy | ¿Cuánto cobra el mercado? |
| Riesgo de refinanciamiento | Vencimientos y tasa | Calendario | ¿Podrá renovar y a qué costo? |

Se pueden imaginar conexiones (menos crecimiento, más deuda, más spread, bancos con
bonos más débiles), pero es una **hipótesis (B)**: ningún cálculo de este programa la
demuestra, y las medidas no se suman.

**Errores habituales:** llamar DaR a la brecha; comparar deuda bruta con neta; mezclar
tasas reales y nominales; entrenar con datos posteriores al origen; asignar
probabilidad a un escenario. **Límites:** crisis escasas, cambios de régimen, revisiones
de datos y extrapolación hacia estados nunca observados.

Consulta de las fuentes: 2026-12-03. El documento es obra de sus autores y conserva sus
derechos; aquí se cita y se resume, sin redistribuirlo. Las opiniones son de los
autores y no del FMI.

## 14 · Refinanciar una deuda año tras año

La sección 13 describe cuánta deuda podría haber. Esta responde algo más inmediato:
**cuando vence, quién la compra, a qué tasa y con qué se pagan los intereses**. El
motor de [`refinanciamiento.py`](../apps/macrofinancial_risk_lab/refinanciamiento.py)
es contabilidad sobre supuestos; no pronostica.

### 14.1 · Tres rótulos que no se mezclan

| Rótulo | Qué es | En este programa |
|---|---|---|
| Escenario supuesto | Spreads, acceso y crecimiento que fija quien simula | Todo el motor |
| Resultado contable | Intereses, deuda y caja que se siguen de esos supuestos | Todas las tablas |
| Predicción calibrada | Modelo estimado y validado con datos reales | **No existe** |

Hay además un pronóstico **educativo** del spread sobre el panel sintético
(`cli.py spread`): regresión con efectos fijos del trimestre siguiente sobre spread,
deuda, deuda relativa a la mediana, balance fiscal, condiciones financieras,
fragilidad y riesgo global conocidos hoy. En 128 pronósticos de origen móvil yerra
38,6 puntos base frente a 45,7 de «no cambia». Faltan datos reales, de uso legal y
suficientes, para vencimientos, servicio de la deuda, reservas y moneda; por eso no
se calibra nada. El riesgo de cola no entra porque en este panel es una función
lineal exacta de las condiciones financieras.

### 14.2 · Reglas del año

1. Al inicio vence el principal. Con caja y emisión nueva se paga, en orden:
   principal, pasivo contingente y déficit primario.
2. La emisión nueva paga `referencia + spread` desde ese año. Los cupones antiguos no
   cambian, salvo en instrumentos de tasa variable.
3. Al cierre se pagan intereses según el modo: `aparte` (otra fuente de ingresos),
   `caja`, `emision` (deuda nueva) o `capitalizar` (solo si se pide).
4. Nada impagado desaparece: el principal queda en **mora** y devenga su cupón; el
   gasto y los intereses impagos quedan como **atraso**, sin interés. Ambos son
   exigibles el año siguiente.
5. Tras un impago el mercado se cierra hasta una reestructuración explícita.

```text
deuda final = deuda inicial − quita − principal pagado + emisión
              + intereses capitalizados + gasto impago
```

El principal renovado entra como emisión y sale como pago: se cuenta una sola vez.

### 14.3 · El caso de los 6 000 millones

Referencia 4 %, spreads **supuestos** de 200, 400, 600 y 800 puntos base,
vencimiento total cada año, sin déficit y con intereses pagados aparte.

| Año | Tasa | Intereses | Deuda | Intereses si se financian | Deuda en ese caso |
|---:|---:|---:|---:|---:|---:|
| 1 | 6 % | 360 | 6 000 | 360,0 | 6 360 |
| 2 | 8 % | 480 | 6 000 | 508,8 | 6 869 |
| 3 | 10 % | 600 | 6 000 | 686,9 | 7 556 |
| 4 | 12 % | 720 | 6 000 | 906,7 | 8 462 |

Variaciones sobre el mismo caso, a cuatro años (PIB supuesto de 10 000):

| Supuesto | Intereses | Deuda final | Deuda/PIB | Primer faltante |
|---|---:|---:|---:|---|
| Referencia, crecimiento +2 % | 2 160 | 6 000 | 55,4 % | ninguno |
| Crecimiento −10 % | 2 160 | 6 000 | 91,4 % | ninguno |
| Vence 20 % al año | 1 440 | 6 000 | 55,4 % | ninguno |
| Mercado cerrado | 960 | 6 000 | 55,4 % | año 1 |
| Cierra sobre 500 pb | 1 800 | 6 000 | 55,4 % | año 3 |
| Déficit primario de 300 | 2 460 | 7 200 | 66,5 % | ninguno |

Los intereses del mercado cerrado son bajos porque no se emite a la tasa nueva: una
cifra menor puede acompañar a la peor situación. Por eso se lee junto al faltante.

### 14.4 · Retroalimentación

El circuito es: estado al cierre → spread del año siguiente → costo → deuda → nuevo
estado. La opción `--pb-por-deuda` y `--pb-por-contraccion` suma spread usando solo
el cierre anterior. Sus coeficientes los elige quien simula: **programar el circuito
no demuestra que exista** ni mide su fuerza (hipótesis, B).

### 14.5 · Cómo ejecutarlo

```powershell
python apps/macrofinancial_risk_lab/cli.py refinanciar --deuda 6000 --pib 10000 --referencia 4 --spreads 200,400,600,800
```

```powershell
python apps/macrofinancial_risk_lab/cli.py refinanciar --unidad usd --deuda 6000000000 --pib 10000000000 --intereses emision --salida informe.md
```

### 14.6 · Límites

Paso anual; solo dólares estadounidenses (otra moneda se rechaza); sin curva de
plazos ni intereses penales; acceso y quita arbitrarios; sin efecto del impago sobre
el PIB. Del marco del FMI (2022) y del documento de 2026 se verificó la referencia
bibliográfica y, en el segundo, el resumen; no se leyeron completos ni se implementan.

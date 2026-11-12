# Espionaje económico, inteligencia financiera y riesgos humanos

Guía transversal del programa. No es una parte nueva ni añade clases: reúne en un
solo lugar los conceptos que las clases de riesgos, cumplimiento, finanzas
corporativas y dirección trabajan **por aspectos**, para que el estudiante pueda
ver el tema completo. Los casos están en
[`case-studies/economic-intelligence/`](../case-studies/economic-intelligence/), la
distribución por clases en la [matriz e itinerario](inteligencia-economica-matriz-e-itinerario.md)
y los cálculos resueltos en los [ejercicios](ejercicios-inteligencia-economica.md).

> 🛡️ **Propósito y límite.** Este material enseña a **proteger** una institución
> financiera: reconocer amenazas, diseñar controles y distinguir lo lícito de lo
> ilícito. **No** enseña a espiar, a captar personas, a obtener información por
> medios clandestinos ni a vigilar a empleados, clientes o ciudadanos. Donde un
> concepto podría invertirse (por ejemplo, cómo se recluta a un informante) se
> explica **el patrón defensivo**, no el procedimiento. Los hechos de los casos
> reales están atribuidos y una acusación no es una condena. No es asesoría
> legal, financiera ni de inversión.

## 1. Diagnóstico: qué había y qué faltaba

Antes de añadir nada se revisó qué enseñaba ya el currículo. El resultado es que
**los ingredientes ya estaban, dispersos, y faltaba el marco que los une**.

| Tema | Dónde se enseñaba antes | Qué faltaba |
|---|---|---|
| Ingeniería social | P4 clase 1 (concepto y regla de los 10 minutos); P11 clase 11 (vector «personas»); P10 clase 9 (fraude en pagos) | Verla como técnica de *inteligencia* contra la institución y no solo contra el cliente |
| Información privilegiada y conflictos de interés | P15 clases 9 y 12; P13 clase 12; P22 clase 11 | Distinguirla de la inteligencia competitiva lícita y del espionaje |
| Fraude interno y colusión | P11 clase 10 (indicador de vacaciones no tomadas); P12 clase 15 (la colusión puede no detectarse) | Un tratamiento de la **amenaza interna** como programa y no como indicador |
| Secreto bancario y datos | P12 clase 10 | Secretos comerciales y modelos como activos a proteger |
| Debida diligencia | P13 clase 11; P12 clase 4 | Fuga de información en una operación; contraparte con vínculos estatales |
| Gobierno | P15 clase 9 | Qué hace el directorio cuando la alegación recae sobre un directivo |
| Economía de la información | P6; P17 | El valor económico de la información y el costo de perderla |
| Inteligencia económica y financiera | **No existía** | Definiciones, taxonomía y límites éticos |
| Espionaje económico e industrial | **No existía** | Marco legal, casos, consecuencias medibles |
| HUMINT, coerción, kompromat | **No existía** | Patrones de riesgo humano desde la defensa |
| Contrainteligencia corporativa | **No existía** | Controles proporcionados que no se conviertan en vigilancia |

La conclusión de la auditoría es la que pedía el encargo: no hace falta una
especialización aislada. Cada hueco se cubre **dentro de una clase que ya existe**,
con un bloque «Caso en desarrollo» y un ejercicio que se apoya en lo anterior.

## 2. Mapa conceptual

El mapa siguiente ordena el territorio en cuatro capas: *quién obtiene
información*, *cómo*, *qué protege la institución* y *qué norma o control
responde*. Se lee de izquierda a derecha.

```mermaid
flowchart LR
    subgraph QUIEN["Quién obtiene información"]
        L["Competidor<br/>(inteligencia competitiva)"]
        S["Estado<br/>(espionaje económico)"]
        C["Criminal<br/>(fraude, robo de secretos)"]
        I["Interno<br/>(amenaza interna)"]
    end
    subgraph COMO["Cómo"]
        F["Fuentes abiertas<br/>OSINT"]
        H["Persona<br/>HUMINT"]
        T["Técnico<br/>intrusión"]
        E["Ingeniería social"]
        P["Presión<br/>soborno · coerción · kompromat"]
    end
    subgraph QUE["Qué se protege"]
        A["Información financiera<br/>confidencial"]
        B["Secretos comerciales<br/>y modelos"]
        D["Decisiones<br/>de inversión"]
        R["Reputación y<br/>contrapartes"]
    end
    subgraph RESP["Respuesta"]
        N["Norma<br/>(EEA, abuso de mercado,<br/>secreto bancario)"]
        K["Controles<br/>(separación de funciones,<br/>mínimo privilegio)"]
        G["Gobierno<br/>(directorio, comité)"]
    end
    L --> F
    S --> H
    S --> T
    C --> E
    I --> H
    F --> A
    H --> D
    T --> B
    E --> A
    P --> D
    A --> N
    B --> N
    D --> G
    R --> G
    N --> K
    G --> K
```

El mapa muestra algo que se olvida al hablar de «espías»: **la mayor parte del
trabajo de inteligencia económica es legal y público**, y solo una fracción se
convierte en delito. Lo que distingue a cada tramo no es la herramienta sino el
**medio empleado, el beneficiario y la norma aplicable**.

## 3. Inteligencia económica, financiera y competitiva

Tres actividades se confunden porque comparten el verbo «recopilar»:

| Concepto | Definición | Medios | Naturaleza |
|---|---|---|---|
| **Inteligencia económica** (*economic intelligence*) | Recopilación y análisis de información sobre economías, mercados y actores para decidir políticas o estrategias | Fuentes abiertas, estadísticas, análisis | Lícita; ejercida por Estados, bancos centrales, empresas |
| **Inteligencia competitiva** (*competitive intelligence*) | Análisis sistemático y ético de competidores y del entorno de mercado | Fuentes públicas, entrevistas con consentimiento, ferias | Lícita si respeta la ley y el código de ética profesional |
| **Inteligencia financiera** (*financial intelligence*) | Información sobre flujos de dinero producida por una unidad oficial a partir de reportes de operaciones | Reportes de operaciones sospechosas, registros | Regulatoria; cumple un mandato legal |
| **Espionaje económico** (*economic espionage*) | Obtención de información económica o técnica secreta para beneficiar a un gobierno extranjero | Medios encubiertos, ilegales | Delito |
| **Espionaje industrial** (*industrial espionage*) | Obtención de secretos de una empresa por medios ilícitos para beneficio de otra | Intrusión, soborno, personal infiltrado | Delito (robo de secretos) |

Una frase ordena la tabla: **la inteligencia se vuelve espionaje cuando se
obtiene lo que está protegido por medios que la ley no permite**. Y una segunda
aclaración evita un error frecuente: la *inteligencia financiera regulatoria* (la
de las unidades de análisis financiero) **no es espionaje**. Es un mandato legal
con garantías, límites de uso y control; tiene su propia clase en el programa
(Parte 12, clase 3), y su diferencia con el espionaje es de legitimidad, no de
técnica.

## 4. Cómo se distinguen espionaje, corrupción, fraude, información privilegiada y competencia lícita

Es la tabla central de la guía. Cada fila pregunta lo mismo: ¿quién actúa, qué obtiene, a quién beneficia y qué lo vuelve ilícito?

| Conducta | ¿En qué consiste? | ¿Quién se beneficia? | ¿Qué la hace ilícita? | Ejemplo del programa |
|---|---|---|---|---|
| **Competencia lícita** | Analizar informes públicos, patentes, ofertas de empleo, precios | La propia empresa | Nada, si las fuentes son legítimas | Comparar tarifas publicadas |
| **Espionaje económico** | Sustraer información secreta para un Estado | Un gobierno extranjero | El beneficio estatal y el medio ilícito | Chung / Boeing |
| **Robo de secretos comerciales** | Copiar información reservada para un fin de lucro | Un competidor o el autor | La apropiación de un secreto con valor | Aleynikov / Goldman |
| **Corrupción (soborno)** | Dar o recibir una ventaja indebida para decidir en un sentido | El sobornante y el sobornado | El acuerdo indebido sobre una decisión | Parte 12, clase 16 |
| **Fraude** | Engañar para obtener un beneficio patrimonial | El defraudador | El engaño y el perjuicio | SocGen / Kerviel |
| **Abuso de confianza / fraude interno** | Usar un acceso legítimo contra la institución | El interno | La traición del deber | Barings |
| **Uso de información privilegiada** | Operar con información no pública y relevante para el precio | El que opera | La ventaja informativa en el mercado | Parte 22, clase 11 |
| **Coerción** | Forzar una decisión con una amenaza | Quien amenaza | La amenaza | Patrón en NVIDIA 2026 (solo alegado) |
| **Ingeniería social** | Manipular a una persona para que actúe | El atacante | El engaño sobre identidad o motivo | Bangladés (hechos en disputa) |

La tabla no es una clasificación mutuamente excluyente: **un solo hecho puede ser
varias cosas a la vez**. Un empleado sobornado que copia código para un
competidor es, simultáneamente, corrupción, robo de secretos y, si el comprador
es un Estado, espionaje. Por eso la calificación jurídica la hace la ley del país
y no el título de una noticia.

## 5. Amenazas humanas: el patrón defensivo

Las amenazas humanas son las que explotan a las personas y no a los sistemas. En
esta guía se explican **como patrones de riesgo**, con la pregunta de control que
corresponde.

| Amenaza | Qué es | Señal de alerta para la institución | Pregunta de control |
|---|---|---|---|
| **Ingeniería social** (*social engineering*) | Manipular a alguien para obtener acceso o información | Urgencia, autoridad fingida, petición fuera de procedimiento | ¿Hay un canal de verificación independiente? |
| **HUMINT** (*human intelligence*) | Información obtenida de personas. En defensa: reconocer la **captación** de un empleado | Interés inusual en áreas que no son de su trabajo | ¿Se notifican los acercamientos sospechosos? |
| **Amenaza interna** (*insider threat*) | Daño causado por quien tiene acceso legítimo, por malicia o por descuido | Acceso mayor al necesario; cambios bruscos de conducta *documentados* | ¿Se aplica el mínimo privilegio? |
| **Soborno** (*bribery*) | Ventaja indebida a cambio de una decisión | Decisiones sin justificación; proveedores favorecidos | ¿Hay doble aprobación y rotación? |
| **Coerción** (*coercion*) | Forzar con amenaza | Un empleado que cambia su comportamiento sin explicación | ¿Existe un canal confidencial para pedir ayuda sin represalia? |
| **Kompromat** | Material comprometedor reunido para presionar a alguien | Una vulnerabilidad personal conocida por terceros | ¿La institución trata la vulnerabilidad como riesgo a mitigar y no como falta a castigar? |
| **Conflicto de interés** | Interés propio que puede afectar una decisión | Vínculos no declarados | ¿Hay registro y abstención del decisor? |
| **Influencia indebida sobre decisiones de inversión** | Presión sobre un decisor para favorecer una inversión | Excepciones en el comité; recomendaciones que cambian sin análisis nuevo | ¿Las decisiones dejan acta y justificación independiente? |

Hay un matiz que el programa defiende: **tratar una vulnerabilidad personal como
una falta acaba con la mejor defensa**, que es que el empleado pida ayuda
antes de que otro la use contra él. Una política que castiga la confesión
convierte la coerción en un riesgo sin salida. Por eso la pregunta de control del
kompromat es de diseño de cultura y no de vigilancia.

## 6. Proteger la información en el sector financiero

| Activo | Por qué es valioso | Control principal | Clase |
|---|---|---|---|
| **Confidencialidad de clientes** | Es la base del secreto bancario | Mínimo privilegio; registro de accesos | P12 · 10 |
| **Información privilegiada** | Permite operar con ventaja | Barreras de información; listas restringidas | P13 · 12 |
| **Secretos comerciales y modelos** | Son el diferencial competitivo | Clasificación; control de salida de datos | P11 · 11 |
| **Decisiones de inversión** | Su manipulación altera la asignación | Comité, acta, abstención por conflicto | P15 · 9 |
| **Información de contraparte** | Evalúa el riesgo de crédito y de sanciones | Debida diligencia; revisión de vínculos | P12 · 5 |
| **Reputación** | Sostiene el acceso al mercado | Plan de comunicación y de crisis | P15 · 12 y 13 |

Los controles tienen un principio común: **que ninguna persona sola pueda
completar una acción crítica**. La **separación de funciones** (*segregation of
duties*) es la forma más simple y más probada del principio, y los casos Barings
y Société Générale la ponen a prueba. Se complementa con **mínimo privilegio**
(solo el acceso necesario), **rotación** (para que otro vea lo que uno hace),
**doble aprobación** y **registro inmutable** de lo que se accede.

## 7. Consecuencias económicas: qué se puede decir con evidencia

Medir el costo de un episodio de espionaje o de fraude interno exige separar
cuatro tipos de costo, porque se confunden:

| Tipo | Ejemplo | ¿Se mide con datos públicos? |
|---|---|---|
| **Pérdida directa** | Dinero sustraído; posiciones cerradas con pérdida | Sí, a veces (SocGen, ≈ 4 900 M EUR) |
| **Costo de respuesta** | Investigaciones, honorarios, multas | Parcialmente |
| **Pérdida de valor de mercado** | Caída de la acción en la ventana del evento | Sí, pero **sin causalidad directa** |
| **Daño a largo plazo** | Secreto que un competidor ya conoce | Casi nunca |

La tercera fila es la que más se abusa. Un descenso de precio **coincidente** con
una noticia no es el **efecto** de la noticia. Un estudio de eventos busca el
retorno *anormal* (el que excede lo que el mercado y el comportamiento normal de
la acción explicaban), y aun así los resultados dependen de la ventana elegida y
de las noticias concurrentes. En el caso NVIDIA se acumulan cuatro noticias en
cuatro días, por lo que el programa pide **no atribuir** el movimiento. La
metodología se practica en el ejercicio B1.

## 8. Historia en una página

La historia sirve para mostrar que el fenómeno no es nuevo y que las leyendas
conviven con los documentos.

- **Siglo XIX.** La industrialización crea el interés por la tecnología ajena. El
  viaje de Francis Cabot Lowell a las fábricas británicas y la reconstrucción de
  un telar mecánico en Estados Unidos es el ejemplo más citado de **inteligencia
  industrial sin norma que la prohibiera**.
- **Leyendas informacionales.** La historia de los Rothschild y Waterloo se usa
  para enseñar *información privilegiada*, pero los historiadores la consideran
  leyenda; lo documentado es una red de correos superior.
- **Siglo XX.** Los Estados crean servicios de inteligencia con mandato económico.
  En 1996 EE. UU. aprueba la **Economic Espionage Act**, que por primera vez
  tipifica el robo de secretos para beneficio extranjero (§ 1831) y el robo con
  fin de lucro (§ 1832).
- **Principios del siglo XXI.** El espionaje deja de ser un asunto de planos y pasa
  a ser de código, modelos y datos. Los casos Aleynikov (2009-2012) y Bangladés
  (2016) muestran la entrada de la banca en ese terreno.
- **2026.** El caso NVIDIA muestra la forma contemporánea de la alegación: un
  directivo de una empresa estratégica y una cadena de proveedores y clientes en
  disputa regulatoria.

## 9. Límites éticos del tema

- **No se vigila a personas.** Ninguna actividad del programa pide indagar sobre
  la vida de un empleado, cliente o ciudadano. Los ejercicios usan bancos y
  personas **sintéticos**.
- **Se separa inteligencia de acusación.** Una nota de caso que mezcle ambas
  falla la rúbrica.
- **Proporcionalidad.** Todo control debe poder justificarse por un riesgo
  concreto, con el menor intrusismo posible; un control que no se puede explicar
  al empleado no es proporcional.
- **Sin atribuciones por origen.** El riesgo se asocia a acceso e incentivo, no a
  nacionalidad.
- **Marco legal local.** Lo que es lícito monitorear varía por país; el programa
  invita a verificar la norma local vigente (en Chile, la protección de datos y el
  secreto bancario).

## 10. Glosario bilingüe

| Español | English | Definición breve |
|---|---|---|
| inteligencia económica | economic intelligence | Análisis de información económica para decidir políticas o estrategias |
| inteligencia financiera | financial intelligence | Información sobre flujos de dinero producida por una unidad oficial |
| inteligencia competitiva | competitive intelligence | Análisis ético de competidores con fuentes legítimas |
| espionaje económico | economic espionage | Obtención ilícita de secretos para beneficiar a un gobierno extranjero |
| espionaje industrial | industrial espionage | Obtención ilícita de secretos para beneficiar a otra empresa |
| secreto comercial | trade secret | Información reservada con valor económico por ser secreta |
| ingeniería social | social engineering | Manipulación de una persona para obtener acceso o información |
| inteligencia humana | HUMINT (human intelligence) | Información obtenida de personas |
| amenaza interna | insider threat | Daño causado por quien tiene acceso legítimo |
| soborno | bribery | Ventaja indebida a cambio de una decisión |
| coerción | coercion | Forzar una decisión mediante amenaza |
| kompromat | kompromat | Material comprometedor reunido para presionar a alguien |
| conflicto de interés | conflict of interest | Interés propio que puede afectar una decisión |
| información privilegiada | inside information | Información no pública y relevante para el precio |
| separación de funciones | segregation of duties | Ninguna persona completa sola una acción crítica |
| mínimo privilegio | least privilege | Solo el acceso necesario para la función |
| contrainteligencia | counterintelligence | Actividades para detectar y neutralizar la obtención ilícita de información |
| debida diligencia | due diligence | Verificación previa de una contraparte u operación |
| retorno anormal | abnormal return | Retorno que excede el esperado por el mercado y la acción |
| estudio de eventos | event study | Método para medir el efecto de una noticia en el precio |

## 11. Fuentes y verificación

- U.S. Code, [18 U.S.C. §§ 1831-1832](https://www.govinfo.gov/content/pkg/USCODE-2024-title18/html/USCODE-2024-title18-partI-chap90-sec1831.htm): Economic Espionage Act.
- U.S. Department of Justice, [Criminal Resource Manual 1122](https://www.justice.gov/jm/criminal-resource-manual-1122-introduction-economic-espionage-act): política de cargos de la ley.
- Los casos del tema y sus fuentes, en [`case-studies/economic-intelligence/`](../case-studies/economic-intelligence/).
- Toda norma citada debe contrastarse con su texto vigente; este material **no es asesoría legal**.

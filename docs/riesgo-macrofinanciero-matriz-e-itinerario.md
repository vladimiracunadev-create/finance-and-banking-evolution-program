# 🧭 Riesgo macrofinanciero: auditoría, matriz e itinerario

Auditoría del 2026-12-03 sobre las clases existentes y reparto de los contenidos. No
se crearon ni renumeraron clases ni módulos.

## Matriz de brechas

| Tema | Qué había | Brecha | Dónde se cubre |
|---|---|---|---|
| Ciclos económicos | Parte 6, clase 8 | Ciclo financiero y cola del crecimiento | Parte 6, clase 8 |
| Deuda pública | Parte 6, clase 9 | Dinámica de deuda y vínculo con la banca | Parte 6, clase 9 |
| Bonos | Parte 8, clase 4 | Spread soberano, EMBI y CDS | Parte 8, clase 4 |
| Riesgo de crédito de cartera | Parte 11, clase 3 | Modelo estructural y KMV | Parte 11, clase 3 |
| Valor en riesgo | Parte 11, clase 6 | Cuantil condicional del crecimiento | Parte 11, clase 6 |
| Riesgo país | Parte 11, clase 8: capas y exposición | Medición de mercado y círculo banca-soberano | Parte 11, clase 8 |
| Riesgo de modelo | Parte 11, clase 12 | Validación de cuantiles, alerta temprana, inferencia | Parte 11, clase 12 |
| Estrés | Parte 11, clase 13 | Simultaneidad, interacción y pérdida conjunta | Parte 11, clase 13 |
| Pilar 2 | Parte 12, clase 7 | Qué indicador académico informa y cuál no obliga | Parte 12, clase 7 |
| Gobierno | Parte 15, clase 9 | Decisiones con evidencia incierta | Parte 15, clase 9 |
| Banco Austral: estrés | Parte 16, clase 15 | Canal soberano | Parte 16, clase 15 |
| Banco Austral: crisis | Parte 16, clase 17 | Activadores previos y comunicación | Parte 16, clase 17 |

## Lo que se revisó y no se tocó

| Área | Motivo |
|---|---|
| Parte 14 (fintech, datos e IA) | La validación de modelos se trata en la Parte 11; duplicarla no aporta |
| Parte 9 (crédito) | Se centra en la decisión por deudor; el modelo estructural va en cartera |
| `apps/digital_bank_capstone` | Modela correlación entre proveedores tecnológicos, otro problema |
| Proyectos y evaluaciones por parte | Conservan su contrato; la evaluación nueva está en la guía de ejercicios |

Se creó un laboratorio propio porque ninguna aplicación existente trabaja con paneles
país-trimestre.

## Matriz de integración

| Clase | Concepto añadido | Cálculo | Verificación |
|---|---|---|---|
| 6·8 | Ciclo financiero y riesgo de cola | Media frente a cuantil | Pregunta y entregable |
| 6·9 | Vínculo banca-fisco | E5 y E6 | Pregunta y entregable |
| 8·4 | Spread, EMBI, CDS | E1 a E3 | Pregunta y entregable |
| 11·3 | Merton y KMV | Ejemplo guiado 2 y E4 | Pregunta y entregable |
| 11·6 | Growth-at-Risk | E8 | Pregunta y entregable |
| 11·8 | Riesgo soberano y círculo con la banca | E1 y E6 | Pregunta y entregable |
| 11·12 | Validación y alerta temprana | E11 | Pregunta y entregable |
| 11·13 | Pérdida conjunta e interacción | E7 y E10 | Pregunta y entregable |
| 12·7 | Supervisión y límites | Mapa indicador-uso | Pregunta y entregable |
| 15·9 | Decisión del comité | Cuadro de activadores | Pregunta y entregable |
| 16·15 | Canal soberano en el Banco Austral | E3 y E12 | Pregunta y entregable |
| 16·17 | Activadores en la crisis | Informe del laboratorio | Pregunta y entregable |

## Itinerario

| Nivel | Recorrido | Producto |
|---|---|---|
| Elemental | 6·8 → 6·9 → 8·4 | Explicar el círculo banca-fisco |
| Analista | 11·3 → 11·6 → 11·8 | Calcular distancia, cuantil y spread implícito |
| Profesional | 11·12 → 11·13 → 12·7 | Juzgar evidencia y diseñar un escenario conjunto |
| Dirección | 15·9 → 16·15 → 16·17 | Acta de comité con activadores |

## Competencias y evidencia de logro

| Competencia | Evidencia |
|---|---|
| Calcular medidas estructurales y de mercado | Ejercicios E1 a E4 |
| Interpretar cuantiles e interacciones | E8, E10 y práctica autónoma 3 |
| Separar asociación, causa y resultado no concluyente | [Caso de la investigación](../case-studies/sovereign-risk/fragilidad-riesgo-de-cola-y-spread-en-emergentes.md) |
| Decidir bajo incertidumbre | Actividad de comité y rúbrica |

## Pendiente

- No se reprodujeron las cifras de la investigación externa.
- No se calibró ningún modelo con datos nacionales.
- La normativa vigente sobre exposiciones soberanas y colchones debe verificarse en la
  fuente antes de aplicarla.
- La visualización es de texto, dentro del informe; no hay interfaz gráfica.

## Ampliación: deuda en riesgo (Debt-at-Risk)

| Ya existía | Faltaba | Clase | Cambio y motivo |
|---|---|---|---|
| Dinámica de deuda con tasas reales | Identidad nominal, bruta y neta, stock-flujo, DaR | 6·9 | Es la clase de política fiscal |
| VaR y Growth-at-Risk | Cola superior y localización-escala | 11·6 | Es donde se enseñan los cuantiles |
| Spread y riesgo país | Refinanciamiento y relación con DaR | 11·8 | Une precio de hoy y deuda futura |
| Validación de cuantiles | Fuga temporal y origen móvil | 11·12 | Un pronóstico necesita prueba fuera de muestra |
| Escenarios de estrés | Escenario frente a cuantil; sensibilidad | 11·13 | Evita asignar probabilidad a un escenario |
| Crisis del Banco Austral | Del DaR a una decisión | 16·17 | Cierra con acta y límites |

Se revisaron y **no** se tocaron: 8·4 (el spread ya se explica y el refinanciamiento
queda en 11·8), 12·7 y 15·9 (el DaR no crea un requerimiento ni una función de gobierno
nueva) y 16·15 (las cifras de capital del banco no cambian).

Orden sugerido: 6·9, 11·6, 11·8, 11·13, 11·12 y 16·17. La evidencia de logro es el
dictamen D8 de los [ejercicios](ejercicios-riesgo-macrofinanciero.md).

## Ampliación: refinanciamiento soberano

| Ya existía | Faltaba | Clase | Cambio |
|---|---|---|---|
| Identidad de la deuda | Necesidad bruta y pago de intereses | 6·9 | Flujo del año |
| Valoración de bonos | Cupón antiguo frente a rendimiento nuevo | 8·4 | Cohortes de vencimiento |
| Tasa efectiva agregada | Trayectoria de spreads e intereses financiados | 11·8 | Caso de 6 000 millones |
| Validación de cuantiles | Pronóstico de spread frente a referencia ingenua | 11·12 | Sin fuga temporal |
| Escenarios de deuda | Acceso, faltante y año inviable | 11·13 | Estrés de refinanciamiento |
| Crisis del Banco Austral | Quita y pérdida del tenedor | 16·17 | Plan ante reestructuración |

No se tocaron 11·6 (no hay una medida de cola nueva) ni 12·7 (no se afirma ningún
requerimiento regulatorio).

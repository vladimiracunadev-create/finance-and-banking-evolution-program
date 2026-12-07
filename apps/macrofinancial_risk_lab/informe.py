"""Informe reproducible para el comite de riesgos."""

from __future__ import annotations

from . import analisis, escenarios


def barra(valor: float, maximo: float, ancho: int = 30) -> str:
    return "#" * max(0, round(ancho * min(abs(valor) / maximo, 1.0))) if maximo else ""


def grafico(titulo: str, datos: list[tuple[str, float]], unidad: str) -> str:
    maximo = max(abs(v) for _, v in datos) or 1.0
    filas = [f"{n:<8} {v:>9.2f} {unidad:<3} {barra(v, maximo)}".rstrip() for n, v in datos]
    return f"### {titulo}\n\n```text\n" + "\n".join(filas) + "\n```\n"


def generar(filas: list[dict], simulaciones: int = 20_000, repeticiones: int = 100) -> str:
    r = analisis.estimar(filas)
    evs = escenarios.evaluar(r, simulaciones)
    inf, sup = analisis.bootstrap_paises(filas, repeticiones)
    a = r.ajuste
    partes = [
        "# Informe al comite de riesgos: escenarios macrofinancieros",
        (
            "> Datos SINTETICOS y modelos educativos. No es un pronostico, no describe ningun\n"
            "> pais ni entidad real y no es un requerimiento regulatorio."
        ),
        "## 1. Resumen por escenario\n\n"
        "| Escenario | GaR 5 % | Cambio de spread (pb) | Perdida sistema 99 % | P(2 o mas caen) "
        "| Perdida en bonos | CET1 ano 2 |\n|---|---:|---:|---:|---:|---:|---:|\n"
        + "\n".join(
            f"| {e.escenario.nombre} | {e.gar5:.2f} % | {e.spread_cambio_pb:.0f} "
            f"| {e.sistema.cuantil:.2%} | {e.sistema.prob_dos_o_mas:.2%} "
            f"| {e.perdida_bonos:,.0f} | {e.cet1:.2%} |" for e in evs),
        "## 2. Visualizacion\n\n"
        + grafico("Cambio de spread frente a normal",
                  [(e.escenario.nombre, e.spread_cambio_pb) for e in evs], "pb") + "\n"
        + grafico("Perdida del sistema al 99 %",
                  [(e.escenario.nombre, 100 * e.sistema.cuantil) for e in evs], "%") + "\n"
        + grafico("CET1 del Banco Austral, ano 2",
                  [(e.escenario.nombre, 100 * e.cet1) for e in evs], "%"),
        "## 3. Efecto marginal de la fragilidad (pb por punto), IC 95 %\n\n"
        "| Escenario | Efecto | Inferior | Superior |\n|---|---:|---:|---:|\n"
        + "\n".join(f"| {e.escenario.nombre} | {e.efecto[0]:.1f} | {e.efecto[1]:.1f} "
                    f"| {e.efecto[2]:.1f} |" for e in evs),
        "## 4. Incertidumbre y validacion\n\n"
        f"- Observaciones: {a.n}; paises: {a.grupos} (pocos grupos: la inferencia es fragil).\n"
        f"- Interaccion b3 = {a.coef('interaccion'):.2f} (error agrupado "
        f"{a.error('interaccion'):.2f}); intervalo bootstrap por pais en dos etapas: "
        f"[{inf:.2f}; {sup:.2f}].\n"
        "- El intervalo incluye el cero: no hay evidencia de amplificacion. Eso no prueba que\n"
        "  la interaccion sea nula.\n"
        f"- Excedencias del GaR 5 % dentro de muestra: {r.excedencia:.1%} (no es un backtest\n"
        "  fuera de muestra).",
        "## 5. Sensibilidad de la interaccion\n\n| Variante | b3 | Error |\n|---|---:|---:|\n"
        + "\n".join(f"| {n} | {b:.2f} | {e:.2f} |" for n, b, e in analisis.sensibilidad(filas)),
        "## 6. Prueba inversa\n\n"
        f"- Con freno y aporte de capital, el ano 2 resiste un alza de spread de "
        f"{escenarios.spread_de_quiebre(*escenarios.CON_ACCIONES):.0f} pb.\n"
        "- Sin acciones, el escenario adverso ya deja el ratio bajo el requerimiento antes de" + chr(10) +
        "  cualquier alza de spread (clase 15 de la Parte 16).",
        (
            "## 7. Decisiones que se proponen al comite\n\n"
            "| Decision | Activador | Responsable | Que no se concluye |\n|---|---|---|---|\n"
            "| Limite a bonos soberanos como porcentaje del capital | Cartera sobre el limite "
            "| ALCO | Que el soberano vaya a incumplir |\n"
            "| Formalizar el aporte de capital | CET1 proyectado bajo el requerimiento | Directorio "
            "| Que el aporte este asegurado |\n"
            "| Plan de liquidez sin recompra soberana | Alza de spread observada | Tesoreria "
            "| Que el mercado secundario siga abierto |"
        ),
        (
            "## 8. Limitaciones\n\n"
            "- Merton, perdida conjunta, GaR y panel son aproximaciones simplificadas.\n"
            "- Asociaciones condicionales, no causalidad; hay causalidad inversa banca-soberano.\n"
            "- Perdida en bonos lineal por duracion; APR constante en la prueba inversa."
        ),
    ]
    return "\n\n".join(p.rstrip() for p in partes) + "\n"

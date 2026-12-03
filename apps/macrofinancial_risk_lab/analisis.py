"""Cadena completa: riesgo de cola, panel con interaccion y sensibilidad."""

from __future__ import annotations

import random
from dataclasses import dataclass

from . import cuantiles, panel


@dataclass(frozen=True)
class Resultado:
    beta_gar: list[float]
    excedencia: float
    cola: list[float]
    ajuste: panel.Ajuste


def riesgo_de_cola(filas: list[dict], tau: float = 0.05) -> tuple[list[float], list[float]]:
    """Cola = -GaR(tau): mas alto significa peor cola."""
    x = [[1.0, f["condiciones_financieras"]] for f in filas]
    y = [f["crecimiento_siguiente_pct"] for f in filas]
    beta = cuantiles.regresion_cuantilica(x, y, tau)
    return beta, [-(beta[0] + beta[1] * f["condiciones_financieras"]) for f in filas]


def estimar(filas: list[dict], tau: float = 0.05) -> Resultado:
    beta, cola = riesgo_de_cola(filas, tau)
    y_cre = [f["crecimiento_siguiente_pct"] for f in filas]
    excedencia = cuantiles.tasa_excedencia(y_cre, [-c for c in cola])
    fragil = [f["fragilidad_bancaria_pct"] for f in filas]
    columnas = {
        "fragilidad": fragil,
        "cola": cola,
        "interaccion": [a * b for a, b in zip(fragil, cola)],
        "deuda": [f["deuda_publica_pib_pct"] for f in filas],
        "riesgo_global": [f["riesgo_global"] for f in filas],
    }
    ajuste = panel.ajustar([f["spread_soberano_pb"] for f in filas], columnas,
                           [f["pais"] for f in filas])
    return Resultado(beta, excedencia, cola, ajuste)


def bootstrap_paises(filas: list[dict], repeticiones: int = 100, tau: float = 0.05,
                     semilla: int = 2026) -> tuple[float, float]:
    """Intervalo percentil de b3 remuestreando paises completos.

    Repite las DOS etapas: el riesgo de cola es un regresor estimado y su
    incertidumbre no aparece en los errores estandar del panel.
    """
    azar = random.Random(semilla)
    por_pais: dict[str, list[dict]] = {}
    for f in filas:
        por_pais.setdefault(f["pais"], []).append(f)
    nombres = list(por_pais)
    valores = []
    for _ in range(repeticiones):
        muestra = []
        for i, nombre in enumerate(azar.choices(nombres, k=len(nombres))):
            muestra += [{**f, "pais": f"{nombre}#{i}"} for f in por_pais[nombre]]
        valores.append(estimar(muestra, tau).ajuste.coef("interaccion"))
    valores.sort()
    return valores[int(0.025 * repeticiones)], valores[int(0.975 * repeticiones) - 1]


def sensibilidad(filas: list[dict]) -> list[tuple[str, float, float]]:
    """(variante, b3, error) cambiando el cuantil y quitando un pais cada vez."""
    salida = []
    for tau in (0.05, 0.10, 0.25):
        a = estimar(filas, tau).ajuste
        salida.append((f"tau={tau:.2f}", a.coef("interaccion"), a.error("interaccion")))
    for pais in sorted({f["pais"] for f in filas}):
        a = estimar([f for f in filas if f["pais"] != pais]).ajuste
        salida.append((f"sin {pais}", a.coef("interaccion"), a.error("interaccion")))
    return salida

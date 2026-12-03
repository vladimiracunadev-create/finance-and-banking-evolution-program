"""Regresion cuantilica y Growth-at-Risk (aproximacion educativa).

Minimiza la perdida de verificacion (Koenker y Bassett, 1978) por minimos
cuadrados reponderados. Es suficiente para un panel didactico; un trabajo
profesional usa programacion lineal e inferencia propia.
"""

from __future__ import annotations

from statistics import NormalDist, fmean, pstdev

from .algebra import resolver_sistema


def perdida(residuo: float, tau: float) -> float:
    return residuo * (tau - (1 if residuo < 0 else 0))


def perdida_total(x: list[list[float]], y: list[float], beta: list[float], tau: float) -> float:
    return sum(perdida(yi - sum(a * b for a, b in zip(fila, beta)), tau) for fila, yi in zip(x, y))


def regresion_cuantilica(x: list[list[float]], y: list[float], tau: float,
                         iteraciones: int = 200) -> list[float]:
    if not 0 < tau < 1:
        raise ValueError("tau debe estar entre 0 y 1")
    k = len(x[0])
    pesos = [1.0] * len(y)
    beta = [0.0] * k
    mejor, mejor_valor = beta, float("inf")
    for _ in range(iteraciones):
        xtx = [[sum(w * f[i] * f[j] for f, w in zip(x, pesos)) for j in range(k)] for i in range(k)]
        xty = [sum(w * f[i] * yi for f, w, yi in zip(x, pesos, y)) for i in range(k)]
        beta = resolver_sistema(xtx, xty)
        valor = perdida_total(x, y, beta, tau)
        if valor < mejor_valor:
            mejor, mejor_valor = beta, valor
        pesos = []
        for fila, yi in zip(x, y):
            r = yi - sum(a * b for a, b in zip(fila, beta))
            pesos.append((tau if r >= 0 else 1 - tau) / max(abs(r), 1e-4))
    return mejor


def gar(x: list[list[float]], y: list[float], condicion: list[float], tau: float = 0.05) -> float:
    """Cuantil tau del crecimiento futuro condicionado al estado `condicion`."""
    beta = regresion_cuantilica(x, y, tau)
    return sum(a * b for a, b in zip(condicion, beta))


def gar_normal(historia: list[float], tau: float = 0.05) -> float:
    """Referencia incondicional que supone normalidad: ignora el estado actual."""
    return fmean(historia) + NormalDist().inv_cdf(tau) * pstdev(historia)


def tasa_excedencia(realizado: list[float], cuantil: list[float]) -> float:
    """Backtest basico: fraccion de periodos peores que el cuantil anunciado."""
    return sum(r < c for r, c in zip(realizado, cuantil)) / len(realizado)

"""Perdida conjunta del sistema bancario (aproximacion educativa tipo JLoss).

Cada banco se resume en tamano, probabilidad de incumplimiento (por ejemplo, de
Merton) y perdida dado el incumplimiento. Un factor comun crea la dependencia:

    Z_i = sqrt(rho) M + sqrt(1 - rho) e_i ;  i incumple si Z_i < N^-1(PD_i)

Se simula la distribucion de la perdida del sistema como fraccion de sus pasivos.
No reproduce la metodologia de ningun estudio ni de ningun supervisor.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from math import ceil, sqrt
from statistics import NormalDist, fmean

_N = NormalDist()


@dataclass(frozen=True)
class Banco:
    nombre: str
    pasivos: float
    pd: float
    lgd: float


@dataclass(frozen=True)
class Distribucion:
    esperada: float
    cuantil: float
    cola_media: float
    prob_dos_o_mas: float


def perdida_esperada(bancos: list[Banco]) -> float:
    """Analitica: no depende de la correlacion."""
    total = sum(b.pasivos for b in bancos)
    return sum(b.pasivos * b.pd * b.lgd for b in bancos) / total


def simular(bancos: list[Banco], rho: float, nivel: float = 0.99,
            simulaciones: int = 20_000, semilla: int = 2026) -> Distribucion:
    if not 0 <= rho < 1:
        raise ValueError("rho debe estar en [0, 1)")
    azar = random.Random(semilla)
    total = sum(b.pasivos for b in bancos)
    umbrales = [_N.inv_cdf(b.pd) for b in bancos]
    comun, propio = sqrt(rho), sqrt(1 - rho)
    perdidas, multiples = [], 0
    for _ in range(simulaciones):
        m = azar.gauss(0, 1)
        perdida, caidos = 0.0, 0
        for banco, umbral in zip(bancos, umbrales):
            if comun * m + propio * azar.gauss(0, 1) < umbral:
                perdida += banco.pasivos * banco.lgd
                caidos += 1
        perdidas.append(perdida / total)
        multiples += caidos >= 2
    perdidas.sort()
    corte = min(ceil(nivel * simulaciones), simulaciones) - 1
    return Distribucion(fmean(perdidas), perdidas[corte], fmean(perdidas[corte:]),
                        multiples / simulaciones)

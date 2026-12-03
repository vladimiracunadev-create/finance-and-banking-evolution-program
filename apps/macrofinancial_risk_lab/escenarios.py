"""Escenarios normal, adverso y extremo, y su traduccion al Banco Austral.

Los escenarios son supuestos de ejercicio, no pronosticos. Las cifras del Banco
Austral son las de la clase 15 de la Parte 16; lo unico nuevo es el supuesto de
una cartera de bonos soberanos dentro de sus activos liquidos.
"""

from __future__ import annotations

from dataclasses import dataclass

from .analisis import Resultado
from .conjunta import Banco, Distribucion, simular
from .panel import efecto_marginal


@dataclass(frozen=True)
class Escenario:
    nombre: str
    condiciones: float
    fragilidad: float
    deuda: float
    riesgo_global: float
    pd_bancaria: float
    lgd: float
    rho: float


ESCENARIOS = (
    Escenario("normal", 0.0, 2.0, 45.0, 0.0, 0.01, 0.45, 0.15),
    Escenario("adverso", 1.5, 3.5, 52.0, 1.2, 0.04, 0.55, 0.30),
    Escenario("extremo", 3.0, 5.0, 62.0, 2.4, 0.10, 0.65, 0.50),
)

# Cinco bancos ficticios: (nombre, pasivos, multiplicador de la PD del escenario)
SISTEMA = (("Banco A", 400, 0.8), ("Banco B", 250, 1.0), ("Banco C", 180, 1.0),
           ("Banco D", 100, 1.5), ("Banco E", 70, 2.0))

# Banco Austral, ano 2 (Parte 16, clase 15). Normal = posicion inicial.
AUSTRAL = {
    "normal": (55_575.0, 311_725.0),
    "adverso": (30_740.0, 342_107.0),
    # extremo: 25 % mas de costo de riesgo en los anos 1 y 2 (supuesto nuevo)
    "extremo": (30_740.0 - 0.25 * (29_133 + 43_782), 342_107.0),
}
CON_ACCIONES = (42_740.0, 264_100.0)   # freno y aporte, ano 2
REQUERIMIENTO = 0.1134
BONOS_SOBERANOS = 60_000.0             # supuesto nuevo, parte de 120 030 liquidos
DURACION_MODIFICADA = 4.0              # supuesto nuevo
HOLGURA_LIQUIDEZ_ADVERSA = 74_332.0    # Parte 16, clase 15


@dataclass(frozen=True)
class Evaluacion:
    escenario: Escenario
    gar5: float
    spread_cambio_pb: float
    efecto: tuple[float, float, float]
    sistema: Distribucion
    perdida_bonos: float
    cet1: float


def spread_sin_efecto_pais(esc: Escenario, r: Resultado) -> float:
    cola = -(r.beta_gar[0] + r.beta_gar[1] * esc.condiciones)
    valores = {"fragilidad": esc.fragilidad, "cola": cola, "interaccion": esc.fragilidad * cola,
               "deuda": esc.deuda, "riesgo_global": esc.riesgo_global}
    return sum(r.ajuste.coef(n) * v for n, v in valores.items())


def perdida_bonos(cambio_pb: float) -> float:
    """Aproximacion lineal por duracion: sin convexidad ni cobertura."""
    return BONOS_SOBERANOS * DURACION_MODIFICADA * max(cambio_pb, 0.0) / 10_000


def spread_de_quiebre(capital: float, apr: float) -> float:
    """Alza de spread (pb) que deja el ratio en el requerimiento, APR constante."""
    return (capital - REQUERIMIENTO * apr) / (BONOS_SOBERANOS * DURACION_MODIFICADA) * 10_000


def evaluar(r: Resultado, simulaciones: int = 20_000) -> list[Evaluacion]:
    base = spread_sin_efecto_pais(ESCENARIOS[0], r)
    salida = []
    for esc in ESCENARIOS:
        gar5 = r.beta_gar[0] + r.beta_gar[1] * esc.condiciones
        cambio = spread_sin_efecto_pais(esc, r) - base
        bancos = [Banco(n, p, esc.pd_bancaria * m, esc.lgd) for n, p, m in SISTEMA]
        capital, apr = AUSTRAL[esc.nombre]
        perdida = perdida_bonos(cambio)
        salida.append(Evaluacion(
            esc, gar5, cambio, efecto_marginal(r.ajuste, -gar5),
            simular(bancos, esc.rho, simulaciones=simulaciones),
            perdida, (capital - perdida) / apr))
    return salida
